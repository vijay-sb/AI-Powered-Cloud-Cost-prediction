import joblib
import pandas as pd

model = joblib.load("cpu_model.pkl")

def predict_cpu(time_index: int):
    df = pd.DataFrame([[time_index]], columns=["time_index"])
    prediction = model.predict(df)
    return float(prediction[0])