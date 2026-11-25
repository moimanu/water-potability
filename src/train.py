"""Pipeline de treinamento anti-data leakage e extração dos 12 casos de teste manual."""

from pathlib import Path

import joblib
import pandas as pd
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, f1_score, precision_score, recall_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.tree import DecisionTreeClassifier

from features import FEATURE_NAMES, TARGET_COLUMN

RANDOM_STATE = 42
TEST_SIZE = 0.2
CASES_PER_CLASS = 6

BASE_DIR = Path(__file__).resolve().parent.parent
DEFAULT_CSV_PATH = BASE_DIR / "data" / "water_potability.csv"
DEFAULT_MANUAL_CASES_PATH = BASE_DIR / "data" / "manual_test_cases.csv"
DEFAULT_MODELS_DIR = BASE_DIR / "models"

KAGGLE_DATASET_URL = "https://www.kaggle.com/datasets/adityakadiwal/water-potability"


def load_and_validate_dataset(csv_path: Path) -> pd.DataFrame:
    """Carrega o CSV oficial e valida a existência das 9 variáveis de entrada e do alvo."""
    if not csv_path.exists():
        raise FileNotFoundError(
            f"Dataset não encontrado em '{csv_path}'. "
            f"Baixe o arquivo oficial no Kaggle ({KAGGLE_DATASET_URL}) "
            f"e salve-o em 'data/water_potability.csv'."
        )

    dataframe = pd.read_csv(csv_path)
    expected_columns = set(FEATURE_NAMES + [TARGET_COLUMN])
    missing_columns = expected_columns - set(dataframe.columns)
    if missing_columns:
        missing_sorted = ", ".join(sorted(missing_columns))
        raise ValueError(
            f"O arquivo '{csv_path}' não contém as colunas obrigatórias: {missing_sorted}."
        )

    return dataframe[FEATURE_NAMES + [TARGET_COLUMN]].copy()


def extract_manual_test_cases(
    x_test: pd.DataFrame,
    y_test: pd.Series,
    cases_per_class: int = CASES_PER_CLASS,
) -> pd.DataFrame:
    """Seleciona casos completos (sem NaN) do conjunto de teste, equilibrados entre 0 e 1."""
    test_combined = x_test.copy()
    test_combined[TARGET_COLUMN] = y_test

    complete_cases = test_combined.dropna()
    non_potable = complete_cases[complete_cases[TARGET_COLUMN] == 0]
    potable = complete_cases[complete_cases[TARGET_COLUMN] == 1]

    if len(non_potable) < cases_per_class or len(potable) < cases_per_class:
        raise ValueError(
            f"Conjunto de teste não possui ao menos {cases_per_class} amostras completas "
            "por classe para os testes manuais."
        )

    sampled_non_potable = non_potable.sample(n=cases_per_class, random_state=RANDOM_STATE)
    sampled_potable = potable.sample(n=cases_per_class, random_state=RANDOM_STATE)

    manual_cases = pd.concat([sampled_potable, sampled_non_potable], axis=0).reset_index(drop=True)
    manual_cases[TARGET_COLUMN] = manual_cases[TARGET_COLUMN].astype(int)
    return manual_cases


def build_decision_tree_pipeline() -> Pipeline:
    """Cria o pipeline da Árvore de Decisão com imputação por mediana."""
    return Pipeline(
        steps=[
            ("imputer", SimpleImputer(strategy="median")),
            ("classifier", DecisionTreeClassifier(max_depth=5, random_state=RANDOM_STATE)),
        ]
    )


def build_logistic_regression_pipeline() -> Pipeline:
    """Cria o pipeline da Regressão Logística com imputação, padronização e pesos balanceados."""
    return Pipeline(
        steps=[
            ("imputer", SimpleImputer(strategy="median")),
            ("scaler", StandardScaler()),
            (
                "classifier",
                LogisticRegression(
                    class_weight="balanced",
                    max_iter=1000,
                    random_state=RANDOM_STATE,
                ),
            ),
        ]
    )


def run_training(
    csv_path: Path = DEFAULT_CSV_PATH,
    models_dir: Path = DEFAULT_MODELS_DIR,
    manual_cases_path: Path = DEFAULT_MANUAL_CASES_PATH,
) -> dict[str, Path]:
    """Executa o fluxo completo de split estratificado, extração de casos e treino dos modelos."""
    dataframe = load_and_validate_dataset(csv_path)

    x_data = dataframe[FEATURE_NAMES]
    y_data = dataframe[TARGET_COLUMN].astype(int)

    # Divisão estratificada ANTES de qualquer imputação ou escalonamento (evita data leakage)
    x_train, x_test, y_train, y_test = train_test_split(
        x_data,
        y_data,
        test_size=TEST_SIZE,
        stratify=y_data,
        random_state=RANDOM_STATE,
    )

    manual_cases = extract_manual_test_cases(x_test, y_test)
    manual_cases_path.parent.mkdir(parents=True, exist_ok=True)
    manual_cases.to_csv(manual_cases_path, index=False)

    decision_tree_pipeline = build_decision_tree_pipeline()
    decision_tree_pipeline.fit(x_train, y_train)

    logistic_regression_pipeline = build_logistic_regression_pipeline()
    logistic_regression_pipeline.fit(x_train, y_train)

    models_dir.mkdir(parents=True, exist_ok=True)
    decision_tree_path = models_dir / "decision_tree.joblib"
    logistic_regression_path = models_dir / "logistic_regression.joblib"

    joblib.dump(decision_tree_pipeline, decision_tree_path)
    joblib.dump(logistic_regression_pipeline, logistic_regression_path)

    print("=== Treinamento Concluído (SAD Potabilidade da Água) ===")
    print(f"Total de amostras: {len(dataframe)} | Treino: {len(x_train)} | Teste: {len(x_test)}")
    print(f"Casos manuais salvos em: {manual_cases_path} ({len(manual_cases)} linhas sem NaN)")

    for label, model in [
        ("Árvore de Decisão", decision_tree_pipeline),
        ("Regressão Logística", logistic_regression_pipeline),
    ]:
        predictions = model.predict(x_test)
        acc = accuracy_score(y_test, predictions)
        prec = precision_score(y_test, predictions, zero_division=0)
        rec = recall_score(y_test, predictions, zero_division=0)
        f1 = f1_score(y_test, predictions, zero_division=0)
        print(
            f"[{label}] Acurácia: {acc:.2%} | Precisão: {prec:.2%} | "
            f"Recall: {rec:.2%} | F-Score: {f1:.2%}"
        )

    return {
        "decision_tree": decision_tree_path,
        "logistic_regression": logistic_regression_path,
        "manual_cases": manual_cases_path,
    }


if __name__ == "__main__":
    run_training()

