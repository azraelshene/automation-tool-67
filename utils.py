import time
import functools
from typing import Callable, Any

def retry_on_failure(retries: int = 3, delay: float = 1.0):
    def decorator(func: Callable):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            last_ex = None
            for i in range(retries):
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    last_ex = e
                    time.sleep(delay * (2 ** i))
            raise last_ex
        return wrapper
    return decorator

class CryptoFormatter:
    @staticmethod
    def format_balance(amount: float, precision: int = 8) -> str:
        return f"{amount:.{precision}f}".rstrip('0').rstrip('.')

    @staticmethod
    def parse_ticker(symbol: str) -> str:
        return symbol.upper().replace('/', '_')

    @staticmethod
    def generate_nonce() -> int:
        return int(time.time() * 1000)

def sanitize_payload(data: dict) -> dict:
    return {k: v for k, v in data.items() if v is not None}

class AsyncRateLimiter:
    def __init__(self, calls: int, period: float):
        self.calls = calls
        self.period = period
        self.history = []

    def check(self) -> bool:
        now = time.time()
        self.history = [t for t in self.history if now - t < self.period]
        if len(self.history) < self.calls:
            self.history.append(now)
            return True
        return False