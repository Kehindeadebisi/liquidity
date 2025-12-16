import joblib
import numpy as np
import joblib
from utils.explainability import confidence_band


model = joblib.load("models/xgb_liquidity_KES.joblib")
print(model.get_booster().feature_names)

def get_model_features(model):
    return model.get_booster().feature_names


def load_model(currency):
    return joblib.load(f"models/xgb_liquidity_{currency}.joblib")




def predict_next_day(model, row):
    features = get_model_features(model)
    X = row[features].values.reshape(1, -1)
    return model.predict(X)[0]
