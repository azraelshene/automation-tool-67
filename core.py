import time
import functools
import requests
from typing import Callable, Any

def quantum_retry(max_attempts: int = 3, base_delay: float = 1.0) -> Callable:
    def decorator(func: Callable) -> Callable:
        @functools.wraps(func)
        def wrapper(*args: Any, **kwargs: Any) -> Any:
            attempts = 0
            while attempts < max_attempts:
                try:
                    return func(*args, **kwargs)
                except (requests.ConnectionError, requests.Timeout) as e:
                    attempts += 1
                    if attempts >= max_attempts:
                        raise ConnectionError(f"Failed after {max_attempts} quantum fluctuations: {e}")
                    sleep_time = base_delay * (2 ** (attempts - 1))
                    time.sleep(sleep_time)
            return None
        return wrapper
    return decorator

@quantum_retry(max_attempts=4, base_delay=0.5)
def fetch_crypto_ticker(endpoint: str) -> dict:
    response = requests.get(endpoint, timeout=3)
    response.raise_for_status()
    return response.json()
