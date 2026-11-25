# Water Potability — Sistema de Apoio à Decisão (SAD)

Sistema de Apoio à Decisão em Python 3.14 e Streamlit para classificação binária de potabilidade da água (`Potável` vs. `Não Potável`), comparando **Árvore de Decisão** e **Regressão Logística** sobre a base oficial [Water Quality / Water Potability (Kaggle)](https://www.kaggle.com/datasets/adityakadiwal/water-potability).

## Pré-requisitos

- **Python 3.14+**
- **uv** (gerenciador de pacotes e ambientes virtuais)
- Arquivo `data/water_potability.csv` baixado do Kaggle

## Como Executar

1. **Instalar as dependências:**
   ```bash
   uv sync
   ```

2. **Treinar os pipelines e extrair os 12 casos de teste manual:**
   ```bash
   uv run python train.py
   ```
   Gera:
   - `models/decision_tree.joblib`
   - `models/logistic_regression.joblib`
   - `data/manual_test_cases.csv` (12 amostras completas do conjunto de teste: 6 potáveis e 6 não potáveis)

3. **Executar os testes unitários do pipeline:**
   ```bash
   uv run pytest
   ```

4. **Iniciar a interface gráfica (GUI):**
   ```bash
   uv run streamlit run app.py
   ```

## Estrutura do Projeto

- `features.py` — Metadados das 9 variáveis físico-químicas, unidades e faixas de referência (OMS).
- `train.py` — Divisão estratificada anti-*data leakage*, separação dos 12 casos manuais e treinamento dos modelos.
- `app.py` — Interface gráfica em Streamlit com seletor opcional dos 12 casos de `data/manual_test_cases.csv`, digitação manual livre e preservação de estado entre os modelos.
- `tests/test_pipeline.py` — Testes unitários de invariantes do pipeline e integridade dos dados.

