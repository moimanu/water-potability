# Proposal: MVP Water Potability SAD

> **Change ID:** `mvp-water-potability-sad`
> **Status:** approved
> **Author:** Dupla SAD 2026
> **Created:** 2026-11-24
> **Last Updated:** 2026-11-24

---

## Summary

Implementar o MVP completo do Sistema de Apoio à Decisão (SAD) para classificação binária de potabilidade da água (`Potability`: `1` = Potável, `0` = Não Potável) usando o dataset `water_potability.csv` (Kaggle). O sistema será composto por uma arquitetura plana e didática em Python 3.14 + `uv`: módulo compartilhado de metadados (`features.py`), script de treinamento e exportação de pipelines (`train.py`) para **Árvore de Decisão** (`max_depth=5`) e **Regressão Logística** (`StandardScaler` + `class_weight="balanced"`), e interface gráfica interativa em **Streamlit** (`app.py`) projetada para executar os 24 testes manuais exigidos pelo enunciado sem perda de estado ao alternar entre modelos.

## Motivation

Atender aos requisitos do Projeto Final de Sistemas de Apoio à Decisão (apresentação presencial em **30/11** e entrega no SUAP em **01/12**), garantindo:
- Código extremamente simples, legível e sem abstrações desnecessárias, permitindo que a dupla explique cada etapa na apresentação.
- Rigor metodológico no pré-processamento (sem *data leakage*) e paridade exata entre treino e inferência na GUI via `Pipeline` do `scikit-learn`.
- Ergonomia para os **24 testes estritamente manuais** pela interface gráfica (12 casos completos sem `NaN` $\times$ 2 modelos) e captura de prints para o relatório em PDF.

## Scope

### In Scope
- Configuração de ambiente Python 3.14 com `uv` (`pyproject.toml` e `uv.lock`).
- `features.py`: definição única das 9 variáveis físico-químicas (`ph`, `Hardness`, `Solids`, `Chloramines`, `Sulfate`, `Conductivity`, `Organic_carbon`, `Trihalomethanes`, `Turbidity`), rótulos em PT-BR, unidades, faixas de referência (OMS/típicas) e valores padrão para os widgets.
- `train.py`: leitura de `data/water_potability.csv`, `train_test_split` estratificado (80/20, `random_state=42`) **antes** de qualquer imputação, extração de 12 casos completos sem `NaN` (6 potáveis + 6 não potáveis) do conjunto de teste para `data/manual_test_cases.csv`, treinamento dos `Pipeline`s de Árvore de Decisão (`SimpleImputer(strategy="median")` + `DecisionTreeClassifier(max_depth=5, random_state=42)`) e Regressão Logística (`SimpleImputer(strategy="median")` + `StandardScaler()` + `LogisticRegression(class_weight="balanced", max_iter=1000, random_state=42)`), e exportação em `models/decision_tree.joblib` e `models/logistic_regression.joblib`.
- `app.py`: interface Streamlit com seletor opcional (`st.selectbox`) para carregar rapidamente qualquer um dos 12 casos de `data/manual_test_cases.csv` nos campos (mantendo digitação e edição manual livre habilitadas), os 9 campos numéricos em 3 colunas (com unidade e faixa esperada), seletor explícito de método (**Árvore de Decisão** vs. **Regressão Logística**), preservação dos valores preenchidos via `st.session_state` ao alternar o modelo, botão *"Classificar"* e área de saída exibindo classe prevista, probabilidade (`%`) e alertas simples comparando os valores inseridos com as faixas de referência (OMS).
- `tests/test_pipeline.py`: testes unitários leves (`pytest`) verificando invariantes de carregamento, ausência de `NaN` nos 12 casos manuais, equilíbrio 6/6, integridade dos pipelines exportados e carregamento/preenchimento de casos predefinidos na GUI (sem automatizar a coleta dos 24 testes finais de avaliação).

