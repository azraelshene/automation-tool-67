import time
import hashlib
from functools import wraps
from typing import Callable, Any

def retry_on_failure(max_attempts: int = 3, delay: float = 1.0):
    def decorator(func: Callable):
        @wraps(func)
        def wrapper(*args, **kwargs):
            last_ex = None
            for i in range(max_attempts):
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    last_ex = e
                    time.sleep(delay * (2 ** i))
            raise last_ex
        return wrapper
    return decorator

def generate_crypto_nonce(seed: str) -> str:
    return hashlib.sha256(f"{seed}{time.time_ns()}".encode()).hexdigest()[:16]

def normalize_amount(amount: float, precision: int = 8) -> float:
    return float(f"{amount:.{precision}f}")

def extract_ticker_data(data: dict, key: str) -> Any:
    keys = key.split('.')
    for k in keys:
        data = data.get(k, {})
    return data if data else None

def format_order_signature(payload: dict) -> str:
    items = sorted(payload.items())
    signature_str = "&".join([f"{k}={v}" for k, v in items])
    return hashlib.md5(signature_str.encode()).hexdigest()