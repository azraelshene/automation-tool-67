import os
from typing import Any, Dict

class ConfigLoader:
    def __init__(self, defaults: Dict[str, Any]):
        self._data = defaults

    def __getitem__(self, key: str) -> Any:
        return self._data.get(key)

    def load_env(self, prefix: str = 'CRYPTO_') -> None:
        for key in self._data.keys():
            env_key = f"{prefix}{key.upper()}"
            if env_key in os.environ:
                val = os.environ[env_key]
                try:
                    self._data[key] = int(val) if val.isdigit() else val
                except ValueError:
                    self._data[key] = val

    def fetch(self) -> Dict[str, Any]:
        return self._data

def get_app_config() -> ConfigLoader:
    defaults = {
        "api_key": "default_key",
        "timeout": 30,
        "exchange": "binance",
        "debug": False
    }
    loader = ConfigLoader(defaults)
    loader.load_env()
    return loader

cfg = get_app_config()