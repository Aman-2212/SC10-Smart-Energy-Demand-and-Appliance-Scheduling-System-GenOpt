
# Step 6 - Testing and Validation

## 1. Project Details

- Project ID: SC10
- Project: Smart Energy Demand and Appliance Scheduling System
- Team: GenOpt
- Branch: step-6-testing

## 2. Testing Objective

The objective is to verify the reliability of ANN-based energy
demand forecasting, GA-based appliance scheduling, input
validation, error handling and model recovery.

## 3. Testing Environment

- Operating System: Windows
- Python: 3.13
- Interface: Streamlit
- IDE: Visual Studio Code
- Testing Method: Manual and automated testing

## 4. Test Results

| ID | Test Case | Expected Result | Actual Result | Status |
|---|---|---|---|---|
| T01 | Normal input | Valid prediction and schedule | INR 16 savings (40%) | PASS |
| T02 | Lower boundary | Accept minimum duration | INR 8 savings (40%) | PASS |
| T03 | Upper boundary | Accept 24-hour duration | INR 296 cost, zero savings | PASS |
| T04 | Invalid tariff | Reject negative tariff | Invalid electricity tariff error | PASS |
| T05 | Missing input | Reject empty temperature | Required temperature error | PASS |
| T06 | Impossible schedule | Reject infeasible duration | Impossible schedule error | PASS |
| T07 | Missing model | Handle missing model file | Missing model error displayed | PASS |
| T08 | Model recovery | Restore normal functionality | Prediction and INR 16 savings restored | PASS |
| T09 | Automated tests | All unit tests pass | 8 out of 8 tests passed | PASS |
| T10 | Prediction consistency | Consistent prediction results | Consistency check passed | PASS |

## 5. Testing Summary

- Total test cases: 10
- Passed: 10
- Failed: 0
- Test case pass rate: 100%
- Automated unit tests: 8/8 passed
- Automated test execution time: 1.032 seconds

## 6. Bugs and Fixes

No functional failures were reported during the executed tests.

Invalid tariffs, missing inputs and impossible schedules
were rejected through input validation.

The ANN model file was temporarily renamed to simulate
a missing model condition. The original model file was
restored, and application functionality was recovered.

No source code modifications were required during these tests.

## 7. Testing Evidence

All testing evidence is stored in results/step6/.

- 01_normal_input.png
- 02_lower_boundary.png
- 03_upper_boundary.png
- 04_invalid_input.png
- 05_missing_input.png
- 06_impossible_schedule.png
- 07_missing_model.png
- 08_model_recovery.png
- 09_automated_tests.png
- 10_consistency_check.png
- automated_tests.txt
- consistency_check.txt

## 8. Reproduction Instructions

Launch the application:

    py -3.13 -m streamlit run app.py

Run automated tests:

    py -3.13 -m unittest test_product_predict -v

Run prediction consistency check:

    py -3.13 src/check_product_prediction.py

## 9. Known Limitations

- The ANN model uses synthetic training data.
- Scheduling is limited to a single appliance.
- Real-world energy savings have not been verified.
- Passing the selected tests does not guarantee that
  the application is free from all possible defects.

## 10. Final Conclusion

The GenOpt application successfully passed all ten
planned test cases, including normal input, boundary
conditions, invalid inputs, missing model handling,
model recovery and automated testing.

The application is ready to proceed to Step 7
for final documentation and demonstration preparation.
