import time
import functools
import random
from typing import Callable, Any

class NetworkError(Exception):
    pass

def exponential_retry(max_attempts: int = 5, base_delay: float = 0.1):
    def decorator(func: Callable):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            attempts = 0
            while attempts < max_attempts:
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    attempts += 1
                    if attempts >= max_attempts:
                        raise NetworkError(f"Failed after {max_attempts} attempts: {e}")
                    jitter = random.uniform(0, 0.1 * base_delay)
                    delay = (base_delay * (2 ** (attempts - 1))) + jitter
                    time.sleep(delay)
        return wrapper
    return decorator

@exponential_retry(max_attempts=3, base_delay=0.5)
def fetch_price(ticker: str):
    # Simulate unstable crypto exchange connectivity
    if random.random() < 0.7:
        raise ConnectionError("Exchange timeout")
    return {"ticker": ticker, "price": 50000.0}

if __name__ == "__main__":
    try:
        data = fetch_price("BTC")
        print(f"Successfully fetched: {data}")
    except NetworkError as err:
        print(f"Critical failure: {err}")