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
            return yaml.safe_load(f)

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
