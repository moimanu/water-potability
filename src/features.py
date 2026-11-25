"""Definição centralizada das 9 variáveis físico-químicas e faixas de referência (OMS)."""

from typing import TypedDict


class FeatureMetadata(TypedDict):
    key: str
    label: str
    unit: str
    min_val: float
    max_val: float
    default: float
    step: float
    oms_range: tuple[float, float]
    oms_label: str


TARGET_COLUMN = "Potability"

FEATURES: list[FeatureMetadata] = [
    {
        "key": "ph",
        "label": "pH (Equilíbrio Ácido-Base)",
        "unit": "0–14",
        "min_val": 0.0,
        "max_val": 14.0,
        "default": 7.0,
        "step": 0.01,
        "oms_range": (6.5, 8.5),
        "oms_label": "OMS: 6,5 a 8,5",
    },
    {
        "key": "Hardness",
        "label": "Dureza (Hardness)",
        "unit": "mg/L",
        "min_val": 0.0,
        "max_val": 1000.0,
        "default": 196.0,
        "step": 0.1,
        "oms_range": (60.0, 300.0),
        "oms_label": "OMS: 60 a 300 mg/L",
    },
    {
        "key": "Solids",
        "label": "Sólidos Dissolvidos (Solids)",
        "unit": "ppm",
        "min_val": 0.0,
        "max_val": 100000.0,
        "default": 500.0,
        "step": 1.0,
        "oms_range": (0.0, 1000.0),
        "oms_label": "OMS: até 1.000 ppm",
    },
    {
        "key": "Chloramines",
        "label": "Cloraminas (Chloramines)",
        "unit": "ppm",
        "min_val": 0.0,
        "max_val": 30.0,
        "default": 3.5,
        "step": 0.01,
        "oms_range": (0.0, 4.0),
        "oms_label": "OMS: até 4,0 ppm",
    },
    {
        "key": "Sulfate",
        "label": "Sulfato (Sulfate)",
        "unit": "mg/L",
        "min_val": 0.0,
        "max_val": 1000.0,
        "default": 240.0,
        "step": 0.1,
        "oms_range": (0.0, 250.0),
        "oms_label": "OMS: até 250 mg/L",
    },
    {
        "key": "Conductivity",
        "label": "Condutividade (Conductivity)",
        "unit": "μS/cm",
        "min_val": 0.0,
        "max_val": 2000.0,
        "default": 350.0,
        "step": 0.1,
        "oms_range": (0.0, 400.0),
        "oms_label": "OMS: até 400 μS/cm",
    },
    {
        "key": "Organic_carbon",
        "label": "Carbono Orgânico (Organic_carbon)",
        "unit": "ppm",
        "min_val": 0.0,
        "max_val": 100.0,
        "default": 2.0,
        "step": 0.01,
        "oms_range": (0.0, 4.0),
        "oms_label": "EPA/OMS: até 4,0 ppm",
    },
    {
        "key": "Trihalomethanes",
        "label": "Trihalometanos (Trihalomethanes)",
        "unit": "μg/L",
        "min_val": 0.0,
        "max_val": 500.0,
        "default": 65.0,
        "step": 0.1,
        "oms_range": (0.0, 80.0),
        "oms_label": "OMS: até 80 μg/L",
    },
    {
        "key": "Turbidity",
        "label": "Turbidez (Turbidity)",
        "unit": "NTU",
        "min_val": 0.0,
        "max_val": 50.0,
        "default": 3.5,
        "step": 0.01,
        "oms_range": (0.0, 5.0),
        "oms_label": "OMS: até 5,0 NTU",
    },
]

FEATURE_NAMES: list[str] = [feature["key"] for feature in FEATURES]


def check_oms_alerts(sample_values: dict[str, float]) -> list[str]:
    """Retorna alertas legíveis para cada parâmetro fora da faixa de referência (OMS)."""
    alerts: list[str] = []
    for feature in FEATURES:
        key = feature["key"]
        value = sample_values[key]
        oms_min, oms_max = feature["oms_range"]
        if value < oms_min or value > oms_max:
            alerts.append(
                f"{feature['label']}: {value:.2f} {feature['unit']} "
                f"(fora da referência — {feature['oms_label']})"
            )
    return alerts

