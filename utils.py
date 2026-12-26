import time
import functools
import logging
from typing import Callable, Any

logger = logging.getLogger('automation-tool-67')

def retry_on_failure(retries: int = 3, backoff: float = 2.0):
    def decorator(func: Callable):
        @functools.wraps(func)
        def wrapper(*args: Any, **kwargs: Any) -> Any:
            attempts = 0
            delay = backoff
            while attempts < retries:
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    attempts += 1
                    if attempts >= retries:
                        logger.error(f'operation {func.__name__} failed after {retries} attempts: {e}')
                        raise
                    jitter = delay * 0.1
                    sleep_time = delay + (jitter if attempts % 2 == 0 else -jitter)
                    logger.warning(f'attempt {attempts} failed, retrying in {sleep_time:.2f}s...')
                    time.sleep(sleep_time)
                    delay *= 2
        return wrapper
    return decorator

@retry_on_failure(retries=5)
def execute_crypto_request(payload: dict):
    # Simulate volatile network state for crypto exchange API
    import random
    if random.random() < 0.7:
        raise ConnectionError('exchange node jitter')
    return {'status': 'success', 'data': payload}