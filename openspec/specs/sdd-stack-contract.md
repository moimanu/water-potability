# SDD Stack Contract

> This file declares the technology stack and architectural constraints of this project.
> It is read by skills and subagents to make stack-aware decisions.
> Fill in each section and commit this file to version control.

---

## Stack Identity

- **Project Name:** `water-potability` (SAD — Classificação de Potabilidade da Água)
- **Primary Language:** Python 3.14
- **Runtime / Platform:** Python 3.14.8 (local)
- **Framework:** Streamlit (GUI) + `scikit-learn`, `pandas`, `numpy`, `joblib` (ML)
- **Package Manager:** `uv` (`pyproject.toml` / `uv.lock`)

---

## Project Structure

- **Source Root:** Raiz do projeto (estrutura plana e direta, sem abstrações excessivas):
  - `train.py` — carga do CSV, `train_test_split`, separação dos 12 casos manuais completos, treinamento dos pipelines e exportação `.joblib`
  - `app.py` — interface gráfica Streamlit com formulário das 9 variáveis e seletor de modelo
  - `data/` — dataset oficial (`water_potability.csv`) e amostra separada dos 12 casos de teste manual
  - `models/` — artefatos treinados (`decision_tree.joblib`, `logistic_regression.joblib`)
- **Test Root:** `tests/` (testes unitários leves apenas para invariantes do pipeline e anti-*data leakage*; testes de avaliação da GUI são estritamente manuais)
- **Entry Point:** `app.py` (`uv run streamlit run app.py`)
- **Build Output:** N/A (execução local via Python/Streamlit)

---

## Test Runner

- **Command:** `uv run pytest`
- **Test Framework:** `pytest`
- **Coverage Command:** N/A (MVP enxuto)

---

## Code Style

- **Linter:** `ruff` (opcional, se configurado)
- **Formatter:** `ruff format` (ou PEP 8 simples)
- **Format Command:** N/A

---

## API Contract (if applicable)

- **API Type:** N/A (aplicação monolítica local em Streamlit, sem API REST separada)
- **Spec Location:** N/A
- **Base URL (dev):** `http://localhost:8501`

---

## Database (if applicable)

- **Engine:** N/A (leitura direta de `data/water_potability.csv` via `pandas`)
- **Migration Tool:** N/A
- **Migration Command:** N/A

---

## Notes

- **Princípio de Simplicidade (MVP):** Código direto, legível de cima a baixo e sem camadas/abstrações desnecessárias (sem classes abstratas, padrões complexos ou overengineering), para que a dupla consiga explicar cada linha na apresentação presencial (**30/11**).
- **Regras obrigatórias de ML (`planning.md`):**
  - `train_test_split` estratificado **antes** de qualquer imputação (evitar *data leakage*).
  - `SimpleImputer(strategy='median')` dentro do `Pipeline` do `scikit-learn`.
  - Árvore de Decisão e Regressão Logística (`StandardScaler` + `class_weight='balanced'`) treinadas e servidas com os mesmos pipelines.
- **Regra crítica de avaliação:** Os 24 testes finais (12 registros completos sem `NaN` $\times$ 2 modelos) devem ser executados **manualmente pela GUI**; nunca automatizar a coleta dessas métricas.
- **Ergonomia da GUI:** Preservar os valores digitados nos 9 campos ao alternar entre Árvore de Decisão e Regressão Logística, exibindo unidades e faixas típicas (ex.: OMS) ao lado de cada campo.
