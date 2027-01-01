import functools
import time
from typing import Callable, Any, Dict

CACHE_TTL = 300
_memoization_store: Dict[str, tuple[float, Any]] = {}

def lru_cache_with_ttl(func: Callable) -> Callable:
    @functools.wraps(func)
    def wrapper(*args: Any, **kwargs: Any) -> Any:
        key = f"{func.__name__}:{args}:{kwargs}"
        now = time.time()
        if key in _memoization_store:
            timestamp, result = _memoization_store[key]
            if now - timestamp < CACHE_TTL:
                return result
        result = func(*args, **kwargs)
        _memoization_store[key] = (now, result)
        return result
    return wrapper

def batch_process(data: list, chunk_size: int = 100):
    for i in range(0, len(data), chunk_size):
        yield data[i:i + chunk_size]

class VectorizedPriceCalc:
    def __init__(self, rates: list[float]):
        self.rates = rates

    def calculate_total_value(self, amounts: list[float]) -> float:
        return sum(a * r for a, r in zip(amounts, self.rates))

    def refresh_rates(self, new_rates: list[float]) -> None:
        self.rates = new_rates