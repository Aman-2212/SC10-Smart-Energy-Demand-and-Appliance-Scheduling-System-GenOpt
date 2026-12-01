# Data README — GenOpt SC10

## Scope
Step 1 uses a small starter fixture. The final 10,000+ load records/scheduling scenarios are planned for Step 2.

## Files
- `hourly_load.csv`: 24 one-hour records for a starter day.
- `appliances.csv`: appliance power, duration, allowed start window, and scheduling rule.
- `test_cases.csv`: the five mandatory Step 1 cases.
- `invalid_case.csv`: deliberately invalid/impossible example kept separate from valid data.

## Field meanings and units

| Field | Meaning | Unit/type | Starter rule |
|---|---|---|---|
| hour | Hour of load record | 0–23 | Exactly 24 rows |
| historical_load_kw | Earlier electricity demand | kW | 0 or more |
| temperature_c | Weather input | °C | Simulated Step 1 value |
| tariff_per_kwh | Electricity price | currency/kWh | 0 or more |
| appliance_id | Appliance name/code | text | APP-01, APP-02, ... |
| power_kw | Appliance power | kW | Positive |
| duration_slots | Hours required | whole number | 1–24 |
| earliest_start | Earliest allowed start | hour | 0–23 |
| latest_finish | Latest allowed finish | hour | 0–23; start before finish |
| interruptible | Whether load can be shifted | yes/no | yes/no |
| priority | Scheduling priority | category | low/medium/high |

## Missing values
For Step 1, required fields should not be missing. Invalid/missing values should be rejected by validation rather than silently filled.

## Assumptions
- Step 1 values are a small simulated fixture, not claimed as real-world measurements.
- Appliance ratings and scheduling windows are project assumptions for the starter fixture.
- Final source URLs, licences, and documented assumptions must be added before the later data pipeline.

## Mandatory test cases
1. Flat tariff and normal appliances — baseline schedule should calculate.
2. High tariff from 18:00 to 22:00 — flexible load should move later/earlier.
3. Appliance allowed only 10:00 to 12:00 — window must be respected.
4. Two high-power appliances at same time — peak warning expected.
5. Duration longer than allowed window — impossible schedule must be reported.


    ## Step 2 — Data Source and Preparation Plan

### Dataset source
The current dataset is a simulated starter dataset created for the GenOpt SC10 project.

- Source: Team-generated simulated data
- Source URL: Not applicable for simulated data
- Licence: Team-created project data
- Original records: 24 hourly load records and 5 appliance records
- Target: Electricity demand forecasting and appliance scheduling

### Step 2 preparation plan
1. Preserve the original input data in data/raw/.
2. Inspect data types, missing values, duplicates, and invalid values.
3. Clean and validate the dataset.
4. Prepare reproducible training, validation, and testing datasets where applicable.
5. Save processed data in data/processed/.
6. Document validation results, assumptions, and limitations.

### Data limitations
The starter data is simulated and does not represent real electricity measurements. Any additional generated scenarios will be labelled as synthetic data.
## Step 2 - Simulation Assumptions and References

### Data Generation Method

The dataset is generated from the team's original
24-hour synthetic electricity demand profile.

- Random seed: 42
- Simulation period: 450 days
- Total hourly records: 10800
- Daily demand variation: 85% to 115% of base demand
- Seasonal temperature variation: +/- 5 degrees Celsius
- Random temperature variation: +/- 2 degrees Celsius
- Random demand variation: +/- 0.15 kW
- Demand values are restricted to non-negative values.

### Simulated Electricity Tariffs

| Time Period | Hours | Tariff (INR/kWh) |
|---|---|---:|
| Off-peak | 00:00-06:00 | 4 |
| Normal | 06:00-18:00 | 6 |
| Peak | 18:00-22:00 | 10 |
| Normal | 22:00-24:00 | 6 |

These tariffs are experimental assumptions inspired
by time-of-day electricity pricing. They are not
official electricity billing rates.

### Appliance Power Assumptions

| Appliance | Power (kW) | Duration (hours) |
|---|---:|---:|
| Washing Machine | 1.2 | 2 |
| Water Heater | 2.0 | 2 |
| Refrigerator | 0.4 | 24 |
| Dishwasher | 1.0 | 1 |
| Air Conditioner | 1.8 | 3 |

The power ratings and operating durations are
simplified simulation assumptions. Actual ratings
depend on the appliance model and operating conditions.

### References

1. Ministry of Power, Government of India.
   Implementation of Time of Day Electricity
   Tariff System, 2 August 2023.
   https://www.pib.gov.in/PressReleasePage.aspx?PRID=1945236

2. U.S. Department of Energy.
   Microhydropower Handbook, Volume 1,
   Table 3-1: Typical Household Appliance Loads.
   https://www1.eere.energy.gov/water/pdfs/doewater-10107-vol.1-pt1.pdf

### Source Limitations

The references provide background information
about appliance electricity consumption and
time-dependent pricing.

They are not the direct source of the generated
dataset or its exact numerical values.

Temperature variation, demand variation and
appliance operating schedules are team-defined
simulation parameters.

The dataset is intended for academic experimentation
and requires real-world validation before deployment.
