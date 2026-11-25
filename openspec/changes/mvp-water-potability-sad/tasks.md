# Tasks: MVP Water Potability SAD

> **Change ID:** `mvp-water-potability-sad`
> **Linked Proposal:** [proposal.md](./proposal.md)
> **Status:** in-progress
>
> All tasks must be `[x]` before this change can be archived via `sdd-spec-archive`.

---

## Implementation Tasks

- [ ] Inicializar projeto `uv` (`pyproject.toml`) com `streamlit`, `scikit-learn`, `pandas`, `numpy`, `joblib` e `pytest`, validando instalação no Python 3.14 (`uv sync`).
- [ ] Garantir `data/water_potability.csv` baixado do Kaggle e registrar a URL oficial no `planning.md`.
- [ ] Criar `features.py` com as definições das 9 variáveis físico-químicas (rótulo PT-BR, unidade, faixa OMS/típica e limites dos inputs).
- [ ] Criar `train.py` para carregar o CSV, realizar `train_test_split` estratificado (80/20), extrair 12 casos completos sem `NaN` (6/6) para `data/manual_test_cases.csv`, treinar os pipelines de Árvore de Decisão (`max_depth=5`) e Regressão Logística (`StandardScaler` + `class_weight="balanced"`) e salvar em `models/`.
- [ ] Criar `app.py` (Streamlit) com os 9 campos numéricos, seletor explícito de modelo, preservação de estado via `st.session_state`, botão *"Classificar"* e saída com classe prevista, probabilidade (%) e alertas de faixas OMS.

## Test Tasks

- [ ] Criar `tests/test_pipeline.py` cobrindo invariantes de pipeline, ausência de `NaN` nos 12 casos manuais e validação de entrada sem `water_potability.csv`.
- [ ] Executar `uv run pytest` e confirmar todos os testes unitários passando.
- [ ] Executar manualmente os 24 testes na GUI (`uv run streamlit run app.py`) usando os 12 casos de `data/manual_test_cases.csv` (etapa manual da dupla para o relatório PDF).

## Documentation Tasks

- [ ] Atualizar a URL oficial do dataset no `planning.md` (linha 197).
- [ ] Adicionar `.gitignore` básico (`.venv/`, `__pycache__/`, `.pytest_cache/`) e `README.md` curto com comandos de execução (`uv sync`, `uv run python train.py`, `uv run streamlit run app.py`).

## Review Gate

- [ ] All implementation tasks complete
- [ ] All tests passing (`uv run pytest`)
- [ ] Proposal acceptance criteria verified (`sdd-spec-validate`)
- [ ] Ready for `sdd-spec-archive`

