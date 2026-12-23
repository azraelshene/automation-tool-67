from functools import wraps
import time
import logging

logger = logging.getLogger('automation-tool-67')

class CryptoVoidError(Exception):
    pass

class InsufficientGasError(CryptoVoidError):
    pass

def shield_execution(max_retries=3, backoff_factor=1.6):
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            attempt = 0
            delay = backoff_factor
            while attempt < max_retries:
                try:
                    return func(*args, **kwargs)
                except (ConnectionError, TimeoutError) as net_err:
                    attempt += 1
                    if attempt >= max_retries:
                        logger.critical(f'Network collapse on {func.__name__}: {net_err}')
                        raise CryptoVoidError('Execution lost in mempool void') from net_err
                    time.sleep(delay)
                    delay *= backoff_factor
                except ValueError as val_err:
                    if 'insufficient funds' in str(val_err).lower():
                        raise InsufficientGasError('Gas tank empty, operation aborted') from val_err
                    logger.error(f'Value anomaly in {func.__name__}: {val_err}')
                    raise
                except Exception as unexpected:
                    logger.exception(f'Uncharted exception in {func.__name__}: {unexpected}')
                    raise CryptoVoidError(f'Unknown genesis failure: {unexpected}') from unexpected
        return wrapper
    return decorator

def sanitize_wei(amount):
    try:
        parsed = int(amount)
        if parsed < 0:
            raise ValueError('Wei value cannot be negative')
        return parsed
    except (TypeError, ValueError) as err:
        logger.warning(f'Wei sanitization failed for input {amount}: {err}')
        return 0