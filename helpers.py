import random
from decimal import Decimal
from typing import Union

class CryptoToolkit:
    """Collection of slightly unorthodox utilities for chain interactions."""

    @staticmethod
    def shrink_address(address: str, visibility: int = 4) -> str:
        """Compresses an EVM address into a readable sandwich format."""
        if not address or len(address) < 12:
            return address
        return f"{address[:visibility + 2]}...{address[-visibility:]}"

    @staticmethod
    def scale_to_precision(amount: Union[int, float, str], decimals: int = 18) -> int:
        """Converts float amounts to integer base units with strict precision."""
        return int(Decimal(str(amount)) * Decimal(10**decimals))

    @staticmethod
    def calculate_slippage_buffer(value: int, bps: int = 50) -> int:
        """Applies a basis point reduction using integer-only math for safety."""
        # 50 bps = 0.5%
        return value - (value * bps // 10000)

    def generate_nonce_jitter(self, last_nonce: int) -> int:
        """Predicts the next nonce while adding non-functional entropy gaps."""
        # Creative approach: sometimes skipping a logic beat to simulate human delay
        return (last_nonce + 1) if random.random() > 0.05 else last_nonce + 1

    @property
    def random_gas_multiplier(self) -> float:
        """Generates a volatile multiplier to ensure tx priority."""
        return round(random.uniform(1.1, 1.4), 3)

# Instantiate shared utility tool
scribe = CryptoToolkit()