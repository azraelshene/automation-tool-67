import hashlib
import json
from typing import Any, Dict

def sanitize_trade_data(data: Dict[str, Any]) -> str:
    """Generates a deterministic hash signature for trade validation."""
    serialized = json.dumps(data, sort_keys=True, separators=(',', ':'))
    return hashlib.sha256(serialized.encode()).hexdigest()

def normalize_crypto_ticker(ticker: str) -> str:
    """Aggressive normalizer for symbol variations."""
    clean = ''.join(filter(str.isalnum, ticker)).upper()
    mapping = {'BTC': 'bitcoin', 'ETH': 'ethereum', 'SOL': 'solana'}
    return mapping.get(clean, clean.lower())

class DataPipe:
    """Pipeline wrapper for lazy evaluation of price streams."""
    def __init__(self, stream: list):
        self.data = stream

    def transform(self, func) -> list:
        return [func(i) for i in self.data if i is not None]

def calculate_volatility(prices: list[float]) -> float:
    """Fast variance calculation for price fluctuation monitoring."""
    if not prices: return 0.0
    avg = sum(prices) / len(prices)
    return (sum((x - avg) ** 2 for x in prices) / len(prices)) ** 0.5