# Três experimentos

Modelo: `gpt-6-luna`. Mesma configuração da primeira chamada (`max_tokens=300`).

## Experimento 1 — Repita a pergunta

Pergunta, duas vezes, com o mesmo prompt:

- Sistema: "Você é um contador."
- Humano: "Classifique: papel e toner, R$ 480"

Resposta 1:

> Despesa administrativa — material de escritório/consumo: R$ 480,00.

Resposta 2:

> Despesa administrativa — material de escritório (papel e toner): R$ 480,00.

A classificação foi a mesma. O texto mudou. Sem controle, a mesma pergunta não garante a mesma redação.

## Experimento 2 — Peça um dado externo

Pergunta: "Qual é o saldo da conta Bancos?"

Resposta:

> Não tenho os dados contábeis para determinar o saldo da conta Bancos. Envie o balancete, razão contábil ou extrato da conta para eu calcular.

O modelo não enxerga o razão da empresa. Nesta execução ele não inventou um número, mas a resposta também não é um saldo real. Sem uma ferramenta que consulte o dado, o resultado não serve como informação contábil.

## Experimento 3 — Dê contexto

A mesma classificação, primeiro sem plano de contas e depois com este plano no prompt:

- 1.1.1.02 Bancos
- 3.1.1.01 Despesas com material de escritório
- 3.1.1.02 Despesas com aluguel
- 4.1.1.01 Receita de serviços

Sem contexto:

> Papel e toner — R$ 480: despesa administrativa, classificada como material de escritório/material de consumo.

Com o plano de contas:

> 3.1.1.01 — Despesas com material de escritório

Sem contexto, o modelo descreve a despesa com as palavras dele. Com o plano no prompt, a resposta cabe numa conta do plano.
