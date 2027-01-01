"""Testes locais do contador: nao acessam a AWS e nao exigem boto3."""

import importlib.util
import json
import os
import sys
import unittest
from pathlib import Path
from unittest.mock import MagicMock, patch

CONTADOR_PATH = Path(__file__).parents[1] / "lambda" / "contador.py"


def load_contador(dynamodb):
    fake_boto3 = MagicMock()
    fake_boto3.client.return_value = dynamodb
    spec = importlib.util.spec_from_file_location("contador", CONTADOR_PATH)
    module = importlib.util.module_from_spec(spec)
    with (
        patch.dict(sys.modules, {"boto3": fake_boto3}),
        patch.dict(os.environ, {"TABLE_NAME": "tabela-teste"}),
    ):
        spec.loader.exec_module(module)
    return module


class ContadorTest(unittest.TestCase):
    def test_soma_um_acesso_de_forma_atomica(self):
        dynamodb = MagicMock()
        dynamodb.update_item.return_value = {"Attributes": {"access_count": {"N": "8"}}}

        response = load_contador(dynamodb).lambda_handler({}, None)

        request = dynamodb.update_item.call_args.kwargs
        self.assertEqual(request["TableName"], "tabela-teste")
        self.assertEqual(request["UpdateExpression"], "ADD access_count :increment")
        self.assertEqual(request["ExpressionAttributeValues"], {":increment": {"N": "1"}})
        self.assertEqual(response["statusCode"], 200)
        self.assertEqual(json.loads(response["body"])["count"], 8)

    def test_falha_fica_no_log_e_nao_vai_para_o_usuario(self):
        dynamodb = MagicMock()
        dynamodb.update_item.side_effect = RuntimeError("detalhe interno")
        contador = load_contador(dynamodb)

        with self.assertLogs(level="ERROR") as logs:
            response = contador.lambda_handler({}, None)

        self.assertIn("detalhe interno", logs.output[0])
        self.assertEqual(response["statusCode"], 500)
        self.assertNotIn("detalhe interno", response["body"])


if __name__ == "__main__":
    unittest.main()
