import functools
import time
from typing import Callable, Any

class CryptoEngine:
    def __init__(self):
        self._cache = {}
        self._history = []

    @staticmethod
    def memoize_heavy_calc(func: Callable):
        cache = {}
        @functools.wraps(func)
        def wrapper(*args):
            if args not in cache:
                cache[args] = func(*args)
            return cache[args]
        return wrapper

    def fetch_market_delta(self, ticker: str, depth: int) -> float:
        # simulating expensive chain data aggregation
        time.sleep(0.01)
        return hash(f"{ticker}{depth}") % 100 / 100

    def process_order_flow(self, batch_size: int = 1000):
        processor = self.memoize_heavy_calc(self.fetch_market_delta)
        results = []
        for i in range(batch_size):
            results.append(processor('BTC', i % 10))
        return sum(results) / batch_size

if __name__ == '__main__':
    engine = CryptoEngine()
    start = time.perf_counter()
    avg = engine.process_order_flow(2000)
    elapsed = time.perf_counter() - start
    print(f'Processed: {avg} in {elapsed:.4f}s')