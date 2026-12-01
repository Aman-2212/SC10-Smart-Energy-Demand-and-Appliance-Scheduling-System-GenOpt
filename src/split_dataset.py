from pathlib import Path
import pandas as pd
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
PROCESSED = ROOT / "data" / "processed"

FILE = PROCESSED / "energy_demand_dataset.csv"

df = pd.read_csv(FILE)

print("GENOPT - DATASET VALIDATION")
print("=" * 40)

required = [
    "date",
    "hour",
    "historical_load_kw",
    "temperature_c",
    "tariff_per_kwh"
]

errors = []

# Check required columns
if not set(required).issubset(df.columns):
    raise SystemExit("ERROR: Missing required columns")

# Check missing values
if df[required].isnull().any().any():
    errors.append("Missing values detected")

# Validate numeric columns
for col in required[1:]:
    df[col] = pd.to_numeric(df[col], errors="coerce")
    if not np.isfinite(df[col]).all():
        errors.append(f"Invalid numeric values: {col}")

# Validate dates
df["date"] = pd.to_datetime(df["date"], errors="coerce")

if df["date"].isnull().any():
    errors.append("Invalid dates")

# Check duplicate timestamps
if df.duplicated(["date", "hour"]).any():
    errors.append("Duplicate hourly records")

# Validate dataset size
if len(df) != 10800:
    errors.append("Unexpected dataset size")

# Validate hourly values
if not df["hour"].isin(range(24)).all():
    errors.append("Invalid hour values")

if (df["historical_load_kw"] < 0).any():
    errors.append("Negative energy demand")

if (df["tariff_per_kwh"] < 0).any():
    errors.append("Negative tariff")

if errors:
    print("DATASET VALIDATION FAILED")
    for error in errors:
        print("ERROR:", error)
    raise SystemExit(1)

# Sort chronologically
df = df.sort_values(
    ["date", "hour"]
).reset_index(drop=True)

# Check continuous hourly timestamps
timestamps = df["date"] + pd.to_timedelta(
    df["hour"], unit="h"
)

if not timestamps.diff().dropna().eq(
    pd.Timedelta(hours=1)
).all():
    raise SystemExit("ERROR: Missing hourly timestamps")

print("DATASET VALIDATION PASSED")

# Chronological splitting
total = len(df)
train_end = total * 70 // 100
val_end = total * 85 // 100

train = df.iloc[:train_end]
validation = df.iloc[train_end:val_end]
test = df.iloc[val_end:]

# Save datasets
train.to_csv(
    PROCESSED / "train.csv", index=False
)

validation.to_csv(
    PROCESSED / "validation.csv", index=False
)

test.to_csv(
    PROCESSED / "test.csv", index=False
)

print("\nDATASET SPLIT RESULTS")
print("=" * 40)
print("Total records:", total)
print("Training records:", len(train))
print("Validation records:", len(validation))
print("Testing records:", len(test))

print("\nDATASET SPLITTING COMPLETED")