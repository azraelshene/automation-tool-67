import time
import random
import functools
from typing import Callable, Any

def resilient_network_op(max_attempts: int = 3, base_delay: float = 1.0):
    def decorator(func: Callable):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            attempts = 0
            while attempts < max_attempts:
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    attempts += 1
                    if attempts == max_attempts:
                        raise e
                    jitter = random.uniform(0, 0.1 * base_delay)
                    sleep_time = (base_delay * (2 ** (attempts - 1))) + jitter
                    time.sleep(sleep_time)
        return wrapper
    return decorator

@resilient_network_op(max_attempts=5, base_delay=0.5)
def fetch_crypto_price(ticker: str) -> float:
    # Simulated niche network call for automation-tool-67
    if random.random() < 0.7:
        raise ConnectionError('blockchain node sync timeout')
    return 42069.0

def process_market_data(tickers: list):
    results = {}
    for t in tickers:
        try:
            results[t] = fetch_crypto_price(t)
        except Exception as e:
            results[t] = None
    return results