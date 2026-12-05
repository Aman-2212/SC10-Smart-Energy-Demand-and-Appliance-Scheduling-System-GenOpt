
# GenOpt — SC10 Smart Energy Demand and Appliance Scheduling System

## Project Overview

GenOpt is a soft computing project that combines Artificial
Neural Networks (ANN) and Genetic Algorithms (GA) for
electricity demand forecasting and appliance scheduling.

The application predicts hourly electricity demand and
identifies lower-cost appliance operating schedules while
respecting user-defined constraints.

## Team Details

- University: Galgotias University
- Subject: Soft Computing
- Project Code: SC10
- Team Name: GenOpt
- Faculty Guide: Bipul Shahi
- Batch: 2024-2028

| Team Member | Assigned Role |
|---|---|
| Aman Bhati | Project Lead and Development |
| Aditya Sharma | Data Review |
| Srishti | Testing and Documentation |

## Problem Statement

Given hourly load, electricity tariffs and appliance limits,
predict demand and choose a lower-cost operating schedule.

## Project Objectives

- Forecast hourly electricity demand using ANN.
- Optimize appliance operating schedules using GA.
- Compare forecasting performance against a baseline.
- Estimate electricity costs and potential savings.
- Validate inputs and scheduling constraints.
- Provide an interactive application.

## Key Features

- 24-hour electricity demand forecasting.
- Single-appliance GA scheduling.
- Custom electricity tariffs.
- Appliance operating window constraints.
- Baseline and optimized cost comparison.
- Estimated savings calculation.
- Interactive charts.
- CSV result downloads.
- Input validation and error handling.

## Technology Stack

- Python 3.13
- Pandas
- NumPy
- Scikit-learn
- Matplotlib
- Joblib
- Streamlit
- Jupyter Notebook
- Git and GitHub

## Dataset

The project uses a reproducible synthetic dataset containing
10,800 hourly electricity demand records across 450 days.

| Dataset | Records |
|---|---:|
| Training | 7560 |
| Validation | 1620 |
| Testing | 1620 |
| Total | 10800 |

The dataset is simulated and does not represent actual
household electricity meter readings.

See [Dataset Documentation](data/README.md).

## System Workflow

    Data Collection and Simulation
                |
    Data Cleaning and Validation
                |
    ANN Training and Evaluation
                |
    Saved ANN Model
                |
    Streamlit Application
                |
    Demand Forecast and GA Scheduling
                |
    Cost Comparison and CSV Results

## ANN Model Architecture

- Input neurons: 3
- Hidden layers: 32 and 16 neurons
- Output neurons: 1
- Activation function: ReLU
- Optimizer: Adam
- Learning rate: 0.001
- Random seed: 42
- Feature scaling: StandardScaler

## Model Performance

| Dataset | Method | MAE | RMSE | R-squared |
|---|---|---:|---:|---:|
| Validation | Hourly Average | 0.2277 | 0.2781 | 0.8368 |
| Validation | ANN | 0.2002 | 0.2453 | 0.8730 |
| Test | Hourly Average | 0.2101 | 0.2577 | 0.8622 |
| Test | ANN | 0.1919 | 0.2354 | 0.8851 |

The ANN reduced test MAE by approximately 8.67% compared
with the hourly average baseline.

MAE and RMSE are measured in kW.

![Model Comparison](results/step4_baseline_vs_ann.png)

![Actual vs Predicted Demand](results/step3_actual_vs_predicted.png)

## Example Scheduling Result

| Parameter | Result |
|---|---:|
| Baseline cost | INR 40 |
| Optimized cost | INR 24 |
| Estimated savings | INR 16 |
| Savings percentage | 40% |

These savings apply only to the representative simulated
appliance example and are not guaranteed real-world savings.

![Application Result](results/step6/01_normal_input.png)

