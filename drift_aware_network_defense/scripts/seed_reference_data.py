import pandas as pd
from pymongo import MongoClient
import os

MONGO_URI = "mongodb://localhost:27017"

def seed_database(csv_path):
    print("Reading CSV...")
    df = pd.read_csv(csv_path)

    print(f"Loaded {len(df)} rows")

    client = MongoClient(MONGO_URI)
    db = client["network_db"]
    collection = db["network_logs"]

    records = df.to_dict(orient="records")

    print("Inserting into MongoDB...")
    collection.insert_many(records)

    print("Data inserted successfully!")

if __name__ == "__main__":
    seed_database("drift_aware_network_defense/src/data/phisingData.csv")