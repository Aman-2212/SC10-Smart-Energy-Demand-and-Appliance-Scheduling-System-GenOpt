# Step 5 - Product V1

## 1. Project Details
- Project: SC10 - Smart Energy Demand and Appliance Scheduling System
- Team: GenOpt
- Members: Aman Bhati, Aditya Sharma, Srishti

## 2. Product Objective
Develop a working web application that forecasts hourly energy demand and recommends a lower-cost appliance operating schedule.

## 3. Technology Stack
- Python 3.13
- Streamlit 1.68.0
- Scikit-learn
- Pandas
- NumPy
- Joblib

## 4. Core Techniques

### Artificial Neural Network
The saved Step 3 ANN model predicts hourly energy demand using hour, temperature and electricity tariff. No model retraining is required during application execution.

### Genetic Algorithm
The GA minimizes appliance electricity cost within the specified operating window.

- Population size: 50
- Generations: 100
- Mutation rate: 20%
- Random seed: 42
- Selection: Tournament selection
- Crossover: Parent averaging
- Baseline: Earliest feasible start

## 5. Application Features
- Interactive user input form
- Input validation
- 24-hour demand forecasting
- Appliance schedule optimization
- Electricity cost comparison
- Estimated savings calculation
- Operating constraint verification
- Interactive graphs
- CSV result downloads

## 6. Actual Product Results

| Parameter | Result |
|---|---|
| Predicted peak demand | 3.73 kW |
| Estimated daily energy | 59.90 kWh |
| Baseline appliance cost | INR 40 |
| Optimized appliance cost | INR 24 |
| Estimated savings | INR 16 |
| Cost reduction | 40% |
| Optimized start hour | 22 |
| Optimized finish hour | 24 |

These results represent a simulated single-appliance test.

## 7. Testing Results

| Test | Expected Result | Actual Result | Status |
|---|---|---|---|
| Normal input | Valid prediction and schedule | INR 16 savings | PASS |
| Boundary input | Valid 24-hour schedule | INR 296 cost, zero savings | PASS |
| Impossible schedule | Reject invalid schedule | Error displayed | PASS |
| Missing temperature | Required field error | Error displayed | PASS |
| Automated tests | All tests successful | 8 out of 8 passed | PASS |
| CSV download | Export result files | Both files downloaded | PASS |
| Prediction consistency | Interface and algorithm results match | Consistency check passed | PASS |

## 8. Run Instructions

Install dependencies:

    py -3.13 -m pip install -r requirements-product-v1.txt

Launch application:

    py -3.13 -m streamlit run app.py

Open:

    http://localhost:8501

Run automated tests:

    py -3.13 -m unittest test_product_predict -v

Run consistency check:

    py -3.13 src/check_product_prediction.py

## 9. Implementation Files
- app.py
- src/product_predict.py
- src/ga_scheduler.py
- src/check_product_prediction.py
- test_product_predict.py
- requirements-product-v1.txt

## 10. Evidence
- results/step5/automated_tests.txt
- results/step5/consistency_check.txt
- results/step5/genopt_forecast.csv
- results/step5/genopt_schedule.csv
- Application screenshots

## 11. Limitations
- ANN training data is synthetic.
- Real-world prediction accuracy is not established.
- GA currently supports single-appliance scheduling.
- ANN forecasting and tariff-based GA scheduling operate independently.
- Multiple-appliance and peak-demand optimization remain future improvements.
- Estimated savings are not guaranteed real-world savings.

## 12. Team Contributions
Individual contributions are pending confirmation.

## 13. Conclusion
GenOpt Product V1 successfully integrates saved ANN inference and GA-based appliance scheduling into a working Streamlit interface. Basic input validation, automated testing, CSV export and prediction consistency checks have been completed.
