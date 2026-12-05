import streamlit as st
import pandas as pd

from src.product_predict import predict_demand
from src.ga_scheduler import optimize_schedule

st.set_page_config(
    page_title="GenOpt | Smart Energy",
    page_icon="⚡",
    layout="wide"
)

st.title("⚡ GenOpt - Smart Energy Management")
st.caption("SC10 | Smart Energy Demand and Appliance Scheduling System")

st.warning(
    "Educational prototype using synthetic training data. "
    "Actual electricity savings may vary."
)

st.sidebar.header("GenOpt")
st.sidebar.write("ANN Demand Forecasting")
st.sidebar.write("Genetic Algorithm Scheduling")
st.sidebar.write("Product V1")

st.header("1. Energy and Appliance Inputs")

with st.form("energy_form"):

    col1, col2 = st.columns(2)

    with col1:
        temperature = st.text_input(
            "Temperature (°C)", "30"
        )

        appliance = st.selectbox(
            "Appliance",
            [
                "Washing Machine",
                "Water Heater",
                "Dishwasher",
                "Air Conditioner",
                "Custom Appliance"
            ]
        )

        power = st.text_input(
            "Appliance Power (kW)", "2.0"
        )

        duration = st.text_input(
            "Operating Duration (hours)", "2"
        )

    with col2:
        earliest = st.text_input(
            "Earliest Start Hour (0-23)", "18"
        )

        latest = st.text_input(
            "Latest Finish Hour (1-24)", "24"
        )

        off_peak = st.text_input(
            "Off-Peak Tariff (₹/kWh)", "4"
        )

        normal = st.text_input(
            "Normal Tariff (₹/kWh)", "6"
        )

        peak = st.text_input(
            "Peak Tariff (₹/kWh)", "10"
        )

    submitted = st.form_submit_button(
        "Predict Demand and Optimize Schedule",
        type="primary"
    )

if submitted:

    try:
        tariffs = [
            float(off_peak) if h < 6 else
            float(peak) if 18 <= h < 22 else
            float(normal)
            for h in range(24)
        ]

        result = optimize_schedule(
            power=float(power),
            duration=int(duration),
            earliest=int(earliest),
            latest=int(latest),
            tariffs=tariffs
        )

        predictions = [
            predict_demand(h, temperature, tariffs[h])
            for h in range(24)
        ]

        st.success("Prediction and scheduling completed.")

        st.header("2. ANN Energy Demand Forecast")

        forecast = pd.DataFrame({
            "Hour": range(24),
            "Predicted Demand (kW)": predictions,
            "Tariff (INR/kWh)": tariffs
        })

        c1, c2 = st.columns(2)

        c1.metric(
            "Predicted Peak Demand",
            f"{max(predictions):.2f} kW"
        )

        c2.metric(
            "Estimated Daily Energy",
            f"{sum(predictions):.2f} kWh"
        )

        st.line_chart(
            forecast.set_index("Hour")[
                "Predicted Demand (kW)"
            ]
        )

        st.header("3. GA Optimized Appliance Schedule")

        a, b, c, d = st.columns(4)

        a.metric(
            "Baseline Cost",
            f"₹{result['baseline_cost']:.2f}"
        )

        b.metric(
            "Optimized Cost",
            f"₹{result['optimized_cost']:.2f}"
        )

        c.metric(
            "Estimated Savings",
            f"₹{result['savings']:.2f}"
        )

        d.metric(
            "Savings Percentage",
            f"{result['savings_percent']:.2f}%"
        )

        schedule = pd.DataFrame([{
            "Appliance": appliance,
            "Start Hour": result["start_hour"],
            "Finish Hour": result["end_hour"],
            "Energy (kWh)": result["energy_kwh"],
            "Baseline Cost (INR)": result["baseline_cost"],
            "Optimized Cost (INR)": result["optimized_cost"],
            "Savings (INR)": result["savings"],
            "Constraints Satisfied":
                result["constraints_satisfied"]
        }])

        st.dataframe(schedule, hide_index=True)

        st.bar_chart(
            pd.DataFrame({
                "Cost (INR)": [
                    result["baseline_cost"],
                    result["optimized_cost"]
                ]
            }, index=["Baseline", "GA Optimized"])
        )

        st.success("Appliance operating constraints satisfied.")

        st.header("4. Download Results")

        st.download_button(
            "Download Appliance Schedule",
            schedule.to_csv(index=False),
            "genopt_schedule.csv",
            "text/csv"
        )

        st.download_button(
            "Download Demand Forecast",
            forecast.to_csv(index=False),
            "genopt_forecast.csv",
            "text/csv"
        )

    except (ValueError, TypeError, OverflowError) as error:
        st.error(f"Invalid input: {error}")

    except FileNotFoundError as error:
        st.error(f"Required file missing: {error}")

    except Exception as error:
        st.error(f"Application error: {error}")

st.divider()

st.caption(
    "GenOpt | SC10 | Product V1 | "
    "ANN forecasting and single-appliance GA scheduling"
)
