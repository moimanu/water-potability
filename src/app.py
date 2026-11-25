"""Interface gráfica em Streamlit para o SAD de Classificação de Potabilidade da Água."""

from pathlib import Path

import joblib
import numpy as np
import pandas as pd
import streamlit as st
from sklearn.pipeline import Pipeline

from features import FEATURE_NAMES, FEATURES, TARGET_COLUMN, check_oms_alerts

BASE_DIR = Path(__file__).resolve().parent.parent
DECISION_TREE_PATH = BASE_DIR / "models" / "decision_tree.joblib"
LOGISTIC_REGRESSION_PATH = BASE_DIR / "models" / "logistic_regression.joblib"
MANUAL_CASES_PATH = BASE_DIR / "data" / "manual_test_cases.csv"

MODEL_OPTIONS = ("Árvore de Decisão", "Regressão Logística")
FREE_INPUT_OPTION = "Preenchimento manual livre"


@st.cache_resource
def load_models() -> dict[str, Pipeline]:
    """Carrega em cache os pipelines exportados pelo script de treinamento."""
    return {
        "Árvore de Decisão": joblib.load(DECISION_TREE_PATH),
        "Regressão Logística": joblib.load(LOGISTIC_REGRESSION_PATH),
    }


def load_manual_cases(csv_path: Path = MANUAL_CASES_PATH) -> dict[str, pd.Series]:
    """Lê os casos de teste manual e monta o dicionário de opções para o dropdown."""
    if not csv_path.exists():
        return {}

    dataframe = pd.read_csv(csv_path)
    cases: dict[str, pd.Series] = {}
    for idx, row in dataframe.iterrows():
        real_class = int(row[TARGET_COLUMN])
        real_label = "Potável (1)" if real_class == 1 else "Não Potável (0)"
        option_label = (
            f"Caso {int(idx) + 1:02d} — Rótulo Real: {real_label} "
            f"(pH={row['ph']:.2f}, Dureza={row['Hardness']:.1f})"
        )
        cases[option_label] = row
    return cases


def initialize_input_state() -> None:
    """Inicializa os 9 campos no session_state para preservar valores ao trocar de modelo."""
    for feature in FEATURES:
        state_key = f"input_{feature['key']}"
        if state_key not in st.session_state:
            st.session_state[state_key] = float(feature["default"])


def apply_selected_case(cases_lookup: dict[str, pd.Series]) -> None:
    """Preenche os 9 campos no session_state quando um caso predefinido é escolhido."""
    selected_option = st.session_state.get("selected_preset_case", FREE_INPUT_OPTION)
    if selected_option in cases_lookup:
        selected_row = cases_lookup[selected_option]
        for feature_name in FEATURE_NAMES:
            st.session_state[f"input_{feature_name}"] = float(selected_row[feature_name])


