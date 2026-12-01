from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"
PROCESSED = ROOT / "data" / "processed"

# Load original datasets
load = pd.read_csv(RAW / "hourly_load.csv")
apps = pd.read_csv(RAW / "appliances.csv")

print("GENOPT - STEP 2 DATA PREPARATION")
print("=" * 40)

# Original dataset information
print("Original load records:", len(load))
print("Original appliance records:", len(apps))

# Check missing values
print("\nMissing values:")
print("Load data:", load.isnull().sum().sum())
print("Appliance data:", apps.isnull().sum().sum())

# Check and remove duplicate rows
print("\nDuplicate rows:")
print("Load data:", load.duplicated().sum())
print("Appliance data:", apps.duplicated().sum())

load = load.drop_duplicates()
apps = apps.drop_duplicates()

# Validate data
errors = []

if load.isnull().any().any():
    errors.append("Missing values in load data")

if apps.isnull().any().any():
    errors.append("Missing values in appliance data")

if not load["hour"].between(0, 23).all():
    errors.append("Invalid hour values")

if sorted(load["hour"].tolist()) != list(range(24)):
    errors.append("Expected one record for each hour")

if (load["historical_load_kw"] < 0).any():
    errors.append("Negative load values")

if (load["tariff_per_kwh"] < 0).any():
    errors.append("Negative tariff values")

if (apps["power_kw"] <= 0).any():
    errors.append("Invalid appliance power")

if (apps["duration_slots"] <= 0).any():
    errors.append("Invalid appliance duration")

if not apps["earliest_start"].between(0, 23).all():
    errors.append("Invalid start time")

if not apps["latest_finish"].between(0, 24).all():
    errors.append("Invalid finish time")

if (apps["earliest_start"] +
    apps["duration_slots"] >
    apps["latest_finish"]).any():
    errors.append("Impossible appliance schedule")

if apps["appliance_id"].duplicated().any():
    errors.append("Duplicate appliance ID")

if errors:
    print("\nDATA VALIDATION FAILED")
    for error in errors:
        print("ERROR:", error)
    raise SystemExit(1)

# Sort hourly data
load = load.sort_values("hour")

# Create processed folder
PROCESSED.mkdir(parents=True, exist_ok=True)

# Save cleaned datasets
load.to_csv(
    PROCESSED / "hourly_load_clean.csv",
    index=False
)

apps.to_csv(
    PROCESSED / "appliances_clean.csv",
    index=False
)

print("\nClean load records:", len(load))
print("Clean appliance records:", len(apps))

print("\nSTEP 2 STARTER DATA VALIDATION PASSED")
print("Processed datasets saved successfully.")