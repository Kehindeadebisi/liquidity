def explain_prediction(row):
    drivers = {
        "Lag_1_Net_Flow": row["Lag_1_Net_Flow"],
        "Month End Effect": row["Is_Month_End"] * row["Rolling_Mean_30"],
        "Mobile Money Activity": row["Mobile_Ratio"] * row["Txn_Count"],
        "Volatility Impact": row["Rolling_Vol_30"]
    }

    return sorted(drivers.items(), key=lambda x: abs(x[1]), reverse=True)[:5]

def confidence_band(prediction, vol, multiplier=1.5):
    return (
        prediction - multiplier * vol,
        prediction + multiplier * vol
    )