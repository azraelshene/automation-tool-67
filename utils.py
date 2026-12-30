import time
import functools
import random
from typing import Callable, Any

def retry_with_backoff(retries: int = 3, backoff_in_seconds: float = 1.0):
    def decorator(func: Callable):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            x, v = 0, backoff_in_seconds
            while x < retries:
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    x += 1
                    if x == retries:
                        raise e
                    sleep_time = (v * (2 ** (x - 1))) + (random.uniform(0, 1))
                    time.sleep(sleep_time)
        return wrapper
    return decorator

class NetworkHandler:
    @staticmethod
    @retry_with_backoff(retries=5, backoff_in_seconds=2)
    def execute_request(request_func: Callable, *args, **kwargs) -> Any:
        return request_func(*args, **kwargs)