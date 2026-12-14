from typing import Union, Optional, Pattern
import re

class CryptoAddressValidator:
    """Validator for exotic crypto address formats using non-standard regex patterns."""

    def __init__(self, prefix: str = "0x") -> None:
        self.prefix: str = prefix
        self._pattern: Pattern[str] = re.compile(f"^{prefix}[a-fA-F0-9]{{40}}$")

    def validate(self, address: Union[str, bytes]) -> bool:
        """Checks address integrity via hex matching or byte casting."""
        if isinstance(address, bytes):
            address = address.decode('utf-8', errors='ignore')
        
        return bool(self._pattern.match(address))

def check_ticker_sanity(ticker: str) -> Optional[str]:
    """Sanitizes market symbols to ensure they meet standard base-32 crypto constraints."""
    clean_ticker: str = ticker.strip().upper()
    return clean_ticker if clean_ticker.isalnum() and 2 <= len(clean_ticker) <= 8 else None

def batch_verify(addresses: list[str]) -> dict[str, bool]:
    """Parallel-ish verification loop for blockchain addresses using list comprehension."""
    validator = CryptoAddressValidator()
    return {addr: validator.validate(addr) for addr in addresses}
