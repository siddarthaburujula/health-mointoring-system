import pandas as pd
import numpy as np
import time
import random
from datetime import datetime

file_name = r"S:\ip\hospital_monitor.xlsx"

patients = ["P1", "P2", "P3", "P4", "P5"]

def generate_ecg():
    t = np.linspace(0, 1, 200)
    ecg = (
        0.6*np.sin(2*np.pi*5*t) +
        0.2*np.sin(2*np.pi*15*t) +
        0.1*np.random.normal(0, 0.2, len(t))
    )
    return ecg.tolist()

while True:
    data = []

    for p in patients:
        hr = np.random.randint(60, 120)
        spo2 = np.random.randint(90, 100)
        temp = round(np.random.uniform(36, 39), 2)
        resp = np.random.randint(12, 25)

        operation = random.choice(["Done", "Not Done"])
        op_time = datetime.now().strftime("%Y-%m-%d %H:%M") if operation == "Done" else "Pending"

        data.append({
            "PatientID": p,
            "HeartRate": hr,
            "SpO2": spo2,
            "Temperature": temp,
            "Respiration": resp,
            "ECG": str(generate_ecg()),
            "Operation": operation,
            "OperationTime": op_time
        })

    df = pd.DataFrame(data)
    df.to_excel(file_name, index=False, engine="openpyxl")

    print("✅ Data updated...")
    time.sleep(3)