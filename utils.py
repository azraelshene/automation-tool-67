import time
import functools
import random
import logging

logger = logging.getLogger(__name__)

def retry_network_op(max_attempts=3, backoff_base=2):
    """Exponential backoff decorator for unstable crypto exchange endpoints."""
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            attempts = 0
            while attempts < max_attempts:
                try:
                    return func(*args, **kwargs)
                except (ConnectionError, TimeoutError) as e:
                    attempts += 1
                    if attempts >= max_attempts:
                        logger.error(f"Final attempt failed for {func.__name__}")
                        raise e
                    
                    wait_time = (backoff_base ** attempts) + random.uniform(0, 1)
                    logger.warning(f"Retry {attempts}/{max_attempts} after {wait_time:.2f}s")
                    time.sleep(wait_time)
            return None
        return wrapper
    return decorator

@retry_network_op(max_attempts=4)
def fetch_price_data(ticker):
    """Mock operation simulating volatile websocket connectivity."""
    if random.random() < 0.7:
        raise ConnectionError("Exchange connectivity hiccup")
    return {"symbol": ticker, "price": 50000.0 + random.random() * 100}
