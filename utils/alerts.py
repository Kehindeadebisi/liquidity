def check_alerts(prediction, lower, upper, threshold=-1_000_000_000):
    alerts = []

    if prediction < threshold:
        alerts.append("⚠️ High liquidity risk detected")

    if abs(upper - lower) > abs(prediction):
        alerts.append("⚠️ Low model confidence")

    return alerts
