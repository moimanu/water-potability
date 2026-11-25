---
id: "training-pipeline"
title: "Pipeline de Dados e Treinamento ML"
version: "1.0.0"
status: "active"
owners:
  - "Dupla SAD 2026"
scope:
  paths:
    - "train.py"
    - "features.py"
    - "tests/test_pipeline.py"
resources: []
---

# Pipeline de Dados e Treinamento ML — Living Specification

> Especificação canônica do fluxo de carga de dados, separação anti-vazamento (*anti-data leakage*), extração dos casos de teste manual e treinamento/exportação dos modelos de Árvore de Decisão e Regressão Logística.

---

## Context & Objectives

Garantir que o treinamento dos dois modelos obrigatórios do SAD (`Árvore de Decisão` e `Regressão Logística`) reproduza exatamente o mesmo pré-processamento na inferência via `Pipeline` do `scikit-learn`, sem vazamento de dados entre treino e teste, e gere os 12 casos reais completos (sem `NaN`) para os 24 testes manuais na GUI.

## Functional Requirements

- **[RF-01]** Validar a existência de `data/water_potability.csv` e a presença das 9 colunas de entrada definidas em `features.py` mais a coluna alvo `Potability`. Exibir erro explícito caso o arquivo não exista.
- **[RF-02]** Executar `train_test_split` estratificado (`test_size=0.2`, `stratify=y`, `random_state=42`) **antes** de qualquer imputação ou escalonamento.
- **[RF-03]** Extrair do conjunto de teste (`X_test`, `y_test`) exatamente 12 linhas completas sem `NaN` (6 com `Potability=1` e 6 com `Potability=0`) e salvá-las em `data/manual_test_cases.csv`.
- **[RF-04]** Treinar `Pipeline` da **Árvore de Decisão** (`SimpleImputer(strategy="median")` + `DecisionTreeClassifier(max_depth=5, random_state=42)`) exclusivamente sobre `(X_train, y_train)` e salvar em `models/decision_tree.joblib`.
- **[RF-05]** Treinar `Pipeline` da **Regressão Logística** (`SimpleImputer(strategy="median")` + `StandardScaler()` + `LogisticRegression(class_weight="balanced", max_iter=1000, random_state=42)`) exclusivamente sobre `(X_train, y_train)` e salvar em `models/logistic_regression.joblib`.

## Non-Functional Requirements

- **[RNF-01]** Código de `train.py` deve ser linear, simples e legível de cima a baixo (sem classes abstratas desnecessárias), permitindo explicação direta na apresentação presencial.
- **[RNF-02]** Reprodutibilidade garantida via `random_state=42` em todas as etapas aleatórias.

## Out of Scope

- Automação dos 24 testes de avaliação na GUI (proibida pelo enunciado).
- Busca exaustiva de hiperparâmetros (*GridSearch* complexo).

## Revision History

| Version | Date | Author | Summary |
|---------|------|--------|---------|
| 1.0.0 | 2026-11-25 | Dupla SAD 2026 | Consolidated from `mvp-water-potability-sad` |

