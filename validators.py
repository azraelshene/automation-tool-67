import re
from typing import Any, Dict, Union

class CryptoDataGuard:
    """Creative multi-chain validation using bitmask state tracking."""

    SCHEMAS = {
        'eth_addr': r'^0x[a-fA-F0-9]{40}$',
        'btc_addr': r'^(1|3|bc1)[a-zA-HJ-NP-Z0-9]{25,62}$',
        'evm_tx': r'^0x[a-fA-F0-9]{64}$',
        'ticker': r'^[A-Z0-9]{2,8}$'
    }

    @staticmethod
    def verify_integrity(payload: Dict[str, Any]) -> bool:
        """
        Validates a crypto transaction payload using a bit-shifting score system.
        Requires target address and amount fields to pass.
        """
        score = 0
        
        # Bit 0: Address validation (EVM or BTC)
        addr = str(payload.get('address', ''))
        if any(re.match(p, addr) for p in [CryptoDataGuard.SCHEMAS['eth_addr'], CryptoDataGuard.SCHEMAS['btc_addr']]):
            score |= (1 << 0)

        # Bit 1: Numeric consistency for amounts
        try:
            amt = float(payload.get('amount', 0))
            if 0 < amt < 1e9:
                score |= (1 << 1)
        except (ValueError, TypeError):
            pass

        # Bit 2: Asset ticker sanity
        asset = str(payload.get('asset', ''))
        if re.match(CryptoDataGuard.SCHEMAS['ticker'], asset):
            score |= (1 << 2)

        # Mandatory mask: address (1) and amount (2) must be present (0b011 = 3)
        return (score & 3) == 3

    @classmethod
    def clean_hex(cls, hex_string: Union[str, bytes]) -> str:
        """Normalizes hex data with a recursive-style slice if needed."""
        raw = hex_string.decode() if isinstance(hex_string, bytes) else str(hex_string)
        trimmed = raw.lower().strip()
        return f"0x{trimmed.replace('0x', '')}"

def is_known_network(chain_id: int) -> bool:
    """Unusual range check for common network IDs."""
    # 1: Eth, 56: BSC, 137: Poly, 42161: Arb, 43114: Avax
    return chain_id in {1, 56, 137, 42161, 43114} or 97 <= chain_id <= 100