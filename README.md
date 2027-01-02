# Contador de acessos na AWS

**Português** | [English](README.en.md)

Uma campanha pode receber dez visitas em um dia e milhares no outro. Este projeto desenha uma forma de contar acessos na AWS sem manter um servidor ligado o tempo todo.

É o trabalho de conclusão do Grupo 2 no curso AWS re/Start, da Escola da Nuvem, turma BRSAO239. Desenvolvi o projeto e o código, com validação de Mariana Monteiro, e a equipe fez a apresentação.

> **Situação:** projeto e apresentação. A solução não foi colocada em funcionamento na AWS. O repositório traz o código da página e da função que soma os acessos.

<picture>
  <source media="(max-width: 640px) and (prefers-color-scheme: light)" srcset="assets/diagrama-pt-claro-celular.svg">
  <source media="(max-width: 640px)" srcset="assets/diagrama-pt-celular.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/diagrama-pt-claro.svg">
  <img src="assets/diagrama-pt.svg" alt="Arquitetura do contador em três partes: carregar a página, registrar o acesso e apoio previsto. A página e a função Lambda têm código; os outros serviços estão só no desenho." width="960">
</picture>

## Como foi pensado

1. A pessoa abre a página, que seria entregue pelo CloudFront a partir do S3.
2. Ao clicar no botão, o navegador chama a API.
3. A função Lambda soma 1 ao total guardado no DynamoDB e devolve o número atualizado.

## A decisão principal

Se a função lesse o total, somasse 1 e gravasse de volta, dois acessos ao mesmo tempo poderiam ler o mesmo número, e um deles se perderia.

Por isso, a função pede ao DynamoDB que faça a soma em **uma única operação**, com `ADD` dentro de `UpdateItem`. O código está em [lambda/contador.py](lambda/contador.py).

## O que existe e o que foi desenhado

| Parte | Situação |
|---|---|
| Função Lambda | código com testes locais |
| Página web | código pronto, com endereço da API a configurar |
| S3, CloudFront, API Gateway, DynamoDB e IAM | desenho |
| WAF, CloudWatch, SNS e Budgets | desenho |
| Infraestrutura como código | não iniciada |

## Como testar

Os testes simulam o DynamoDB. Não usam a AWS e não geram custo. Requer Python 3.10 ou mais recente:

```bash
python -m unittest discover -s tests
```

Para ver a página, abra `frontend/index.html` no navegador. Sem a API, o botão mostra que a chamada foi simulada.

## Limites

- Não há medição de desempenho, disponibilidade ou custo. Os números da apresentação são exemplos e estimativas.
- O contador soma cliques no botão. Ele não conta a abertura da página nem identifica pessoas.
- Se a mesma chamada for repetida, ela conta de novo.
- A API aceita chamadas de qualquer site. Antes de um uso real, seria preciso restringir a origem.

## Grupo 2

Samuel Maia, Mariana Monteiro, André Marques, Andreza Tavares, Maycon Sá e Rodrigo Abreu.

[Apresentação do grupo (PDF)](docs/apresentacao-tcc.pdf)

## Licença

[MIT](LICENSE)
