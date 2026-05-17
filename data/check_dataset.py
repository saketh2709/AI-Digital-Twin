import pandas as pd

df = pd.read_csv("data/building_sensor_data.csv")

print("Columns:")
print(df.columns)

print("\nFirst 10 rows:")
print(df.head(10))

print("\nMissing values count:")
print(df.isna().sum())

print("\nTotal rows:", len(df))