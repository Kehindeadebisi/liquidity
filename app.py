import streamlit as st
from utils.data_loader import load_data, get_latest_record
from utils.predictor import load_model, predict_next_day
from utils.scenarios import apply_scenario
from utils.explainability import explain_prediction
from utils.alerts import check_alerts
from utils.predictor import confidence_band
from components.scenarios import scenario_selector, compute_confidence_bounds

st.set_page_config(page_title="Liquidity Decision Support", layout="wide")

st.title("Daily Liquidity Forecasting – Decision Support")

# Sidebar
currency = st.sidebar.selectbox("Currency", ["KES", "USD"])
scenario = st.sidebar.selectbox(
    "Scenario",
    ["Baseline", "Large Payout Shock", "FX Volatility Spike", "Month-End Stress"]
)

# Load
df = load_data()
row = get_latest_record(df, currency)
model = load_model(currency)

# Scenario
if scenario != "Baseline":
    row = apply_scenario(row, scenario)

# Predict
prediction = predict_next_day(model, row)
lower, upper = confidence_band(prediction, row["Rolling_Vol_30"])

# Display Snapshot
st.metric(
    label=f"{currency} – Next Day Net Flow",
    value=f"{prediction:,.0f}",
    delta=f"Range: {lower:,.0f} → {upper:,.0f}"
)

# Explainability
st.subheader("Top Drivers")
for k, v in explain_prediction(row):
    st.write(f"• **{k}**: {v:,.0f}")

# Alerts
alerts = check_alerts(prediction, lower, upper)
if alerts:
    st.subheader("⚠️ Alerts")
    for a in alerts:
        st.error(a)
else:
    st.success("No critical risks detected")

# from components.charts import (
#     plot_history_with_forecast,
#     plot_driver_contributions
# )

rolling_vol = row["Rolling_Vol_30"]

lower_bound, upper_bound = compute_confidence_bounds(
    prediction=prediction,
    rolling_vol=rolling_vol,
    z=1.65  # 90% confidence
)

scenario_selector(
    prediction=prediction,
    lower=lower_bound,
    upper=upper_bound
)
