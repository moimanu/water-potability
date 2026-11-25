# Guia de Instalação e Execução

## Pré-requisitos

- **Python 3.14+**
- **uv** (gerenciador de pacotes e ambientes virtuais)
- Arquivo `data/water_potability.csv` baixado da base oficial [Water Quality / Water Potability (Kaggle)](https://www.kaggle.com/datasets/adityakadiwal/water-potability)

## Passo a Passo

1. **Instalar as dependências:**
   ```bash
   uv sync
   ```

2. **Treinar os pipelines e extrair os 12 casos de teste manual:**
   ```bash
   uv run python src/train.py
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
   uv run streamlit run src/app.py
   ```
