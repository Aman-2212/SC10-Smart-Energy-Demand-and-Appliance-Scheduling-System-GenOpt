# Step 2 - Data Preparation and Validation

## Project Information
- Project Code: SC10
- Team Name: GenOpt
- Project Title: Smart Energy Demand and Appliance Scheduling System

## 1. Objective
Prepare a structured, clean and reproducible dataset for electricity demand forecasting and appliance scheduling.

## 2. Dataset Source
- Source: Team-generated synthetic data
- Original hourly load records: 24
- Original appliance records: 5
- Generated hourly records: 10,800
- Total duration: 450 days
- Source URL: Not applicable
- Random seed: 42

## 3. Data Preparation Pipeline
1. Preserve original datasets in data/raw/.
2. Inspect missing values and duplicate records.
3. Clean and validate starter datasets.
4. Generate synthetic hourly energy-demand records.
5. Validate and sort records chronologically.
6. Split the dataset into training, validation and testing sets.
7. Save processed datasets and validation evidence.

## 4. Dataset Features

| Feature | Description |
|---|---|
| date | Date of energy demand record |
| hour | Hour of the day (0-23) |
| historical_load_kw | Simulated electricity demand in kW |
| temperature_c | Simulated temperature in Celsius |
| tariff_per_kwh | Simulated electricity price per kWh |

## 5. Validation Results

| Check | Result |
|---|---|
| Total generated records | 10800 |
| Missing values | 0 |
| Duplicate records | 0 |
| Hourly timestamp continuity | PASS |
| Numeric value validation | PASS |
| Non-negative demand | PASS |
| Non-negative tariff | PASS |
| Starter appliance validation | PASS |

## 6. Dataset Splitting

| Dataset | Percentage | Records |
|---|---|---|
| Training | 70% | 7560 |
| Validation | 15% | 1620 |
| Testing | 15% | 1620 |
| Total | 100% | 10800 |

Chronological splitting is used to prevent future records from entering the training dataset.

## 7. Reproducibility

Run the following commands from the project root:

```bash
python src/prepare_data.py
python src/generate_dataset.py
python src/split_dataset.py
```

## 8. Validation Evidence

Validation results are available in:

results/step2/validation_results.txt

## 9. Limitations
- The dataset is synthetic and does not represent actual electricity measurements.
- Electricity tariffs and temperature variations are simulated.
- Performance on real-world data has not been established.
- Missing-file rejection works, but user-friendly error handling needs improvement.
- Model training and optimization are outside the current data preparation stage.

## 10. Current Status
- Raw data preservation: Completed
- Starter data cleaning: Completed
- Synthetic dataset generation: Completed
- Dataset validation: Completed
- Chronological splitting: Completed
- Additional testing: Completed (6/6 tests passed)
- Final GitHub submission: Pending
## 11. Data Pipeline Testing

| Test Case | Expected | Actual | Status |
|---|---|---|---|
| Valid dataset | Accept | Accept | PASS |
| Missing values | Reject | Reject | PASS |
| Negative demand | Reject | Reject | PASS |
| Invalid hour | Reject | Reject | PASS |
| Duplicate timestamp | Reject | Reject | PASS |
| Missing CSV file | Reject | Reject | PASS |

- Total tests: 6
- Passed: 6
- Failed: 0
- Evidence: results/step2/pipeline_tests.txt

These tests validate the dataset splitting pipeline.
## 12. Team Roster and Assigned Responsibilities

Team Name: GenOpt
Team Size: 3

| Member | Role | Assigned Responsibilities |
|---|---|---|
| Aman Bhati | Project Lead and Developer | System development, data pipeline, implementation and GitHub integration |
| Aditya Sharma | Data Preparation | Dataset preparation, preprocessing and data review |
| Srishti | Testing and Documentation | Validation, test case review and project documentation |

The project lead has implemented the Step 2 data pipeline.
Individual contributions will be recorded based on completed work.
## 13. GA Scheduling Scenario Preparation

- Total synthetic scenarios: 600
- Random seed: 42
- Scenarios per category: 100

| Scenario Type | Records | Expected Status |
|---|---:|---|
| Normal | 100 | ACCEPT |
| Peak tariff | 100 | ACCEPT |
| Tight window | 100 | ACCEPT |
| High demand | 100 | ACCEPT |
| Impossible schedule | 100 | REJECT |
| Invalid input | 100 | REJECT |

### Reproducibility

Run:
- python src/generate_scenarios.py
- python src/validate_scenarios.py

### Evidence Files

- data/processed/ga_scheduling_scenarios.csv
- results/step2/scenario_generation.txt
- results/step2/scenario_validation.txt
- notebooks/01_data_inspection.ipynb
- results/data_quality_summary.md

### Limitations

The scenarios represent single-appliance scheduling
constraints using synthetic parameters.

Actual multi-appliance GA optimization and performance
evaluation will be implemented in later project steps.