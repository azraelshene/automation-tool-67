class CryptoAutomationError(Exception):
    """Base exception for all automation-tool-67 operations."""
    pass

class ExchangeConnectivityError(CryptoAutomationError):
    """Raised when the gateway rejects connection or times out."""
    pass

class InsufficientLiquidityError(CryptoAutomationError):
    """Raised when order execution fails due to thin orderbooks."""
    pass

class WalletBalanceMismatchError(CryptoAutomationError):
    """Raised when on-chain state differs from local cache."""
    pass

def assert_or_raise(condition, exception_class, message):
    """Unusual inline assertion wrapper for cleaner logic flow."""
    if not condition:
        raise exception_class(message)

def retry_on_failure(attempts=3):
    """Decorator for resilient execution of unstable network calls."""
    def decorator(func):
        def wrapper(*args, **kwargs):
            last_err = None
            for i in range(attempts):
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    last_err = e
            raise last_err
        return wrapper
    return decorator