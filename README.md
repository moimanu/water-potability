# Water Potability — Sistema de Apoio à Decisão (SAD)

Sistema de Apoio à Decisão em Python 3.14 e Streamlit para classificação binária de potabilidade da água (`Potável` vs. `Não Potável`), comparando **Árvore de Decisão** e **Regressão Logística** sobre a base oficial [Water Quality / Water Potability (Kaggle)](https://www.kaggle.com/datasets/adityakadiwal/water-potability).

## Início Rápido

```bash
uv sync
uv run python src/train.py
uv run pytest
uv run streamlit run src/app.py
```

## Estrutura do Projeto

```text
water-potability/
├── data/          # Base oficial (water_potability.csv) e 12 casos manuais
├── docs/          # Documentação detalhada do projeto
├── models/        # Modelos treinados (.joblib)
├── src/           # Código-fonte (app.py, features.py, train.py)
└── tests/         # Testes automatizados do pipeline e da GUI
```

## Documentação

- [Arquitetura](docs/architecture.md) — Fluxograma da arquitetura e fluxo de dados do projeto.
- [Guia de Instalação e Execução](docs/usage.md) — Pré-requisitos, treinamento, testes e execução da interface Streamlit.
- [Planejamento e Status](docs/planning.md) — O que foi proposto, stack e arquitetura, o que foi desenvolvido, resultados e pendências.
- [Enunciado do Trabalho](docs/definition.pdf) — Especificação oficial do Projeto Final SAD 2026.