## Repository Structure

    GenOpt/
    |-- app.py
    |-- data/
    |   |-- raw/
    |   |-- processed/
    |   |-- reports/
    |   |-- README.md
    |-- docs/
    |-- models/
    |-- notebooks/
    |-- src/
    |-- results/
    |-- report/
    |-- presentation/
    |-- test_product_predict.py
    |-- requirements.txt
    |-- requirements-product-v1.txt
    |-- README.md

## Installation

### Requirements

- Python 3.13
- Git
- Internet connection for dependency installation

### Clone the Repository

    git clone https://github.com/Aman-2212/SC10-Smart-Energy-Demand-and-Appliance-Scheduling-System-GenOpt.git

    cd SC10-Smart-Energy-Demand-and-Appliance-Scheduling-System-GenOpt

### Select the Project Branch

    git switch step-7-final-documentation

### Create a Virtual Environment

    py -3.13 -m venv .venv

### Install Dependencies

    .\.venv\Scripts\python.exe -m pip install -r requirements.txt

    .\.venv\Scripts\python.exe -m pip install -r requirements-product-v1.txt

## Run the Application

From the project root directory:

    .\.venv\Scripts\python.exe -m streamlit run app.py

Open the local URL displayed in the terminal.

Default URL: http://localhost:8501

## Reproduce Project Results

### Validate Starter Data

    .\.venv\Scripts\python.exe src/validate_data.py

### Prepare Data

    .\.venv\Scripts\python.exe src/prepare_data.py

    .\.venv\Scripts\python.exe src/generate_dataset.py

    .\.venv\Scripts\python.exe src/split_dataset.py

### Train ANN Model

    .\.venv\Scripts\python.exe src/train_ann.py

### Compare Baseline

    .\.venv\Scripts\python.exe src/compare_baseline.py

The baseline comparison uses the saved Step 3 prediction
files included in the repository.

## Testing

Run automated tests:

    .\.venv\Scripts\python.exe -m unittest test_product_predict -v

Run prediction consistency verification:

    .\.venv\Scripts\python.exe src/check_product_prediction.py

### Recorded Testing Results

- Planned test cases: 10/10 passed.
- Automated unit tests: 8/8 passed.
- Invalid input handling: PASS.
- Missing model handling: PASS.
- Model recovery: PASS.
- Prediction consistency: PASS.

![Testing Evidence](results/step6/09_automated_tests.png)

## Project Milestones

| Step | Description | Status |
|---|---|---|
| 1 | Problem definition and starter data | Complete |
| 2 | Data preparation and validation | Complete |
| 3 | ANN model development | Complete |
| 4 | Baseline comparison | Complete |
| 5 | Working Streamlit application | Complete |
| 6 | Testing and validation | Complete |
| Step 7 – Final Documentation | Technical work completed |
| Step 8 – Final Handover | Final verification in progress |

## Project Documentation

- [Step 1 - Project Setup](docs/STEP-1.md)
- [Step 2 - Data Preparation](docs/STEP-2.md)
- [Step 3 - ANN Model](docs/STEP-3.md)
- [Step 4 - Baseline Comparison](docs/STEP-4.md)
- [Step 5 - Product Development](docs/STEP-5.md)
- [Step 6 - Testing](docs/STEP-6.md)
- [Step 7 - Final Documentation](docs/STEP-7.md)
- [Final Project Report](report/final_report.pdf)
- [Final Report Markdown](report/final_report.md)
- [Testing Evidence](results/step6/)

## Known Limitations

- Synthetic training data.
- Single-appliance scheduling.
- Simplified electricity tariffs.
- No physical appliance control.
- Real-world forecasting and savings are not verified.
- Multi-appliance peak-load optimization is not implemented.

## Future Improvements

- Real smart-meter data integration.
- Multi-appliance optimization.
- Peak-demand constraints.
- Dynamic electricity tariffs.
- Renewable energy integration.
- Cloud deployment.

## Conclusion

GenOpt demonstrates the integration of ANN-based electricity
demand forecasting and GA-based appliance scheduling in an
interactive soft computing application.

Developed by Team GenOpt for the Soft Computing project
at Galgotias University.
