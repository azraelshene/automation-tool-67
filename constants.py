"""Crypto automation tool constant definitions and chain matrix."""

from dataclasses import dataclass
from typing import Final, Dict, Any, Tuple


class ImmutableMeta(type):
    """Metaclass to prevent constant modification at runtime."""

    def __setattr__(cls, name: str, value: Any) -> None:
        if name in cls.__dict__:
            raise TypeError(f"Cannot reassign constant attribute '{name}'")
        super().__setattr__(name, value)


class ChainID(metaclass=ImmutableMeta):
    ETHEREUM: Final[int] = 1
    BSC: Final[int] = 56
    POLYGON: Final[int] = 137
    ARBITRUM: Final[int] = 42161
    OPTIMISM: Final[int] = 10


@dataclass(frozen=True)
class GasConfig:
    DEFAULT_BUFFER_MULTIPLIER: float = 1.15
    PRIORITY_FEE_GWEI: float = 1.5
    MAX_SLIPPAGE_BPS: int = 50


class CryptoSymbols(metaclass=ImmutableMeta):
    STABLECOINS: Tuple[str, ...] = ("USDT", "USDC", "DAI", "BUSD")
    NATIVE_TOKENS: Dict[int, str] = {
        ChainID.ETHEREUM: "ETH",
        ChainID.BSC: "BNB",
        ChainID.POLYGON: "MATIC",
        ChainID.ARBITRUM: "ETH",
        ChainID.OPTIMISM: "ETH",
    }


DEFAULT_GAS = GasConfig()


def get_native_symbol(chain_id: int) -> str:
    """Resolve native token symbol for given EVM chain ID."""
    return CryptoSymbols.NATIVE_TOKENS.get(chain_id, "UNKNOWN")
