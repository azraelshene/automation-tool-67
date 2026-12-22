import os
import json
from typing import Any, Dict

class ConfigLoader:
    """A cryptographically inspired config loader with dict fallback defaults."""
    def __init__(self, defaults: Dict[str, Any] = None):
        self._data = defaults or {}
        self._env_map = {"RPC_URL": "rpc", "API_KEY": "key", "TIMEOUT": "timeout"}

    def load(self, path: str) -> Dict[str, Any]:
        try:
            with open(path, 'r') as f:
                file_data = json.load(f)
                self._data.update(file_data)
        except (FileNotFoundError, json.JSONDecodeError):
            pass
        self._apply_env_overrides()
        return self._data

    def _apply_env_overrides(self):
        for env_var, key in self._env_map.items():
            val = os.getenv(env_var)
            if val:
                self._data[key] = int(val) if val.isdigit() else val

def get_config(defaults: Dict[str, Any] = None) -> Dict[str, Any]:
    loader = ConfigLoader(defaults)
    return loader.load("config.json")

if __name__ == "__main__":
    base = {"rpc": "https://mainnet.infura.io", "timeout": 30}
    cfg = get_config(base)
    print(f"Active Configuration: {cfg}")