def render_app() -> None:
    st.set_page_config(
        page_title="SAD — Potabilidade da Água",
        layout="wide",
    )

    st.title("SAD — Classificação de Potabilidade da Água")
    st.markdown(
        "Sistema de Apoio à Decisão para análise físico-química de amostras de água "
        "comparando **Árvore de Decisão** e **Regressão Logística**."
    )

    if not DECISION_TREE_PATH.exists() or not LOGISTIC_REGRESSION_PATH.exists():
        st.error(
            "Modelos treinados não encontrados na pasta `models/`. "
            "Execute `uv run python src/train.py` antes de iniciar a interface."
        )
        st.stop()

    models = load_models()
    cases_lookup = load_manual_cases()
    initialize_input_state()

    st.subheader("1. Seleção da Técnica de Classificação")
    selected_model_name = st.radio(
        "Método de Classificação:",
        options=MODEL_OPTIONS,
        horizontal=True,
        key="selected_model",
    )

    st.subheader("2. Parâmetros Físico-Químicos da Amostra")
    if cases_lookup:
        dropdown_options = [FREE_INPUT_OPTION, *cases_lookup.keys()]
        selected_case_label = st.selectbox(
            "Carregar caso de teste do conjunto reservado (opcional):",
            options=dropdown_options,
            key="selected_preset_case",
            on_change=apply_selected_case,
            args=(cases_lookup,),
        )
    else:
        selected_case_label = FREE_INPUT_OPTION

    st.caption(
        "Selecione um caso acima para preencher os campos rapidamente ou digite/edite "
        "qualquer parâmetro manualmente. Os valores permanecem preservados ao alternar o modelo."
    )

    columns = st.columns(3)
    current_inputs: dict[str, float] = {}

    for index, feature in enumerate(FEATURES):
        column = columns[index % 3]
        state_key = f"input_{feature['key']}"
        field_label = f"{feature['label']} [{feature['unit']}] — {feature['oms_label']}"

        with column:
            value = st.number_input(
                label=field_label,
                min_value=float(feature["min_val"]),
                max_value=float(feature["max_val"]),
                step=float(feature["step"]),
                format="%.4f",
                key=state_key,
            )
            current_inputs[feature["key"]] = float(value)

    if selected_case_label in cases_lookup:
        preset_row = cases_lookup[selected_case_label]
        matches_preset = all(
            np.isclose(current_inputs[name], float(preset_row[name]), atol=1e-4)
            for name in FEATURE_NAMES
        )
        if matches_preset:
            real_class = int(preset_row[TARGET_COLUMN])
            real_text = "Potável (Classe 1)" if real_class == 1 else "Não Potável (Classe 0)"
            st.caption(
                f"Referência do caso selecionado (conjunto de teste): **{real_text}** "
                "— exibido apenas para conferência visual (VP/FP/VN/FN); não é enviado ao modelo."
            )
        else:
            st.caption("Valores ajustados manualmente a partir do caso selecionado.")

    st.divider()
    classify_clicked = st.button("Classificar", type="primary", width="stretch")

    if classify_clicked:
        pipeline = models[selected_model_name]
        sample_df = pd.DataFrame([current_inputs], columns=FEATURE_NAMES)
        predicted_class = int(pipeline.predict(sample_df)[0])
        probabilities = pipeline.predict_proba(sample_df)[0]

        st.session_state["last_classification"] = {
            "model_name": selected_model_name,
            "predicted_class": predicted_class,
            "prob_non_potable": float(probabilities[0]),
            "prob_potable": float(probabilities[1]),
            "inputs_snapshot": dict(current_inputs),
            "alerts": check_oms_alerts(current_inputs),
        }

    result = st.session_state.get("last_classification")
    if result is not None:
        is_stale = (
            result["model_name"] != selected_model_name
            or result["inputs_snapshot"] != current_inputs
        )
        if is_stale:
            st.info(
                f"Você alterou o método para **{selected_model_name}** ou editou algum parâmetro. "
                "Clique em **Classificar** para atualizar o diagnóstico."
            )
        else:
            st.subheader(f"3. Resultado da Análise — {result['model_name']}")
            predicted_class = result["predicted_class"]
            confidence = (
                result["prob_potable"]
                if predicted_class == 1
                else result["prob_non_potable"]
            )

            if predicted_class == 1:
                st.success(
                    f"**Classificação Prevista: POTÁVEL (Classe 1)** — "
                    f"Confiança do modelo: **{confidence * 100:.2f}%**"
                )
            else:
                st.error(
                    f"**Classificação Prevista: NÃO POTÁVEL (Classe 0)** — "
                    f"Confiança do modelo: **{confidence * 100:.2f}%**"
                )

            metric_col1, metric_col2, metric_col3 = st.columns(3)
            metric_col1.metric("Método Utilizado", result["model_name"])
            metric_col2.metric(
                "Probabilidade — Potável (1)",
                f"{result['prob_potable'] * 100:.2f}%",
            )
            metric_col3.metric(
                "Probabilidade — Não Potável (0)",
                f"{result['prob_non_potable'] * 100:.2f}%",
            )

            st.markdown("#### Verificação de Faixas de Referência (OMS)")
            alerts: list[str] = result["alerts"]
            if not alerts:
                st.info(
                    "Todos os 9 parâmetros inseridos estão dentro das faixas de referência da OMS."
                )
            else:
                st.warning(
                    f"Foram identificados **{len(alerts)} parâmetro(s)** fora da faixa de "
                    "referência individual da OMS:"
                )
                for alert in alerts:
                    st.markdown(f"- {alert}")


if __name__ == "__main__":
    render_app()
