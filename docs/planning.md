# Planejamento e Status - Projeto Final SAD 2026

Sistema de Apoio à Decisão (SAD) para classificar potabilidade da água (`Potável` ou `Não Potável`).

- Apresentação presencial: 30/11
- Entrega final no SUAP: 01/12
- Base de dados: [Water Quality / Water Potability (Kaggle)](https://www.kaggle.com/datasets/adityakadiwal/water-potability)

## Requisitos do trabalho

| Requisito | Status | O que foi feito / pendência |
| :--- | :--- | :--- |
| Classificação binária | Contemplado | `Potável (1)` vs. `Não Potável (0)` |
| Base real da internet com link | Contemplado | `water_potability.csv` (Kaggle), link documentado |
| Árvore de Decisão e Regressão Logística | Contemplado | Pipelines em `src/train.py` exportados em `models/` |
| Pré-processamento adequado | Contemplado | Split antes da imputação/padronização (sem *data leakage*) |
| Interface gráfica (GUI) | Contemplado | Streamlit em `src/app.py` com seletor de método e formulário |
| 24 testes manuais na GUI | Pendente | 12 casos separados em `data/manual_test_cases.csv`; falta executar na GUI |
| Relatório em PDF e prints | Pendente | Falta capturar prints e compilar VP, FP, VN, FN, Precisão, Recall e F-Score |
| Link do código-fonte | Contemplado | Código-fonte publicado no GitHub |

## O que foi proposto

- Classificação binária comparando Árvore de Decisão e Regressão Logística.
- Uso de base real da internet com 9 variáveis físico-químicas (`ph`, `Hardness`, `Solids`, `Chloramines`, `Sulfate`, `Conductivity`, `Organic_carbon`, `Trihalomethanes`, `Turbidity`).
- Pré-processamento adequado a cada técnica sem vazamento de dados (*data leakage*).
- Interface gráfica com seletor de método, formulário de entrada e exibição da classe prevista.
- 24 testes manuais pela interface (12 casos do conjunto de teste x 2 modelos).
- Entrega de relatório em PDF (objetivo, prints, link da base e métricas VP, FP, VN, FN, Precisão, Recall e F-Score) e link do código-fonte.

## O que foi desenvolvido

- `src/features.py`: definição das 9 variáveis, unidades e faixas de referência da OMS.
- `src/train.py`: divisão estratificada (80% treino / 20% teste), pipelines com `SimpleImputer` por mediana, `DecisionTreeClassifier` (`max_depth=5`), `LogisticRegression` (`StandardScaler` e `class_weight="balanced"`), e extração de 12 casos completos (6 potáveis e 6 não potáveis) para `data/manual_test_cases.csv`.
- `src/app.py`: interface em Streamlit com seletor de técnica, carregamento opcional dos 12 casos, edição manual preservada entre modelos e alertas da OMS.
- `tests/test_pipeline.py`: 6 testes automatizados validando o pipeline, ausência de vazamento e comportamento da interface.

## Stack e arquitetura

- Stack: Python 3.14, `uv`, `pandas`, `numpy`, `scikit-learn`, `joblib`, `streamlit` e `pytest`.
- Estrutura de pastas: código em `src/`, dados em `data/`, modelos exportados em `models/`, testes em `tests/` e documentação em `docs/`.
- Metadados centralizados: `src/features.py` define as 9 variáveis e faixas da OMS para uso único no treino e na interface.
- Pipelines encapsulados: imputação e padronização ficam dentro do `Pipeline` do `scikit-learn`, garantindo pré-processamento idêntico no treino e na inferência sem vazamento de dados.

## Resultados obtidos no teste automatizado (656 amostras)

- Árvore de Decisão: Acurácia 64,63% | Precisão 64,29% | Recall 21,09% | F-Score 31,76%
- Regressão Logística: Acurácia 52,44% | Precisão 41,46% | Recall 53,12% | F-Score 46,58%