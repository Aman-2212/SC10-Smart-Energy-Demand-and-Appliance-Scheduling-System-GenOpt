from pathlib import Path
import pandas as pd
import numpy as np
import joblib

from sklearn.neural_network import MLPRegressor
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import Pipeline
from sklearn.metrics import (
    mean_absolute_error,
    mean_squared_error,
    r2_score
)

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "processed"
MODELS = ROOT / "models"

FEATURES = ["hour", "temperature_c", "tariff_per_kwh"]
TARGET = "historical_load_kw"


def main():
    train = pd.read_csv(DATA / "train.csv")
    validation = pd.read_csv(DATA / "validation.csv")
    test = pd.read_csv(DATA / "test.csv")

    model = Pipeline([
        ("scaler", StandardScaler()),
        ("ann", MLPRegressor(
            hidden_layer_sizes=(32, 16),
            activation="relu",
            solver="adam",
            learning_rate_init=0.001,
            max_iter=500,
            random_state=42,
            early_stopping=False
        ))
    ])

    print("GENOPT - ANN TRAINING SCRIPT")

    model.fit(train[FEATURES], train[TARGET])

    for name, df in [
        ("Validation", validation),
        ("Test", test)
    ]:
        actual = df[TARGET]
        predicted = model.predict(df[FEATURES])

        print(f"\n{name} Results")
        print("MAE:", round(
            mean_absolute_error(actual, predicted), 4))
        print("RMSE:", round(
            np.sqrt(mean_squared_error(actual, predicted)), 4))
        print("R2:", round(
            r2_score(actual, predicted), 4))

    MODELS.mkdir(parents=True, exist_ok=True)

    joblib.dump(
        model,
        MODELS / "ann_energy_model_script.joblib"
    )

    print("\nANN TRAINING SCRIPT COMPLETED")


if __name__ == "__main__":
    main()