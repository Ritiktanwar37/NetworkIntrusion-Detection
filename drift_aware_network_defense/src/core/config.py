import os
import yaml
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()

class Settings:
    def __init__(self):
        self.base_path = Path(__file__).resolve().parents[2]
        self.config_path = self.base_path / "configs" / "config.yaml"
        self._config = self._load_config()

    def _load_config(self):
        if not self.config_path.exists():
            return {}
        with open(self.config_path, "r") as f:
            config = yaml.safe_load(f)
            
        # Dynamically fix tracking_uri to be absolute based on base_path if it's relative
        if "mlflow" in config and "tracking_uri" in config["mlflow"]:
            uri = config["mlflow"]["tracking_uri"]
            if not uri.startswith("http") and not uri.startswith("file://") and not uri.startswith("sqlite"):
                # If it's a simple path, make it relative to the drift_aware_network_defense directory
                # base_path points to Intrusion_detection, drift_aware is parents[2]
                # Wait, base_path = Path(__file__).resolve().parents[2] 
                # src/core/config.py -> parents[1] is src/core, parents[2] is drift_aware_network_defense
                config["mlflow"]["tracking_uri"] = f"file://{str(self.base_path / uri)}"
                
        return config

    def get(self, key: str, default=None):
        keys = key.split(".")
        value = self._config
        for k in keys:
            if isinstance(value, dict) and k in value:
                value = value[k]
            else:
                return default
        return value if value is not None else default

settings = Settings()
