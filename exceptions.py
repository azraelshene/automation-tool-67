from typing import Optional, Any

class CryptoAutomationError(Exception):
    """Base exception for all automation-tool-67 failures."""
    def __init__(self, message: str, context: Optional[dict[str, Any]] = None) -> None:
        super().__init__(message)
        self.context = context or {}

class MarketVolatilityException(CryptoAutomationError):
    """Raised when price swings exceed configured risk appetite."""
    pass

class InsufficientLiquidityError(CryptoAutomationError):
    """Raised when order books cannot fulfill the trade volume."""
    pass

class ExchangeConnectivityError(CryptoAutomationError):
    """Raised upon websocket or REST API handshake failures."""
    pass

def format_exception(exc: CryptoAutomationError) -> str:
    """Convert custom exception and its context into a loggable string."""
    base: str = f"[!] {exc.__class__.__name__}: {str(exc)}"
    if exc.context:
        details: str = ", ".join([f"{k}={v}" for k, v in exc.context.items()])
        return f"{base} | Metadata: {{{details}}}"
    return base