
# SC10 - Smart Energy Demand and Appliance Scheduling System

## Final Project Report

**Team:** GenOpt  
**University:** Galgotias University  
**Subject:** Soft Computing  
**Faculty Guide:** Bipul Shahi  
**Academic Batch:** 2024-2028  

### Team Members

- Aman Bhati - Project Lead and Development
- Aditya Sharma - Data Review
- Srishti - Testing and Documentation

Individual roles are listed above. Completed contributions
are subject to final team confirmation.

## 1. Abstract

GenOpt is a smart energy management prototype that combines
Artificial Neural Networks (ANN) and Genetic Algorithms (GA)
to forecast hourly electricity demand and optimize appliance
operating schedules.

The system provides an interactive Streamlit interface through
which users can enter environmental conditions, electricity
tariffs and appliance constraints.

The objective is to support lower-cost appliance scheduling
while satisfying the specified operating constraints.

## 2. Problem Statement

Electricity prices and energy demand vary throughout the day.
Operating appliances during expensive tariff periods can
increase electricity costs.

The proposed system predicts hourly energy demand and
identifies a lower-cost appliance operating schedule within
the user's available time window.

## 3. Project Objectives

- Predict hourly electricity demand using ANN.
- Optimize appliance scheduling using GA.
- Compare ANN performance with a simple baseline.
- Estimate electricity costs and potential savings.
- Validate user inputs and scheduling constraints.
- Provide an interactive application with CSV downloads.

## 4. Intended Users

The prototype is intended for household users and students
interested in understanding electricity consumption and
time-dependent appliance scheduling.

It is an educational decision-support system, not a
commercial energy management or billing platform.

## 5. Technologies Used

| Technology | Purpose |
|---|---|
| Python 3.13 | Application development |
| Pandas | Data preparation |
| NumPy | Numerical operations |
| Scikit-learn | ANN model development |
| Matplotlib | Data visualization |
| Joblib | Model persistence |
| Streamlit | User interface |
| Git and GitHub | Version control |
| Jupyter Notebook | Experimentation |

## 6. Dataset and Preparation

The project uses a synthetic electricity demand dataset
generated for educational experimentation.

The dataset contains 10,800 hourly observations covering
450 simulated days.

The generated records are not actual household electricity
meter readings.

No external dataset was imported. Dataset generation
assumptions are documented in data/README.md.

### Dataset Features

| Feature | Description | Unit |
|---|---|---|
| Date | Observation date | Date |
| Hour | Hour of the day | 0-23 |
| Historical load | Electricity demand | kW |
| Temperature | Simulated temperature | Celsius |
| Tariff | Electricity price | INR/kWh |

### Data Preparation

- Preserve original input files.
- Check missing and duplicate records.
- Validate numeric values and time ranges.
- Generate reproducible synthetic observations.
- Split records chronologically.
- Fit the feature scaler using training data only.

### Dataset Distribution

| Dataset | Records | Percentage |
|---|---:|---:|
| Training | 7560 | 70% |
| Validation | 1620 | 15% |
| Testing | 1620 | 15% |
| Total | 10800 | 100% |

## 7. System Architecture

The system follows this workflow:

    Raw Data
        |
    Data Preparation and Validation
        |
    ANN Training and Evaluation
        |
    Saved ANN Model
        |
    Streamlit User Inputs
        |
    ANN Demand Forecast
        |
    GA Appliance Scheduling
        |
    Cost Comparison and CSV Downloads

The forecasting and scheduling components provide separate
outputs within the same application.

## 8. Artificial Neural Network

The ANN is implemented using MLPRegressor from Scikit-learn.

The model predicts continuous hourly electricity demand.

### ANN Configuration

| Parameter | Configuration |
|---|---|
| Input features | Hour, temperature, tariff |
| Input neurons | 3 |
| First hidden layer | 32 neurons |
| Second hidden layer | 16 neurons |
| Output neurons | 1 |
| Activation | ReLU |
| Optimizer | Adam |
| Learning rate | 0.001 |
| Maximum iterations | 500 |
| Random seed | 42 |
| Feature scaling | StandardScaler |

