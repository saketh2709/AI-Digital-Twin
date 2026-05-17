import pandas as pd
from sklearn.ensemble import IsolationForest
import joblib

# Load dataset
df = pd.read_csv("data/building_sensor_data.csv")

# Fix mixed columns (same as Day 4)
if "energy" in df.columns:
    df["energy_usage"] = df["energy_usage"].fillna(df["energy"])

# Drop unnecessary columns
for col in ["_id", "timestamp", "energy"]:
    if col in df.columns:
        df = df.drop(columns=[col])

# Convert to numeric
df["temperature"] = pd.to_numeric(df["temperature"], errors="coerce")
df["humidity"] = pd.to_numeric(df["humidity"], errors="coerce")
df["occupancy"] = pd.to_numeric(df["occupancy"], errors="coerce")
df["energy_usage"] = pd.to_numeric(df["energy_usage"], errors="coerce")

# Drop NaN
df = df.dropna()

print("Dataset size:", len(df))

# Features for anomaly detection
X = df[["temperature", "humidity", "occupancy", "energy_usage"]]

# Create model
model = IsolationForest(contamination=0.05)

# Train model
model.fit(X)

# Predict anomalies
df["anomaly"] = model.predict(X)

# Convert labels: -1 → anomaly, 1 → normal
df["anomaly_label"] = df["anomaly"].apply(lambda x: "Anomaly" if x == -1 else "Normal")

# Count anomalies
print(df["anomaly_label"].value_counts())

# Save model
joblib.dump(model, "models/anomaly_model.pkl")

print("Anomaly model saved!")

# Show some anomalies
anomalies = df[df["anomaly_label"] == "Anomaly"]

print("\nSample Anomalies:")
print(anomalies.head())
def generate_alert(row):
    if row["energy_usage"] > 120:
        return "⚠ High energy spike detected"
    elif row["temperature"] > 33:
        return "⚠ High temperature anomaly"
    elif row["occupancy"] > 40:
        return "⚠ Overcrowding detected"
    else:
        return "⚠ Unusual pattern detected"

df["alert"] = df.apply(
    lambda row: generate_alert(row) if row["anomaly_label"] == "Anomaly" else "Normal",
    axis=1
)

print("\nAnomaly Alerts:")
print(df[df["anomaly_label"] == "Anomaly"][["temperature","energy_usage","alert"]].head())