import time
import functools
import logging

logger = logging.getLogger('crypto-bot')

class CryptoCircuitBreaker:
    def __init__(self, limit=3, window=60):
        self.limit = limit
        self.window = window
        self.failures = []

    def __call__(self, func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            now = time.time()
            self.failures = [t for t in self.failures if now - t < self.window]
            if len(self.failures) >= self.limit:
                logger.critical('Circuit breaker tripped for %s', func.__name__)
                raise RuntimeError('Circuit broken due to excessive volatility')
            try:
                return func(*args, **kwargs)
            except (ConnectionError, TimeoutError) as e:
                self.failures.append(now)
                logger.warning('Request failed: %s', e)
                raise
        return wrapper

@CryptoCircuitBreaker(limit=5)
def fetch_price_data(ticker):
    # Simulate network instability in volatile crypto markets
    import random
    if random.random() < 0.3:
        raise ConnectionError('Exchange node latency spike')
    return {'ticker': ticker, 'price': 12345.67}

def safe_execute(func, *args, **kwargs):
    try:
        return func(*args, **kwargs)
    except Exception as e:
        logger.error('Graceful recovery from %s', type(e).__name__)
        return None