The trained model and scaler are saved together as a pipeline.

Saved model: models/ann_energy_model.joblib

The application loads the saved model instead of retraining
it whenever a user requests a prediction.

## 9. Genetic Algorithm Scheduling

The scheduling component searches for a lower-cost operating
time for a selected appliance.

### Scheduling Inputs

- Appliance power in kW
- Operating duration in hours
- Earliest permitted start hour
- Latest permitted finish hour
- Hourly electricity tariffs

### Objective Function

Minimize the total electricity cost:

    Cost = Sum of appliance power x hourly tariff x time

### Scheduling Constraints

- Appliance power must be positive.
- Operating duration must be valid.
- The start time must respect the earliest allowed hour.
- The finish time must respect the latest allowed hour.
- The complete operating duration must fit inside the window.

The current implementation supports single-appliance
scheduling. It does not optimize multiple appliances jointly
under a shared peak-demand constraint.

Implementation: src/ga_scheduler.py

## 10. Baseline Method

The forecasting baseline predicts electricity demand using
the average training-set demand for each hour of the day.

Both ANN and baseline predictions are evaluated using the
same validation and test records.

This ensures that the comparison uses identical evaluation
cases without using test targets to train the baseline.

## 11. Model Evaluation Results

| Dataset | Method | MAE (kW) | RMSE (kW) | R-squared |
|---|---|---:|---:|---:|
| Validation | Hourly Average | 0.2277 | 0.2781 | 0.8368 |
| Validation | ANN | 0.2002 | 0.2453 | 0.8730 |
| Test | Hourly Average | 0.2101 | 0.2577 | 0.8622 |
| Test | ANN | 0.1919 | 0.2354 | 0.8851 |

### Interpretation

The ANN achieved lower MAE and RMSE than the hourly
average baseline on both evaluation splits.

The test MAE decreased by approximately 8.67%.

The ANN achieved a test R-squared value of 0.8851.
R-squared is a regression metric, not classification accuracy.

These results demonstrate improvement on the synthetic
evaluation dataset. They do not establish real-world
forecasting reliability.

### Comparison Graph

![Baseline and ANN comparison](../results/step4_baseline_vs_ann.png)

### Actual and Predicted Demand

![Actual versus predicted demand](../results/step3_actual_vs_predicted.png)

## 12. Application Demonstration

The Streamlit application accepts user inputs and displays
a 24-hour demand forecast, estimated peak demand, appliance
schedule, electricity cost comparison and CSV downloads.

### Representative Input

| Parameter | Value |
|---|---|
| Temperature | 30 Celsius |
| Appliance | Washing Machine |
| Appliance power | 2 kW |
| Operating duration | 2 hours |
| Earliest start | 18 |
| Latest finish | 24 |
| Off-peak tariff | INR 4/kWh |
| Normal tariff | INR 6/kWh |
| Peak tariff | INR 10/kWh |

### Observed Output

| Parameter | Result |
|---|---:|
| Predicted peak demand | 3.73 kW |
| Estimated daily energy | 59.90 kWh |
| Baseline appliance cost | INR 40 |
| Optimized appliance cost | INR 24 |
| Estimated savings | INR 16 |
| Savings percentage | 40% |
| Optimized schedule | 22:00-24:00 |

The 40% saving applies to this specific appliance example
under the selected simulated tariffs. It is not a guaranteed
reduction in household electricity bills.

### Application Evidence

![Normal input result](../results/step6/01_normal_input.png)

## 13. Testing and Validation

Ten planned test cases were executed during Step 6.

| Test Case | Recorded Status |
|---|---|
| Normal input | PASS |
| Lower boundary | PASS |
| Upper boundary | PASS |
| Invalid electricity tariff | PASS |
| Missing input | PASS |
| Impossible schedule | PASS |
| Missing model file | PASS |
| Model recovery | PASS |
| Automated unit tests | PASS |
| Prediction consistency | PASS |

