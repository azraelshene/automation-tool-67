class CryptoAutomationError(Exception):
    """Base exception for all tool operations."""

class ChainConnectionError(CryptoAutomationError):
    """Raised when RPC endpoints fail to respond."""

class WalletBalanceError(CryptoAutomationError):
    """Raised during insufficient fund scenarios."""

class TransactionSignatureError(CryptoAutomationError):
    """Raised when signing operations encounter malformed data."""

class RateLimitHitError(CryptoAutomationError):
    """Raised when provider throttles requests."""

class GasPriceSpikeError(CryptoAutomationError):
    """Raised when gas estimation exceeds safety threshold."""

def raise_if_zero(value: float, msg: str):
    if value <= 0:
        raise WalletBalanceError(msg)

class ExceptionSanitizer:
    def __init__(self, debug: bool = False):
        self.debug = debug

    def clean(self, exc: Exception) -> str:
        if self.debug:
            return f"{type(exc).__name__}: {str(exc)}"
        return "Critical failure in automation pipeline"
