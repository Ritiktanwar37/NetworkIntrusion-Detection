from pymongo import MongoClient
import pandas as pd
import yaml
import os
from dotenv import load_dotenv
from pathlib import Path

from src.core.logger import get_logger
from src.core.exceptions import DatabaseException

logger = get_logger(__name__)


class DataIngestion:
    def __init__(self):
        try:
            # Load environment variables
            load_dotenv()

            # Load config.yaml
            self.base_path = Path(__file__).resolve().parents[2]
            config_path = self.base_path / "configs" / "config.yaml"

            with open(config_path, "r") as file:
                config = yaml.safe_load(file)

            # Resolve Mongo URI from .env
            mongo_uri = os.getenv("MONGO_URI")

            self.mongo_uri = mongo_uri
            self.db_name = config["database"]["db_name"]
            self.collection_name = config["database"]["collection_name"]
            self.local_csv_path = self.base_path / "src" / "data" / "phisingData.csv"

            logger.info("Initializing MongoDB connection (with CSV fallback)...")

            try:
                self.client = MongoClient(self.mongo_uri, serverSelectionTimeoutMS=2000)
                # Check connection
                self.client.server_info()
                self.db = self.client[self.db_name]
                self.collection = self.db[self.collection_name]
                self.use_mongodb = True
                logger.info("MongoDB connection established.")
            except Exception as e:
                logger.warning(f"Failed to connect to MongoDB: {e}. Falling back to local CSV.")
                self.use_mongodb = False

        except Exception as e:
            logger.error("Failed to initialize DataIngestion")
            raise DatabaseException(str(e))

    def fetch_data(self) -> pd.DataFrame:
        try:
            if self.use_mongodb:
                logger.info("Fetching data from MongoDB...")
                data = list(self.collection.find({}, {"_id": 0}))
                if not data:
                    logger.warning("No data found in MongoDB collection. Trying CSV fallback.")
                else:
                    df = pd.DataFrame(data)
                    logger.info(f"Fetched {len(df)} records from MongoDB.")
                    return df

            # Fallback to CSV
            logger.info(f"Fetching data from local CSV: {self.local_csv_path}")
            if not self.local_csv_path.exists():
                raise DatabaseException(f"Local CSV not found at {self.local_csv_path}")
            
            df = pd.read_csv(self.local_csv_path)
            logger.info(f"Fetched {len(df)} records from CSV.")
            return df

        except Exception as e:
            logger.error("Error while fetching data")
            raise DatabaseException(str(e))