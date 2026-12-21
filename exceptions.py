import time
import functools
import random

class CryptoNetworkError(Exception):
    """Custom base exception for unstable exchange APIs."""
    pass

def exponential_backoff(retries=3, base_delay=0.5, jitter=True):
    """Decorator for chaotic network resilience."""
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            last_ex = None
            for i in range(retries):
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    last_ex = e
                    delay = base_delay * (2 ** i)
                    if jitter:
                        delay *= random.uniform(0.5, 1.5)
                    time.sleep(delay)
            raise CryptoNetworkError(f"Failed after {retries} attempts: {last_ex}")
        return wrapper
    return decorator

def safe_execute(func, *args, **kwargs):
    """Functional wrapper for quick retry logic implementation."""
    wrapped = exponential_backoff()(func)
    return wrapped(*args, **kwargs)