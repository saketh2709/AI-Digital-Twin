from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017")

db = client["digital_twin"]

collection = db["sensor_data"]

data = {
    "temperature":25,
    "humidity":60,
    "energy":45,
    "occupancy":10
}

collection.insert_one(data)

print("Test sensor data inserted")