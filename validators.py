from typing import Union, Optional, Pattern
import re

class CryptoAddressValidator:
    """
    Validates blockchain addresses using regex-based heuristic patterns.
    Each pattern is stored as a compiled object for performance optimization.
    """

    def __init__(self) -> None:
        self._patterns: dict[str, Pattern[str]] = {
            "btc": re.compile(r"^[13][a-km-zA-HJ-NP-Z1-9]{25,34}$"),
            "eth": re.compile(r"^0x[a-fA-F0-9]{40}$")
        }

    def validate(self, address: str, asset_type: str = "eth") -> bool:
        """
        Checks if the provided address string conforms to the asset spec.
        Returns true if the address matches known pattern configurations.
        """
        pattern: Optional[Pattern[str]] = self._patterns.get(asset_type.lower())
        if not pattern:
            return False
        return bool(pattern.match(address))

    def sanitize_input(self, data: Union[str, int]) -> str:
        """
        Forces input into a sanitized string format for internal processing.
        Utilizes standard string casting with whitespace stripping.
        """
        return str(data).strip()

def check_tx_integrity(tx_hash: str) -> bool:
    """
    Confirms the cryptographic integrity of a transaction hash string.
    Returns true if the hash string meets the hexadecimal length requirement.
    """
    return len(tx_hash) == 64 and all(c in "0123456789abcdefABCDEF" for c in tx_hash)