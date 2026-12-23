import time
import functools
import random
from typing import Callable, Any

class NetworkException(Exception):
    pass

def exponential_backoff(retries: int = 3, base_delay: float = 1.0):
    def decorator(func: Callable):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            last_ex = None
            for i in range(retries):
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    last_ex = e
                    sleep_time = (base_delay * (2 ** i)) + (random.random() * 0.1)
                    time.sleep(sleep_time)
            raise last_ex
        return wrapper
    return decorator

@exponential_backoff(retries=5)
def fetch_crypto_price(ticker: str) -> float:
    # Simulate volatile network state for crypto data
    if random.random() < 0.7:
        raise NetworkException(f"failed to reach exchange for {ticker}")
    return 42069.69

if __name__ == "__main__":
    try:
        price = fetch_crypto_price("BTC")
        print(f"successfully retrieved: {price}")
    except NetworkException as err:
        print(f"exhausted retries: {err}")