# Arquitetura do Projeto

Fluxograma do fluxo de dados, treinamento, inferência e testes do sistema.

```mermaid
flowchart TD
    CSV["data/water_potability.csv (Base Kaggle)"] --> TRAIN["src/train.py"]
    FEAT["src/features.py (9 Variáveis e Regras OMS)"] --> TRAIN
    FEAT --> APP["src/app.py (Interface Streamlit)"]

    TRAIN --> SPLIT["Split Estratificado (80% Treino / 20% Teste)"]
    SPLIT -->|"Treino"| DT["models/decision_tree.joblib"]
    SPLIT -->|"Treino"| LR["models/logistic_regression.joblib"]
    SPLIT -->|"Teste (12 casos completos)"| CASES["data/manual_test_cases.csv"]

    DT --> APP
    LR --> APP
    CASES -->|"Carregamento opcional"| APP

    APP --> OUT["Classe Prevista, Probabilidades e Alertas OMS"]
    TESTS["tests/test_pipeline.py"] -.->|"Valida"| TRAIN
    TESTS -.->|"Valida"| APP
```