All eight automated unit tests passed.

The recorded automated test execution time was 1.032 seconds.

The original ANN model was restored after the missing-model
test.

### Invalid Input Evidence

![Invalid input validation](../results/step6/04_invalid_input.png)

### Automated Testing Evidence

![Automated testing](../results/step6/09_automated_tests.png)

Detailed report: docs/STEP-6.md

Evidence directory: results/step6/

## 14. Installation and Execution

Install Python 3.13 and open the project root directory.

Install the recorded dependencies:

    py -3.13 -m pip install -r requirements.txt

    py -3.13 -m pip install -r requirements-product-v1.txt

Launch the application:

    py -3.13 -m streamlit run app.py

Run automated tests:

    py -3.13 -m unittest test_product_predict -v

Run the consistency check:

    py -3.13 src/check_product_prediction.py

Fresh-environment reproducibility is to be recorded in
docs/STEP-7.md after the corresponding check.

## 15. Team Contributions

| Member | Recorded Role | Contribution Status |
|---|---|---|
| Aman Bhati | Project Lead and Development | Project implementation and integration |
| Aditya Sharma | Data Review | Individual completed work to be confirmed |
| Srishti | Testing and Documentation | Individual completed work to be confirmed |

Final individual contributions, supporting files and
demonstration responsibilities must be confirmed before
the final handover.

## 16. Known Limitations

- Training data is synthetic.
- Real-world electricity demand has not been evaluated.
- Scheduling is limited to one appliance at a time.
- Electricity tariffs are simplified.
- The application does not control physical appliances.
- Estimated savings depend on the selected inputs.
- Passing the selected tests does not guarantee the
  absence of all possible defects.

## 17. Future Scope

- Integration with real smart-meter datasets.
- Multi-appliance scheduling.
- Shared peak-demand constraints.
- Dynamic electricity tariff integration.
- Renewable energy and battery scheduling.
- Cloud deployment and wider user testing.

## 18. Conclusion

GenOpt demonstrates the application of soft computing
techniques to electricity demand forecasting and appliance
scheduling.

The ANN improved forecasting performance compared with the
hourly average baseline on the synthetic test dataset.

The scheduling component produced a lower-cost feasible
schedule in the representative appliance example.

The Streamlit interface integrates forecasting, scheduling,
cost comparison, validation and downloadable results.

Further evaluation using real electricity consumption data
is necessary before practical deployment.

## 19. References

1. Scikit-learn Documentation
   https://scikit-learn.org/stable/

2. Streamlit Documentation
   https://docs.streamlit.io/

3. Python Documentation
   https://docs.python.org/3/

4. Project data sources and simulation assumptions:
   data/README.md

5. ANN model evaluation:
   docs/STEP-3.md

6. Baseline comparison:
   docs/STEP-4.md

7. Product implementation:
   docs/STEP-5.md

8. Testing and validation:
   docs/STEP-6.md

9. Project Repository:
   https://github.com/Aman-2212/SC10-Smart-Energy-Demand-and-Appliance-Scheduling-System-GenOpt

## Step 8 - Final Demonstration and Handover

The final Streamlit application was tested for electricity
demand forecasting and appliance schedule optimization.

### Final Verification

- Application interface verified.
- ANN demand forecasting tested.
- GA scheduling tested.
- Automated unit testing performed.
- Prediction consistency checked.
- Final demonstration screenshots captured.

### Demonstration Evidence

All final demonstration screenshots and testing logs
are stored in the results/step8 directory.

### Final Conclusion

The GenOpt system demonstrates the application of
Artificial Neural Networks and Genetic Algorithms
for smart energy management and cost optimization.

The system is an educational prototype based on
synthetic data and single-appliance scheduling.

### Handover Status

Technical implementation is completed.
Individual team contributions and final submission
verification remain pending.
