import logging
import sys
from typing import Any, Optional

class CryptoLogger:
    """Custom logger for automation-tool-67 transactions."""

    def __init__(self, name: str = "crypto_bot") -> None:
        self.logger = logging.getLogger(name)
        self.logger.setLevel(logging.DEBUG)
        handler = logging.StreamHandler(sys.stdout)
        formatter = logging.Formatter(
            "%(asctime)s | %(levelname)-8s | %(message)s"
        )
        handler.setFormatter(formatter)
        self.logger.addHandler(handler)

    def info(self, msg: str, extra: Optional[dict[str, Any]] = None) -> None:
        """Log informational events with optional data payload."""
        context = f" | data={extra}" if extra else ""
        self.logger.info(f"{msg}{context}")

    def alert(self, tx_hash: str, status: str) -> None:
        """Trigger urgent notification for blockchain events."""
        self.logger.critical(f"ALERT: Tx {tx_hash} entered {status} state")

    @staticmethod
    def format_wei(amount: int) -> str:
        """Convert wei to human-readable format string."""
        return f"{amount / 10**18:.6f} ETH"

logger = CryptoLogger()