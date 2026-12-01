# accounting-agent

Agente de contabilidade do curso. A primeira chamada classifica um lançamento com o LangChain e o modelo `gpt-6-luna`.

## Estrutura

```
accounting-agent/
├── pyproject.toml
├── .env.example
├── src/accounting_agent/
│   ├── llm/          # chamada ao modelo
│   ├── agents/
│   ├── tools/
│   ├── skills/
│   └── config.py
├── tests/
└── docs/             # registro dos experimentos
```

## Como rodar

Requer Python 3.11 ou superior.

```bash
python3.12 -m venv .venv
source .venv/bin/activate
pip install -e .
cp .env.example .env
```

Coloque a chave da OpenAI em `.env`. Esse arquivo não vai para o Git.

```bash
python src/accounting_agent/llm/chain.py
```

O script classifica o lançamento "papel e toner, R$ 480".

Os três experimentos da aula estão em [docs/experimentos.md](docs/experimentos.md).

## Licença

MIT. Veja [LICENSE](LICENSE).
