from pathlib import Path
import pandas as pd
import random

ROOT = Path(__file__).resolve().parents[1]
PROCESSED = ROOT / "data" / "processed"

random.seed(42)

apps = pd.read_csv(PROCESSED / "appliances_clean.csv")

scenario_types = [
    "normal",
    "peak_tariff",
    "tight_window",
    "high_demand",
    "impossible_schedule",
    "invalid_input"
]

records = []
scenario_id = 1

for scenario_type in scenario_types:

    for i in range(100):

        app = apps.sample(
            n=1,
            random_state=scenario_id
        ).iloc[0]

        power = float(app["power_kw"])
        duration = int(app["duration_slots"])
        earliest = int(app["earliest_start"])
        latest = int(app["latest_finish"])

        tariff_multiplier = 1.0
        demand_multiplier = 1.0

        if scenario_type == "peak_tariff":
            tariff_multiplier = round(
                random.uniform(1.2, 2.0), 2
            )

        elif scenario_type == "tight_window":
            latest = earliest + duration

        elif scenario_type == "high_demand":
            demand_multiplier = round(
                random.uniform(1.3, 1.8), 2
            )

        elif scenario_type == "impossible_schedule":
            latest = earliest + duration - 1

        elif scenario_type == "invalid_input":
            power = -abs(power)

        valid = (
            power > 0
            and duration > 0
            and 0 <= earliest <= 23
            and 0 <= latest <= 24
            and earliest + duration <= latest
        )

        records.append({
            "scenario_id": f"SC-{scenario_id:04d}",
            "scenario_type": scenario_type,
            "appliance_id": app["appliance_id"],
            "appliance_name": app["appliance_name"],
            "power_kw": power,
            "duration_slots": duration,
            "earliest_start": earliest,
            "latest_finish": latest,
            "tariff_multiplier": tariff_multiplier,
            "demand_multiplier": demand_multiplier,
            "expected_status": (
                "ACCEPT" if valid else "REJECT"
            )
        })

        scenario_id += 1

df = pd.DataFrame(records)

output = PROCESSED / "ga_scheduling_scenarios.csv"

df.to_csv(output, index=False)

print("GENOPT - GA SCENARIO GENERATION")
print("=" * 45)

print("Total scenarios:", len(df))

print("\nScenario distribution:")
print(df["scenario_type"].value_counts())

print("\nExpected status:")
print(df["expected_status"].value_counts())

print("\nMissing values:", df.isnull().sum().sum())
print("Duplicate IDs:", df["scenario_id"].duplicated().sum())

print("\nGA SCENARIOS GENERATED SUCCESSFULLY")
print("Saved at:", output)