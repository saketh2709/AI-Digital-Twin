import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error
import joblib

# Load dataset
df = pd.read_csv("data/building_sensor_data.csv")

# If energy_usage missing but energy exists, copy it
if "energy" in df.columns:
    df["energy_usage"] = df["energy_usage"].fillna(df["energy"])

# Drop unnecessary columns
columns_to_drop = ["_id", "timestamp", "energy"]

for col in columns_to_drop:
    if col in df.columns:
        df = df.drop(columns=[col])

# Convert columns to numeric
df["temperature"] = pd.to_numeric(df["temperature"], errors="coerce")
df["humidity"] = pd.to_numeric(df["humidity"], errors="coerce")
df["occupancy"] = pd.to_numeric(df["occupancy"], errors="coerce")
df["energy_usage"] = pd.to_numeric(df["energy_usage"], errors="coerce")

# Remove remaining missing rows
df = df.dropna()

print("Dataset size after cleaning:", len(df))

# Features
X = df[["temperature", "humidity", "occupancy"]]

# Target
y = df["energy_usage"]

# Train test split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Model
model = RandomForestRegressor(n_estimators=100)

# Train model
model.fit(X_train, y_train)

# Predictions
predictions = model.predict(X_test)

# Evaluate
error = mean_absolute_error(y_test, predictions)

print("Model trained successfully")
print("Mean Absolute Error:", error)

# Save model
joblib.dump(model, "models/energy_model.pkl")

print("Model saved successfully")

# Example prediction
sample_input = [[25, 60, 20]]

predicted_energy = model.predict(sample_input)

print("Predicted energy usage:", predicted_energy)