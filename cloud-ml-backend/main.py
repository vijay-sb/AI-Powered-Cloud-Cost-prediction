from fastapi import FastAPI
from database import get_connection
from predictor import predict_cpu
import pandas as pd
from fastapi.middleware.cors import CORSMiddleware
app = FastAPI()
origins = [
    "http://localhost:3000",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)




@app.post("/predict")
def predict(data: dict):

    time_index = data["time_index"]

    prediction = predict_cpu(time_index)

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO predictions(timestamp, predicted_cpu)
        VALUES(GETDATE(), ?)
    """, prediction)

    conn.commit()

    return {"predicted_cpu": prediction}

@app.get("/usage")
def get_usage():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT TOP 50 timestamp, cpu_usage, memory_usage
        FROM usage_logs
        ORDER BY timestamp DESC
    """)

    rows = cursor.fetchall()

    data = []

    for row in rows:
        data.append({
            "timestamp": str(row.timestamp),
            "cpu_usage": row.cpu_usage,
            "memory_usage": row.memory_usage
        })

    return data