# import matplotlib.pyplot as plt
# import streamlit as st

# def plot_history_with_forecast(history_df, today, prediction, lower, upper):
#     fig, ax = plt.subplots(figsize=(10, 4))

#     ax.plot(history_df["date"], history_df["net_flow"], label="Actual", linewidth=2)
#     ax.axvline(today, linestyle="--", color="gray", label="Forecast Day")

#     ax.scatter(today, prediction, color="white", s=60, label="Prediction")
#     ax.fill_between(
#         [today, today],
#         lower,
#         upper,
#         alpha=0.3,
#         label="Confidence Range"
#     )

#     ax.set_title("Net Liquidity Flow – Historical & Forecast")
#     ax.legend()
#     st.pyplot(fig)


# def plot_driver_contributions(driver_df):
#     st.subheader("Driver Contributions")
#     st.bar_chart(driver_df.set_index("feature")["impact"])
