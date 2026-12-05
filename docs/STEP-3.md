# SC10 - Step 3: ANN Model Implementation

## 1. Project Details

- Project: Smart Energy Demand and Appliance Scheduling System
- Team: GenOpt
- Technique: Artificial Neural Network
- Task: Energy Demand Prediction

## 2. Objective

Develop an ANN regression model to predict hourly
electricity demand using prepared energy data.

## 3. Dataset

- Dataset type: Synthetic
- Total records: 10800
- Training records: 7560
- Validation records: 1620
- Testing records: 1620

## 4. Input Features and Target

Input features:
- Hour
- Temperature (Celsius)
- Electricity tariff (INR/kWh)

Target:
- Energy demand (kW)

## 5. ANN Architecture

- Input neurons: 3
- Hidden layer 1: 32 neurons
- Hidden layer 2: 16 neurons
- Output neurons: 1
- Activation function: ReLU
- Optimizer: Adam
- Learning rate: 0.001
- Maximum iterations: 500
- Random seed: 42
- Feature scaling: StandardScaler

## 6. Implementation

The ANN was implemented using scikit-learn
MLPRegressor. Feature scaling and model training
were combined using a Pipeline.

Only training data was used to fit the model.

## 7. Performance Results

| Metric | Validation | Test |
|---|---:|---:|
| MAE (kW) | 0.2002 | 0.1919 |
| RMSE (kW) | 0.2453 | 0.2354 |
| R2 Score | 0.8730 | 0.8851 |

## 8. Generated Artifacts

- notebooks/02_ann_model.ipynb
- src/train_ann.py
- models/ann_energy_model.joblib
- models/ann_energy_model_script.joblib
- models/ann_metadata.json
- data/reports/step3_ann_metrics.csv
- results/step3_ann_loss_curve.png
- results/step3_actual_vs_predicted.png

## 9. Model Verification

The trained model was saved and reloaded successfully.
Predictions before and after model loading were
verified to be consistent.

## 10. Execution Instructions

Run the ANN training notebook or execute:

    py -3.13 src/train_ann.py

## 11. Limitations

- Training data is synthetic.
- Real-world performance is not yet established.
- Future temperature estimates are required.
- Baseline comparison is pending.
- GA scheduling integration is pending.

## 12. Conclusion

The ANN energy demand prediction model was
successfully trained, evaluated and saved.

The model achieved a test R2 score of 0.8851
with an MAE of 0.1919 kW on synthetic test data.