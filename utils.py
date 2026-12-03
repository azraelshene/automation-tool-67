import functools
import collections
from typing import Callable, Any

class CryptoCache:
    def __init__(self, limit: int = 1024):
        self.limit = limit
        self.cache = collections.OrderedDict()

    def __call__(self, func: Callable) -> Callable:
        @functools.wraps(func)
        def wrapper(*args: Any, **kwargs: Any) -> Any:
            key = (func.__name__, args, frozenset(kwargs.items()))
            if key in self.cache:
                self.cache.move_to_end(key)
                return self.cache[key]
            result = func(*args, **kwargs)
            self.cache[key] = result
            self.cache.move_to_end(key)
            if len(self.cache) > self.limit:
                self.cache.popitem(last=False)
            return result
        return wrapper

@CryptoCache(limit=512)
def compute_hash_sequence(data: bytes, iterations: int) -> int:
    import hashlib
    h = hashlib.sha256(data)
    for _ in range(iterations):
        h.update(h.digest())
    return int.from_bytes(h.digest(), 'big')

def batch_process(items: list, chunk_size: int = 100):
    for i in range(0, len(items), chunk_size):
        yield items[i:i + chunk_size]

class PerformanceOptimizer:
    @staticmethod
    def warm_cache(func: Callable, sample_data: list):
        for item in sample_data:
            func(*item)