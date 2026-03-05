import numpy as np
from database import get_connection

def detect_anomaly():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT TOP 20 cpu_usage FROM usage_logs ORDER BY id DESC")
    rows = cursor.fetchall()

    values = [r[0] for r in rows]

    if len(values) < 5:
        return False

    mean = np.mean(values)
    std = np.std(values)

    last = values[0]

    z = (last - mean) / std if std != 0 else 0

    return abs(z) > 2