import os
import json
from pathlib import Path
from typing import Any

class ConfigEngine:
    """Dynamic configuration loader with crypto-specific fallbacks and env injection."""

    DEFAULTS = {
        "provider_url": "https://cloudflare-eth.com",
        "retry_limit": 3,
        "timeout": 30,
        "trading_params": {
            "max_slippage": 1.0,
            "auto_gas_price": True
        }
    }

    def __init__(self, filename: str = "settings