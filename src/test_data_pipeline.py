from pathlib import Path
import pandas as pd
import tempfile
import subprocess
import shutil
import sys

ROOT = Path(__file__).resolve().parents[1]

SOURCE = ROOT / "data/processed/energy_demand_dataset.csv"
SCRIPT = ROOT / "src/split_dataset.py"

original = pd.read_csv(SOURCE)

passed = 0
failed = 0


def run_test(name, data, expected_success):

    global passed, failed

    with tempfile.TemporaryDirectory() as folder:

        temp = Path(folder)

        processed = temp / "data/processed"
        processed.mkdir(parents=True)

        src = temp / "src"
        src.mkdir()

        shutil.copy(SCRIPT, src / "split_dataset.py")

        if data is not None:
            data.to_csv(
                processed / "energy_demand_dataset.csv",
                index=False
            )

        result = subprocess.run(
            [sys.executable, str(src / "split_dataset.py")],
            capture_output=True,
            text=True
        )

        actual_success = result.returncode == 0

        expected = "ACCEPT" if expected_success else "REJECT"
        actual = "ACCEPT" if actual_success else "REJECT"

        print(f"\n{name}")
        print("Expected:", expected)
        print("Actual:", actual)

        if actual_success == expected_success:
            print("TEST PASSED")
            passed += 1
        else:
            print("TEST FAILED")
            failed += 1

        if not actual_success:
            print(result.stdout.strip())
            if result.stderr:
                print(result.stderr.strip())


print("GENOPT - DATA PIPELINE TESTING")
print("=" * 40)

# TC01 - Valid dataset
run_test("TC01 - Valid dataset", original.copy(), True)

# TC02 - Missing values
data = original.copy()
data.loc[0, "temperature_c"] = float("nan")
run_test("TC02 - Missing values", data, False)

# TC03 - Negative demand
data = original.copy()
data.loc[0, "historical_load_kw"] = -5
run_test("TC03 - Negative demand", data, False)

# TC04 - Invalid hour
data = original.copy()
data.loc[0, "hour"] = 25
run_test("TC04 - Invalid hour", data, False)

# TC05 - Duplicate timestamp
data = original.copy()
data.loc[1, ["date", "hour"]] = data.loc[0, ["date", "hour"]]
run_test("TC05 - Duplicate timestamp", data, False)

# TC06 - Missing file
run_test("TC06 - Missing CSV file", None, False)

print("\n" + "=" * 40)
print("FINAL TEST SUMMARY")
print("Total tests:", passed + failed)
print("Passed:", passed)
print("Failed:", failed)

if failed == 0:
    print("ALL DATA PIPELINE TESTS PASSED")
else:
    print("SOME TESTS FAILED")
    raise SystemExit(1)