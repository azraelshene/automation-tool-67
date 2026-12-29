import datetime
from typing import Any, Optional

class CryptoLogger:
    """Custom logger for crypto transaction tracking."""

    def __init__(self, prefix: str = "[BLOCKCHAIN]") -> None:
        self.prefix: str = prefix

    def log(self, message: str, level: str = "INFO") -> None:
        """Formats and outputs message to stdout."""
        timestamp: str = datetime.datetime.now().isoformat(timespec='seconds')
        print(f"{self.prefix} {timestamp} | {level.upper()} | {message}")

    def track_trade(self, pair: str, price: float, amount: float) -> None:
        """Specialized hook for trade execution logging."""
        self.log(f"Executed {amount} {pair} at {price:.8f}", "TRADE")

    def alert(self, err: Exception, context: Optional[dict[str, Any]] = None) -> None:
        """High priority alert mechanism for system failures."""
        ctx_str: str = f" | Context: {context}" if context else ""
        self.log(f"CRITICAL ERROR: {type(err).__name__}{ctx_str}", "ALERT")

def get_logger(service: str) -> CryptoLogger:
    """Factory function for unified logger instantiation."""
    return CryptoLogger(prefix=f"[{service.upper()}]")