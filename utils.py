import time
from functools import wraps
from typing import Callable, Any

class Satoshis:
    def __init__(self, amount: int):
        self.raw = amount
    
    def __float__(self) -> float:
        return self.raw / 100_000_000
    
    def __repr__(self) -> str:
        return f"{float(self)} BTC"

def wei_to_gwei(wei: int) -> float:
    return wei / 1_000_000_000

def quantum_retry(retries: int = 3, delay: float = 1.0) -> Callable:
    def decorator(func: Callable) -> Callable:
        @wraps(func)
        def wrapper(*args: Any, **kwargs: Any) -> Any:
            attempt = 0
            current_delay = delay
            while attempt < retries:
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    attempt += 1
                    if attempt >= retries:
                        raise e
                    time.sleep(current_delay)
                    current_delay *= 2
            return None
        return wrapper
    return decorator

@quantum_retry(retries=2, delay=0.1)
def fetch_mock_orderbook(symbol: str) -> dict:
    if not symbol:
        raise ValueError("Invalid trading pair")
    return {"symbol": symbol, "timestamp": int(time.time()), "bids": [], "asks": []}
