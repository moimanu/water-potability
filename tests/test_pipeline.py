"""Testes unitários de invariantes do pipeline, anti-data leakage e validação de entrada."""

from pathlib import Path

import joblib
import numpy as np
import pandas as pd
import pytest
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.tree import DecisionTreeClassifier

from features import FEATURE_NAMES, FEATURES, TARGET_COLUMN, check_oms_alerts
from train import (
    DEFAULT_CSV_PATH,
    RANDOM_STATE,
    TEST_SIZE,
    load_and_validate_dataset,
    run_training,
)


def test_missing_csv_raises_explicit_error(tmp_path: Path) -> None:
    """TE-02: Executar sem water_potability.csv deve falhar com instrução clara sobre o Kaggle."""
    missing_csv = tmp_path / "water_potability.csv"
    with pytest.raises(FileNotFoundError, match="Kaggle"):
        run_training(
            csv_path=missing_csv,
            models_dir=tmp_path / "models",
            manual_cases_path=tmp_path / "manual_test_cases.csv",
        )


def test_missing_columns_raises_value_error(tmp_path: Path) -> None:
    """Valida que CSV incompleto é rejeitado antes do treinamento."""
    invalid_csv = tmp_path / "invalid.csv"
    pd.DataFrame({"ph": [7.0], "Potability": [1]}).to_csv(invalid_csv, index=False)

    with pytest.raises(ValueError, match="colunas obrigatórias"):
        load_and_validate_dataset(invalid_csv)


def test_training_generates_models_and_balanced_manual_cases(tmp_path: Path) -> None:
    """TP-01 & TE-01: Verifica geração dos modelos, ausência de NaN, equilíbrio 6/6 e anti-leakage."""
    assert DEFAULT_CSV_PATH.exists(), "data/water_potability.csv deve existir para o teste."

    models_dir = tmp_path / "models"
    manual_cases_path = tmp_path / "manual_test_cases.csv"

    outputs = run_training(
        csv_path=DEFAULT_CSV_PATH,
        models_dir=models_dir,
        manual_cases_path=manual_cases_path,
    )

    assert outputs["decision_tree"].exists()
    assert outputs["logistic_regression"].exists()
    assert outputs["manual_cases"].exists()

    manual_df = pd.read_csv(manual_cases_path)
    assert list(manual_df.columns) == FEATURE_NAMES + [TARGET_COLUMN]
    assert len(manual_df) == 12
    assert int(manual_df.isna().sum().sum()) == 0
    assert int((manual_df[TARGET_COLUMN] == 1).sum()) == 6
    assert int((manual_df[TARGET_COLUMN] == 0).sum()) == 6

    # Garante que todos os valores extraídos cabem nos limites configurados da GUI
    for feature in FEATURES:
        col = manual_df[feature["key"]]
        assert (col >= feature["min_val"]).all()
        assert (col <= feature["max_val"]).all()

    # Garante que nenhum dos 12 casos manuais pertence ao conjunto de treino (anti-leakage)
    full_df = load_and_validate_dataset(DEFAULT_CSV_PATH)
    x_train, _, _, _ = train_test_split(
        full_df[FEATURE_NAMES],
        full_df[TARGET_COLUMN].astype(int),
        test_size=TEST_SIZE,
        stratify=full_df[TARGET_COLUMN].astype(int),
        random_state=RANDOM_STATE,
    )
    overlap = pd.merge(
        x_train.dropna().round(8),
        manual_df[FEATURE_NAMES].round(8),
        how="inner",
    )
    assert len(overlap) == 0


def test_exported_pipelines_structure_and_inference(tmp_path: Path) -> None:
    """TP-02: Verifica passos internos dos pipelines e saída válida de predict / predict_proba."""
    models_dir = tmp_path / "models"
    manual_cases_path = tmp_path / "manual_test_cases.csv"
    run_training(
        csv_path=DEFAULT_CSV_PATH,
        models_dir=models_dir,
        manual_cases_path=manual_cases_path,
    )

    dt_pipeline = joblib.load(models_dir / "decision_tree.joblib")
    lr_pipeline = joblib.load(models_dir / "logistic_regression.joblib")

    assert isinstance(dt_pipeline.named_steps["imputer"], SimpleImputer)
    assert dt_pipeline.named_steps["imputer"].strategy == "median"
    assert isinstance(dt_pipeline.named_steps["classifier"], DecisionTreeClassifier)
    assert dt_pipeline.named_steps["classifier"].max_depth == 5

    assert isinstance(lr_pipeline.named_steps["imputer"], SimpleImputer)
    assert isinstance(lr_pipeline.named_steps["scaler"], StandardScaler)
    assert isinstance(lr_pipeline.named_steps["classifier"], LogisticRegression)
    assert lr_pipeline.named_steps["classifier"].class_weight == "balanced"

    sample = pd.read_csv(manual_cases_path)[FEATURE_NAMES].iloc[[0]]
    for model in (dt_pipeline, lr_pipeline):
        pred = model.predict(sample)
        proba = model.predict_proba(sample)
        assert pred[0] in (0, 1)
        assert proba.shape == (1, 2)
        assert np.isclose(proba.sum(), 1.0)
        assert ((proba >= 0.0) & (proba <= 1.0)).all()


def test_oms_alerts_detection() -> None:
    """Verifica geração de alertas para valores dentro e fora das faixas da OMS."""
    safe_sample = {feature["key"]: feature["default"] for feature in FEATURES}
    assert check_oms_alerts(safe_sample) == []

    unsafe_sample = dict(safe_sample)
    unsafe_sample["ph"] = 4.5
    unsafe_sample["Turbidity"] = 8.0
    alerts = check_oms_alerts(unsafe_sample)
    assert len(alerts) == 2
    assert any("pH" in alert for alert in alerts)
    assert any("Turbidez" in alert for alert in alerts)


def test_gui_dropdown_loads_case_and_keeps_manual_editing() -> None:
    """TP-03: Selecionar um caso no dropdown preenche os 9 campos e mantém digitação livre."""
    from streamlit.testing.v1 import AppTest

    from app import BASE_DIR, MANUAL_CASES_PATH

    assert MANUAL_CASES_PATH.exists(), "data/manual_test_cases.csv deve existir para o teste."
    manual_df = pd.read_csv(MANUAL_CASES_PATH)
    first_case = manual_df.iloc[0]

    app_test = AppTest.from_file(BASE_DIR / "src" / "app.py").run()
    assert not app_test.exception

    # Seleciona o Caso 01 no dropdown e verifica preenchimento automático dos 9 campos
    preset_selectbox = app_test.selectbox(key="selected_preset_case")
    case_01_option = preset_selectbox.options[1]
    preset_selectbox.select(case_01_option).run()
    assert not app_test.exception

    for feature_name in FEATURE_NAMES:
        assert np.isclose(
            app_test.session_state[f"input_{feature_name}"],
            float(first_case[feature_name]),
        )

    # Edita manualmente um campo após selecionar o preset e alterna o modelo
    app_test.number_input(key="input_ph").set_value(7.25).run()
    assert not app_test.exception
    assert np.isclose(app_test.session_state["input_ph"], 7.25)

    app_test.radio(key="selected_model").set_value("Regressão Logística").run()
    assert not app_test.exception
    assert np.isclose(app_test.session_state["input_ph"], 7.25)
    assert np.isclose(
        app_test.session_state["input_Hardness"],
        float(first_case["Hardness"]),
    )


