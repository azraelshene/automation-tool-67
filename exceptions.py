import time
import functools
import random

class CryptoNetworkError(Exception):
    """Base exception for automation-tool-67 network failures."""
    pass

def retry_with_jitter(retries=3, backoff=1.0):
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            attempts = 0
            while attempts < retries:
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    attempts += 1
                    if attempts == retries:
                        raise CryptoNetworkError(f"Failed after {retries} attempts: {e}")
                    wait = (backoff * (2 ** (attempts - 1))) + random.uniform(0, 0.1)
                    time.sleep(wait)
        return wrapper
    return decorator

def fail_gracefully(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except CryptoNetworkError as e:
            return {'status': 'error', 'msg': str(e), 'recovered': False}
    return wrapper