### Out of Scope
- Automação em lote da coleta de métricas dos 24 testes na GUI (proibida pelo enunciado; a seleção individual de um caso por vez no dropdown seguida de clique manual em *"Classificar"* preserva o fluxo interativo exigido).
- Execução manual dos 24 testes e redação do relatório PDF nesta change (será realizada posteriormente após eventuais novas changes no projeto).
- API REST separada, banco de dados, autenticação ou deploy em nuvem.
- Classes abstratas, padrões de projeto complexos ou sobre-engenharia.

## Proposed Solution

1. **Módulo compartilhado (`features.py`):** lista/dicionário ordenado com as 9 *features* (`key`, `label`, `unit`, `min_val`, `max_val`, `default`, `oms_range`), garantindo fonte única entre `train.py` e `app.py`.
2. **Treinamento (`train.py`):**
   - Carrega `data/water_potability.csv` e valida a presença das 9 colunas + `Potability`.
   - Executa `train_test_split(..., test_size=0.2, stratify=y, random_state=42)`.
   - Filtra `X_test`/`y_test` removendo linhas com `NaN`, seleciona 6 registros `Potability=1` e 6 `Potability=0` e salva em `data/manual_test_cases.csv` (para referência e seleção rápida na GUI durante os testes manuais).
   - Ajusta os dois `Pipeline`s exclusivamente sobre `(X_train, y_train)` e exporta ambos via `joblib.dump` para `models/`.
3. **Interface Gráfica (`app.py`):**
   - Carrega os dois modelos via `@st.cache_resource` e lê `data/manual_test_cases.csv` (quando disponível) para popular um `st.selectbox` de preenchimento rápido (*"Preenchimento manual livre"* + Casos 01 a 12 com indicação do rótulo real apenas para conferência visual do avaliador, sem enviar `Potability` ao modelo).
   - Ao escolher um caso no dropdown (`on_change`), atualiza `st.session_state[f"input_{feat['key']}"]` com os 9 valores daquele registro, mantendo todos os `st.number_input` abertos para digitação/edição manual livre a qualquer momento.
   - Renderiza os 9 `st.number_input` com `key=f"input_{feat['key']}"` para que o `st.session_state` mantenha todos os valores intactos quando o usuário alternar o `st.radio` de seleção do modelo.
   - Ao clicar em *"Classificar"*, monta um `pd.DataFrame` de 1 linha com os nomes exatos das colunas, executa `predict` e `predict_proba` do pipeline selecionado e exibe o resultado (Potável / Não Potável), confiança em `%` e tabela/avisos de faixas OMS.

### Impacted Files
| File | Change Type | Notes |
|------|-------------|-------|
| `pyproject.toml` | Create | Dependências `uv` (`streamlit`, `scikit-learn`, `pandas`, `numpy`, `joblib`, `pytest`) |
| `features.py` | Create | Metadados das 9 variáveis, unidades e faixas OMS |
| `train.py` | Create | Split estratificado, extração dos 12 casos manuais, treino e exportação `.joblib` |
| `app.py` | Create | Interface gráfica Streamlit com preservação de estado |
| `tests/test_pipeline.py` | Create | Testes unitários de invariantes do pipeline e dos 12 casos |
| `data/manual_test_cases.csv` | Create (gerado) | 12 casos completos (6/6) separados do conjunto de teste |
| `models/decision_tree.joblib` | Create (gerado) | Pipeline treinado da Árvore de Decisão |
| `models/logistic_regression.joblib` | Create (gerado) | Pipeline treinado da Regressão Logística |

## Acceptance Criteria

