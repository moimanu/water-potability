# Tasks: MVP Water Potability SAD

> **Change ID:** `mvp-water-potability-sad`
> **Linked Proposal:** [proposal.md](./proposal.md)
> **Status:** completed
>
> All tasks must be `[x]` before this change can be archived via `sdd-spec-archive`.

---

## Implementation Tasks

- [x] Inicializar projeto `uv` (`pyproject.toml`) com `streamlit`, `scikit-learn`, `pandas`, `numpy`, `joblib` e `pytest`, validando instalação no Python 3.14 (`uv sync`).
- [x] Garantir `data/water_potability.csv` baixado do Kaggle e registrar a URL oficial no `planning.md`.
- [x] Criar `features.py` com as definições das 9 variáveis físico-químicas (rótulo PT-BR, unidade, faixa OMS/típica e limites dos inputs).
- [x] Criar `train.py` para carregar o CSV, realizar `train_test_split` estratificado (80/20), extrair 12 casos completos sem `NaN` (6/6) para `data/manual_test_cases.csv`, treinar os pipelines de Árvore de Decisão (`max_depth=5`) e Regressão Logística (`StandardScaler` + `class_weight="balanced"`) e salvar em `models/`.
- [x] Criar `app.py` (Streamlit) com os 9 campos numéricos, seletor explícito de modelo, preservação de estado via `st.session_state`, botão *"Classificar"* e saída com classe prevista, probabilidade (%) e alertas de faixas OMS.
- [x] Adicionar dropdown (`st.selectbox`) em `app.py` para carregar opcionalmente os parâmetros de qualquer caso de `data/manual_test_cases.csv` nos campos numéricos, mantendo a digitação e edição manual livre habilitadas.

## Test Tasks

- [x] Criar `tests/test_pipeline.py` cobrindo invariantes de pipeline, ausência de `NaN` nos 12 casos manuais e validação de entrada sem `water_potability.csv`.
- [x] Adicionar teste em `tests/test_pipeline.py` validando o preenchimento via dropdown de `manual_test_cases.csv` e a manutenção da edição manual livre no `app.py`, executando `uv run pytest` com 100% de aprovação.

## Documentation Tasks

- [x] Atualizar a URL oficial do dataset no `planning.md` (linha 197).
- [x] Adicionar `.gitignore` básico (`.venv/`, `__pycache__/`, `.pytest_cache/`) e `README.md` curto com comandos de execução (`uv sync`, `uv run python train.py`, `uv run streamlit run app.py`).

## Review Gate

- [x] All implementation tasks complete
- [x] All tests passing (`uv run pytest`)
- [x] Proposal acceptance criteria verified (`sdd-spec-validate`)
- [x] Ready for `sdd-spec-archive`

