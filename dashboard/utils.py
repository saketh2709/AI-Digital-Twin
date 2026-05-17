import pandas as pd
from pymongo import MongoClient

def load_data():
    client = MongoClient("mongodb://localhost:27017")
    db = client["digital_twin"]
    collection = db["sensor_data"]

    data = list(collection.find())

    if len(data) == 0:
        return pd.DataFrame()

    df = pd.DataFrame(data)

    if "_id" in df.columns:
        df = df.drop(columns=["_id"])

    if "energy" in df.columns:
        df["energy_usage"] = df["energy_usage"].fillna(df["energy"])

    for col in ["temperature", "humidity", "occupancy", "energy_usage"]:
        if col in df.columns:
            df[col] = pd.to_numeric(df[col], errors="coerce")

    df = df.dropna()

    return df


def compute_health_score(df):
    if df.empty:
        return 0

    temp_score = max(0, 100 - df["temperature"].mean())
    energy_score = max(0, 100 - df["energy_usage"].mean()/2)
    occupancy_score = max(0, 100 - df["occupancy"].mean()*2)

    return round((temp_score + energy_score + occupancy_score) / 3, 2)


# 🚨 NEW ALERT ENGINE
def generate_alerts(df):
    alerts = []

    if df.empty:
        return alerts

    latest = df.tail(1).iloc[0]

    if latest["energy_usage"] > 110:
        alerts.append("Critical: Energy usage is very high")

    if latest["temperature"] > 33:
        alerts.append("Warning: Temperature is high")

    if latest["occupancy"] > 45:
        alerts.append("Warning: Occupancy is high")

    if latest["energy_usage"] < 80 and latest["temperature"] < 28:
        alerts.append("System stable")

    return alerts