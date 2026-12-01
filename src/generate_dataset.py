from pathlib import Path
import pandas as pd
import random
import math

ROOT = Path(__file__).resolve().parents[1]
PROCESSED = ROOT / "data" / "processed"

random.seed(42)

# Load cleaned starter dataset
base = pd.read_csv(
    PROCESSED / "hourly_load_clean.csv"
).set_index("hour")

records = []

DAYS = 450

dates = pd.date_range(
    start="2025-01-01",
    periods=DAYS,
    freq="D"
)

for day in dates:

    daily_factor = random.uniform(0.85, 1.15)

    for hour in range(24):

        base_load = float(
            base.loc[hour, "historical_load_kw"]
        )

        base_temp = float(
            base.loc[hour, "temperature_c"]
        )

        seasonal = 5 * math.sin(
            2 * math.pi * (day.dayofyear - 80) / 365
        )

        temperature = round(
            base_temp + seasonal +
            random.uniform(-2, 2), 2
        )

        demand = round(
            max(0, base_load * daily_factor +
                0.03 * max(0, temperature - 25) +
                random.uniform(-0.15, 0.15)), 2
        )

        # Simulated time-of-use tariff
        if 18 <= hour < 22:
            tariff = 10.0
        elif 0 <= hour < 6:
            tariff = 4.0
        else:
            tariff = 6.0

        records.append({
            "date": day.strftime("%Y-%m-%d"),
            "hour": hour,
            "historical_load_kw": demand,
            "temperature_c": temperature,
            "tariff_per_kwh": tariff
        })

df = pd.DataFrame(records)

output = PROCESSED / "energy_demand_dataset.csv"

df.to_csv(output, index=False)

print("GENOPT - DATASET GENERATION")
print("=" * 40)
print("Total days:", DAYS)
print("Total records:", len(df))
print("Missing values:", df.isnull().sum().sum())
print("Duplicate records:", df.duplicated().sum())
print("Dataset type: Synthetic")
print("\nDATASET GENERATED SUCCESSFULLY")
print("Saved at:", output)