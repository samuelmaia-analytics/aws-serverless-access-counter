# Access counter on AWS

[Português](README.md) | **English**

A campaign may get ten visits one day and thousands the next. This project designs a way to count accesses on AWS without keeping a server running all the time.

It is the final project of Group 2 in the AWS re/Start course at Escola da Nuvem, class BRSAO239. I developed the design and the code, Mariana Monteiro validated them, and the team gave the presentation.

> **Status:** design and presentation. The solution was not deployed on AWS. The repository contains the code for the page and for the function that adds up the accesses.

<picture>
  <source media="(max-width: 640px) and (prefers-color-scheme: light)" srcset="assets/diagrama-en-claro-celular.svg">
  <source media="(max-width: 640px)" srcset="assets/diagrama-en-celular.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/diagrama-en-claro.svg">
  <img src="assets/diagrama-en.svg" alt="Counter architecture in three parts: load the page, record the access and planned support. The page and the Lambda function have code; the other services are design only." width="960">
</picture>

## How it was designed

1. A person opens the page, which would be delivered by CloudFront from S3.
2. When they click the button, the browser calls the API.
3. The Lambda function adds 1 to the total stored in DynamoDB and returns the updated number.

## The main decision

If the function read the total, added 1 and wrote it back, two simultaneous accesses could read the same number and one of them would be lost.

So the function asks DynamoDB to do the sum in **a single operation**, using `ADD` inside `UpdateItem`. The code is in [lambda/contador.py](lambda/contador.py).

## What exists and what was designed

| Part | Status |
|---|---|
| Lambda function | code with local tests |
| Web page | code ready, API address still to be set |
| S3, CloudFront, API Gateway, DynamoDB and IAM | design |
| WAF, CloudWatch, SNS and Budgets | design |
| Infrastructure as code | not started |

## Testing it

The tests simulate DynamoDB. They do not use AWS and cost nothing. Requires Python 3.10 or later:

```bash
python -m unittest discover -s tests
```

To see the page, open `frontend/index.html` in a browser. Without the API, the button shows that the call was simulated. The page is in Portuguese.

## Limits

- Performance, availability and cost were not measured. The figures in the presentation are examples and estimates.
- The counter adds button clicks. It does not count page views or identify people.
- If the same call is repeated, it counts again.
- The API accepts calls from any website. Before real use, the allowed origin would have to be restricted.

## Group 2

Samuel Maia, Mariana Monteiro, André Marques, Andreza Tavares, Maycon Sá and Rodrigo Abreu.

[Group presentation (PDF, in Portuguese)](docs/apresentacao-tcc.pdf)

## License

[MIT](LICENSE)
