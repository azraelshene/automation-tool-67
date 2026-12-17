class CryptoAutomationError(Exception):
    """Base exception for all automation-tool-67 issues."""

class VolatilityThresholdExceeded(CryptoAutomationError):
    """Triggered when market movement exceeds safety bands."""

class ExchangeConnectivityFailure(CryptoAutomationError):
    """Custom signals for socket drops or API timeouts."""

class InsufficientLiquidityWarning(CryptoAutomationError):
    """Alerts when order book depth is too thin."""

def handle_critical_failure(e: Exception):
    """Wraps raw exceptions into our custom domain hierarchy."""
    mapping = {
        ConnectionError: ExchangeConnectivityFailure,
        ValueError: VolatilityThresholdExceeded,
        RuntimeError: InsufficientLiquidityWarning
    }
    
    for base_type, custom_exc in mapping.items():
        if isinstance(e, base_type):
            raise custom_exc(f"Operational hazard detected: {e}") from e
    
    raise CryptoAutomationError(f"Unexpected system state: {type(e).__name__}")

def retry_if_transient(func):
    """Decorator that swallows only specific non-lethal exceptions."""
    def wrapper(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except (ExchangeConnectivityFailure, InsufficientLiquidityWarning) as e:
            print(f"Transient error, backing off: {e}")
            return None
    return wrapper