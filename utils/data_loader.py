import pandas as pd

def load_data(path="data/daily_features.csv"):
    df = pd.read_csv(path, parse_dates=["Date"])
    return df

def get_latest_record(df, currency):
    return df[df["Currency"] == currency].sort_values("Date").iloc[-1]
