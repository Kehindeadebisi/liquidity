def apply_scenario(row, scenario):
    modified = row.copy()

    if scenario == "Large Payout Shock":
        modified["Lag_1_Net_Flow"] -= 500_000_000

    elif scenario == "FX Volatility Spike":
        modified["Rolling_Vol_30"] *= 1.5

    elif scenario == "Month-End Stress":
        modified["Is_Month_End"] = 1
        modified["Txn_Count"] *= 1.3

    return modified