- [x] **Given** o arquivo `data/water_potability.csv` presente no projeto **When** o usuário executa `uv run python train.py` **Then** os modelos `models/decision_tree.joblib` e `models/logistic_regression.joblib` e o arquivo `data/manual_test_cases.csv` (com 12 linhas completas sem `NaN`, sendo 6 potáveis e 6 não potáveis) são gerados sem *data leakage*.
- [x] **Given** os modelos treinados em `models/` **When** o usuário executa `uv run streamlit run app.py` **Then** a GUI exibe os 9 campos numéricos com rótulos em português, unidades e faixas típicas, além do seletor entre **Árvore de Decisão** e **Regressão Logística**.
- [x] **Given** os 9 campos preenchidos na GUI e classificados com um modelo **When** o usuário altera o seletor para o outro modelo **Then** os 9 valores digitados permanecem preservados na tela sem necessidade de redigitação.
- [x] **Given** o arquivo `data/manual_test_cases.csv` disponível **When** o usuário seleciona um caso no dropdown da GUI **Then** os 9 campos numéricos são preenchidos com os valores daquele caso no `st.session_state`, continuando editáveis manualmente para digitação livre.
- [x] **Given** uma entrada válida submetida pelo botão *"Classificar"* **When** a inferência é executada **Then** a GUI exibe a classe prevista (**Potável** ou **Não Potável**), a probabilidade (`%`) e os avisos de referência (OMS) para os parâmetros fora da faixa.
- [x] **Given** a suíte de testes unitários em `tests/test_pipeline.py` **When** o usuário executa `uv run pytest` **Then** todos os testes de invariantes do pipeline, integridade dos dados e seleção de casos na GUI passam.

## Defensive Security & Validation Considerations

### Input Validation
- Os campos numéricos na GUI (`st.number_input`) restringem entradas a valores numéricos válidos dentro de limites físicos razoáveis (`min_value >= 0`, `ph` entre `0.0` e `14.0`).
- `train.py` verifica a existência de `data/water_potability.csv` e das colunas esperadas antes de treinar, falhando com mensagem clara se o dataset ainda não tiver sido baixado.

### Secret Isolation
- Nenhum segredo, credencial ou token é utilizado (leitura apenas de arquivos locais).

### Authorization & Authentication Impact
- N/A (aplicação acadêmica local sem controle de acesso ou usuários).

## Testing Strategy & Shift-Left Plan

### Happy Path Tests
| Test ID | Scenario | Test Type | Expected Result |
|---------|----------|-----------|-----------------|
| TP-01 | Executar `train.py` com dataset válido | Integration | Gera `decision_tree.joblib`, `logistic_regression.joblib` e `manual_test_cases.csv` (12 linhas, 6/6) |
| TP-02 | Inferência com os dois pipelines carregados | Unit | Retorna classe `0` ou `1` e probabilidades somando `1.0` |
| TP-03 | Selecionar caso do dropdown na GUI e editar campo manualmente | Integration | Carrega os 9 parâmetros de `manual_test_cases.csv` e mantém sobrescrita manual livre e preservação ao trocar modelo |

### Edge Case & Failure Mode Tests
| Test ID | Scenario | Test Type | Expected Result |
|---------|----------|-----------|-----------------|
| TE-01 | Verificar que `manual_test_cases.csv` não contém `NaN` e não está no treino | Unit | `isna().sum().sum() == 0` e exatamente 12 linhas balanceadas |
| TE-02 | `train.py` executado sem `data/water_potability.csv` | Unit | Lança erro explícito instruindo onde salvar o CSV do Kaggle |

## Risks and Mitigations

| Risk | Likelihood | Impact | Mitigation |
|------|-----------|--------|------------|
| Dataset `water_potability.csv` ainda não baixado do Kaggle | High | High | `train.py` exibe instrução clara se o CSV faltar; testes unitários usam fixture sintética ou verificam presença do CSV |
| `st.form` limpar ou dificultar troca dinâmica de modelo | Med | Med | Usar inputs diretos fora de `st.form` (com chaves `st.session_state`) + `st.button("Classificar")` |
| `Python 3.14` incompatibilidade de wheel em alguma dependência | Low | High | Testar `uv sync` imediatamente na primeira task de implementação |

## References

- [planning.md](../../../planning.md)
- [sdd-stack-contract.md](../../specs/sdd-stack-contract.md)

