---
id: "streamlit-gui"
title: "Interface Gráfica Streamlit (SAD)"
version: "1.0.0"
status: "active"
owners:
  - "Dupla SAD 2026"
scope:
  paths:
    - "app.py"
    - "features.py"
resources: []
---

# Interface Gráfica Streamlit (SAD) — Living Specification

> Especificação canônica da GUI interativa em Streamlit para classificação manual de potabilidade da água e apoio à decisão.

---

## Context & Objectives

Fornecer uma interface gráfica limpa, intuitiva e pronta para os 24 testes manuais (12 casos $\times$ 2 modelos) e captura de prints do relatório PDF, permitindo tanto o preenchimento rápido a partir do conjunto de teste reservado quanto a digitação/edição manual livre, e preservando os valores quando o usuário alterna entre Árvore de Decisão e Regressão Logística.

## Functional Requirements

- **[RF-01]** Carregar os dois modelos exportados (`models/decision_tree.joblib` e `models/logistic_regression.joblib`) com `@st.cache_resource`.
- **[RF-02]** Renderizar os 9 campos numéricos definidos em `features.py` organizados em 3 colunas, exibindo rótulo em português, unidade de medida e faixa típica/OMS ao lado de cada campo.
- **[RF-03]** Exibir seletor explícito de método (`st.radio` ou `st.selectbox`) com as opções **Árvore de Decisão** e **Regressão Logística**.
- **[RF-04]** Preservar todos os 9 valores preenchidos via `st.session_state` (`key=f"input_{key}"`, fora de `st.form`) ao alternar entre os dois modelos.
- **[RF-05]** Disponibilizar um seletor opcional (`st.selectbox`) com a opção padrão *"Preenchimento manual livre"* e os 12 casos extraídos em `data/manual_test_cases.csv` (quando o arquivo existir); ao selecionar um caso (`on_change`), carregar seus 9 parâmetros nos respectivos campos numéricos via `st.session_state`, mantendo total liberdade para digitação ou edição manual posterior em qualquer campo e exibindo o rótulo real apenas como referência visual para o avaliador (sem enviá-lo ao modelo).
- **[RF-06]** Ao clicar no botão **"Classificar"**, montar `pd.DataFrame` de 1 linha com os nomes exatos das 9 colunas, executar `predict` e `predict_proba` e exibir: classe prevista (**Potável** ou **Não Potável**), probabilidade (`%`) e alertas simples indicando parâmetros fora das faixas de referência (OMS).

## Non-Functional Requirements

- **[RNF-01]** Interface em português (`pt-BR`), visual limpo e adequado para captura de prints em relatório acadêmico.
- **[RNF-02]** Código em `app.py` direto e sem abstrações complexas.

## Out of Scope

- Execução em lote (upload de CSV) ou automação da coleta dos 24 testes manuais.
- Persistência em banco de dados ou histórico externo de consultas.

## Revision History

| Version | Date | Author | Summary |
|---------|------|--------|---------|
| 1.0.0 | 2026-11-25 | Dupla SAD 2026 | Consolidated from `mvp-water-potability-sad` |

