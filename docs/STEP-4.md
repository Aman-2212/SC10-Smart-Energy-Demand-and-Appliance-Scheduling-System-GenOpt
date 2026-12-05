# Step 4 - Fair Baseline Comparison

## Team and Project
- Project: SC10 - Smart Energy Demand and Appliance Scheduling System
- Team: GenOpt
- Members: Aman Bhati, Aditya Sharma, Srishti

## Question
Does the ANN predict hourly energy demand better than a simple hourly average baseline?

## Data and Scenarios
- Training records: 7560
- Validation records: 1620
- Test records: 1620
- Total records: 10800
- Data type: Synthetic energy demand data
- Target: historical_load_kw
- Unit: kW

## Baseline Rule
The baseline calculates the average energy demand for each hour using only the training dataset.

Each validation and test record receives the average demand corresponding to its hour.

## Fair Comparison Checks
- Identical validation and test records used.
- Saved Step 3 ANN predictions reused.
- Date, hour and actual demand alignment verified.
- ANN was not retrained.
- Baseline averages calculated using training data only.
- Both methods evaluated using MAE, RMSE and R2.

## Results

| Dataset | Method | MAE (kW) | RMSE (kW) | R2 |
|---|---|---:|---:|---:|
| Validation | Hourly Average | 0.2277 | 0.2781 | 0.8368 |
| Validation | ANN | 0.2002 | 0.2453 | 0.8730 |
| Test | Hourly Average | 0.2101 | 0.2577 | 0.8622 |
| Test | ANN | 0.1919 | 0.2354 | 0.8851 |

## Interpretation
The ANN achieved lower MAE and RMSE and higher R2 scores on both validation and test datasets.

The test MAE decreased from 0.2101 kW to 0.1919 kW, representing approximately 8.7% lower prediction error.

The test R2 score improved by approximately 0.0229 points.

The ANN demonstrated better predictive performance than the hourly average baseline on the available synthetic dataset.

## Limitations and Responsible Use
- The dataset is synthetic.
- Real-world performance has not been established.
- The baseline does not consider temperature variations.
- ANN predictions depend on input quality.
- This comparison evaluates demand prediction, not appliance scheduling or electricity cost savings.

## Reproducibility
Run the following command from the project root:

    py -3.13 src/compare_baseline.py

Alternatively, execute all cells in:

    notebooks/03_baseline_comparison.ipynb

## Evidence Files
- src/compare_baseline.py
- notebooks/03_baseline_comparison.ipynb
- data/reports/step4_baseline_metrics.csv
- data/reports/step4_comparison.csv
- data/reports/step4_validation_paired_predictions.csv
- data/reports/step4_test_paired_predictions.csv
- results/step4_baseline_vs_ann.png

## Team Contributions
Individual member contributions are pending confirmation.

## Conclusion
The fair baseline comparison demonstrates that the ANN provides improved energy demand prediction on the available synthetic data. The model will be used in the next stage of product development.
