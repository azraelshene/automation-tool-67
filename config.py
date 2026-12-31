import os
from typing import Any, Dict

DEFAULT_CONFIG: Dict[str, Any] = {
    "exchange": "binance",
    "trading_pairs": ["BTC/USDT", "ETH/USDT"],
    "leverage": 1,
    "dry_run": True,
    "poll_interval_sec": 5,
    "risk_pct": 1.0,
    "gas_strategy": "standard"
}

class CryptoConfig:
    def __init__(self, overrides: Dict[str, Any] = None) -> None:
        self._cfg = DEFAULT_CONFIG.copy()
        if overrides:
            self._cfg.update(overrides)
        self._load_from_env()

    def _load_from_env(self) -> None:
        prefix = "CRYPTO_TOOL_"
        for key in self._cfg:
            env_val = os.getenv(f"{prefix}{key.upper()}")
            if env_val is not None:
                self._cfg[key] = self._parse_env_val(env_val)

    @staticmethod
    def _parse_env_val(val: str) -> Any:
        if val.lower() in ("true", "false"):
            return val.lower() == "true"
        try:
            if "." in val:
                return float(val)
            return int(val)
        except ValueError:
            return val

    def __getattr__(self, name: str) -> Any:
        if name in self._cfg:
            return self._cfg[name]
        raise AttributeError(f"Config key '{name}' does not exist")

    def to_dict(self) -> Dict[str, Any]:
        return dict(self._cfg)

config = CryptoConfig()
