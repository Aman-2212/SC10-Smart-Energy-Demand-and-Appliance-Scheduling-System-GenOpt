from pathlib import Path
import pandas as pd
import numpy as np

from product_predict import predict_demand
from ga_scheduler import optimize_schedule

ROOT = Path(__file__).resolve().parents[1]
EVIDENCE = ROOT / "results" / "step5"

tariffs = [4]*6 + [6]*12 + [10]*4 + [6]*2

predictions = [
    predict_demand(h, 30, tariffs[h])
    for h in range(24)
]

forecast = pd.read_csv(
    EVIDENCE / "genopt_forecast.csv"
)

assert forecast["Hour"].tolist() == list(range(24))

assert np.allclose(
    forecast["Tariff (INR/kWh)"], tariffs
)

assert np.allclose(
    predictions,
    forecast["Predicted Demand (kW)"]
)

result = optimize_schedule(
    2.0, 2, 18, 24, tariffs
)

schedule = pd.read_csv(
    EVIDENCE / "genopt_schedule.csv"
)

checks = {
    "Start Hour": "start_hour",
    "Finish Hour": "end_hour",
    "Energy (kWh)": "energy_kwh",
    "Baseline Cost (INR)": "baseline_cost",
    "Optimized Cost (INR)": "optimized_cost",
    "Savings (INR)": "savings"
}

assert len(schedule) == 1

for column, key in checks.items():
    assert np.isclose(
        schedule.iloc[0][column],
        result[key]
    ), f"Mismatch: {column}"

print("GENOPT - PRODUCT CONSISTENCY CHECK")
print("=" * 40)
print("ANN Forecast Consistency: PASSED")
print("GA Schedule Consistency: PASSED")
print(f"Peak Demand: {max(predictions):.2f} kW")
print(f"Daily Energy: {sum(predictions):.2f} kWh")
print(f"Estimated Savings: INR {result['savings']}")
print("STEP 5 CONSISTENCY CHECK PASSED")