from pathlib import Path
import pandas as pd
import numpy as np

ROOT = Path(__file__).resolve().parents[1]

FILE = ROOT / "data/processed/ga_scheduling_scenarios.csv"

df = pd.read_csv(FILE)

print("GENOPT - GA SCENARIO VALIDATION")
print("=" * 45)

def validate(row):

    numeric = [
        row["power_kw"],
        row["duration_slots"],
        row["earliest_start"],
        row["latest_finish"],
        row["tariff_multiplier"],
        row["demand_multiplier"]
    ]

    if not np.isfinite(numeric).all():
        return "REJECT"

    if row["power_kw"] <= 0:
        return "REJECT"

    if row["duration_slots"] <= 0:
        return "REJECT"

    if not 0 <= row["earliest_start"] <= 23:
        return "REJECT"

    if not 0 <= row["latest_finish"] <= 24:
        return "REJECT"

    if row["tariff_multiplier"] <= 0:
        return "REJECT"

    if row["demand_multiplier"] <= 0:
        return "REJECT"

    available_slots = (
        row["latest_finish"] - row["earliest_start"]
    )

    if row["duration_slots"] > available_slots:
        return "REJECT"

    return "ACCEPT"


df["actual_status"] = df.apply(validate, axis=1)

mismatches = (
    df["expected_status"] != df["actual_status"]
).sum()

missing = df.isnull().sum().sum()
duplicates = df["scenario_id"].duplicated().sum()

accepted = (df["actual_status"] == "ACCEPT").sum()
rejected = (df["actual_status"] == "REJECT").sum()

print("Total scenarios:", len(df))
print("Missing values:", missing)
print("Duplicate IDs:", duplicates)
print("Accepted scenarios:", accepted)
print("Rejected scenarios:", rejected)
print("Status mismatches:", mismatches)

print("\nScenario-wise validation:")

print(pd.crosstab(
    df["scenario_type"],
    df["actual_status"]
))

if (
    len(df) == 600
    and missing == 0
    and duplicates == 0
    and mismatches == 0
    and accepted == 400
    and rejected == 200
):
    print("\nGA SCENARIO VALIDATION PASSED")
else:
    print("\nGA SCENARIO VALIDATION FAILED")
    raise SystemExit(1)