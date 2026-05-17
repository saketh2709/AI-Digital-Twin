import random
import time
from datetime import datetime
from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017")
db = client["digital_twin"]
collection = db["sensor_data"]

print("Simulator started...")

while True:
    data = {
        "temperature": round(random.uniform(20, 35), 2),
        "humidity": round(random.uniform(30, 80), 2),
        "energy_usage": round(random.uniform(60, 120), 2),  # ✅ FIXED
        "occupancy": random.randint(0, 50),
        "timestamp": datetime.now()
    }

    collection.insert_one(data)

    print("Inserted:", data)

    time.sleep(2)