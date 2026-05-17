import pandas as pd
from pymongo import MongoClient
# connect to MongoDB
client = MongoClient("mongodb://localhost:27017")

db = client["digital_twin"]

collection = db["sensor_data"]
data = list(collection.find())
# convert to DataFrame
df = pd.DataFrame(data)
df = df.drop(columns=["_id"])
print(df.head())
print("Total records:", len(df))
df.to_csv("data/building_sensor_data.csv", index=False)
print("Dataset saved successfully")