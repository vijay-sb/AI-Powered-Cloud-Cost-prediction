import joblib
import numpy as np
import pandas as pd
from database import get_connection

model = joblib.load("cpu_model.pkl")


def predict_cpu(time_index: int):
    df = pd.DataFrame([[time_index]], columns=["time_index"])
    prediction = model.predict(df)
    return float(prediction[0])


def predict_next_cpu():
    """Dynamically compute the next time index from the DB and predict."""
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(*) FROM usage_logs")
    count = cursor.fetchone()[0]

    next_index = count + 1

    prediction = model.predict([[next_index]])

    conn.close()
    return float(prediction[0])


def detect_anomaly():
    """Detect CPU anomaly using z-score method on the last 50 readings."""
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT TOP 50 cpu_usage
        FROM usage_logs
        ORDER BY timestamp DESC
    """)

    rows = cursor.fetchall()
    conn.close()

    if len(rows) < 2:
        return False, "Not enough data"

    values = [row.cpu_usage for row in rows]

    mean = np.mean(values)
    std = np.std(values)

    if std == 0:
        return False, "CPU usage is constant"

    last = values[0]  # most recent value (DESC order)
    z = (last - mean) / std

    if abs(z) > 2:
        return True, f"CPU spike detected (z-score: {z:.2f})"
    else:
        return False, f"CPU usage is normal (z-score: {z:.2f})"