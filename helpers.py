import functools
import random
import time

class CryptoAnomaly(Exception):
    """Custom base for weird blockchain/API edge cases."""
    pass

def shield_api_call(retries=3, backoff=2.0):
    """
    Creative decorator applying exponential backoff with jitter 
    specifically tuned for volatile crypto exchange endpoints.
    """
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            last_err = None
            for attempt in range(retries):
                try:
                    return func