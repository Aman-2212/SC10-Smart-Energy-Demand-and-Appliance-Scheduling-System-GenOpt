from pathlib import Path
from functools import lru_cache
import math
import joblib
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
MODEL_PATH = ROOT / "models" / "ann_energy_model.joblib"

FEATURES = [
    "hour",
    "temperature_c",
    "tariff_per_kwh"
]


def validate_inputs(hour, temperature, tariff):

    values = {
        "Hour": hour,
        "Temperature": temperature,
        "Tariff": tariff
    }

    cleaned = {}

    for name, value in values.items():

        if value is None or str(value).strip() == "":
            raise ValueError(f"{name}: value is required.")

        try:
            number = float(value)
        except (ValueError, TypeError):
            raise ValueError(f"{name}: enter a valid number.")

        if not math.isfinite(number):
            raise ValueError(f"{name}: invalid numeric value.")

        cleaned[name] = number

    h = cleaned["Hour"]
    t = cleaned["Temperature"]
    r = cleaned["Tariff"]

    if not h.is_integer() or not 0 <= h <= 23:
        raise ValueError("Hour must be an integer from 0 to 23.")

    if not 0 <= t <= 60:
        raise ValueError("Temperature must be between 0 and 60 C.")

    if r < 0:
        raise ValueError("Tariff cannot be negative.")

    return int(h), t, r


@lru_cache(maxsize=1)
def load_model():

    if not MODEL_PATH.exists():
        raise FileNotFoundError("Saved ANN model not found.")

    return joblib.load(MODEL_PATH)


def predict_demand(hour, temperature, tariff):

    hour, temperature, tariff = validate_inputs(
        hour, temperature, tariff
    )

    inputs = pd.DataFrame(
        [[hour, temperature, tariff]],
        columns=FEATURES
    )

    model = load_model()

    prediction = float(model.predict(inputs)[0])

    if not math.isfinite(prediction):
        raise ValueError("Model returned an invalid prediction.")

    return max(0.0, prediction)


if __name__ == "__main__":

    demand = predict_demand(18, 30, 10)

    print("GENOPT - ANN INFERENCE")
    print(f"Predicted demand: {demand:.4f} kW")
    print("ANN INFERENCE SUCCESSFUL")