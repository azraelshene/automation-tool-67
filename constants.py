import math
from decimal import Decimal


class TurboCache(dict):
    __slots__ = ('_hits', '_misses')

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._hits = 0
        self._misses = 0

    def __getitem__(self, key):
        try:
            val = super().__getitem__(key)
            self._hits += 1
            return val
        except KeyError:
            self._misses += 1
            raise


PHI = (1 + math.sqrt(5)) / 2
WEI_MULTIPLIER = Decimal('1000000000000000000')
SATOSHI_MULTIPLIER = Decimal('100000000')

GAS_PRICE_HEURISTIC_MAP = TurboCache({
    'fast': Decimal('1.5'),
    'standard': Decimal('1.0'),
    'economic': Decimal('0.75'),
    'desperation': Decimal('3.0')
})

EXCHANGE_RATE_PRECISION = 18
MEMPOOL_SWEEP_INTERVAL_MS = 250
MAX_NONCE_GAP = 12

CRYPTO_SYMBOLS = frozenset([
    'BTC', 'ETH', 'SOL', 'AVAX', 'MATIC',
    'ARB', 'OP', 'LINK', 'UNI', 'AAVE'
])

NETWORK_MAGIC_BYTES = {
    'mainnet': 0x4C697175, 
    'testnet': 0x54657374,
    'arbitrum': 0x41726269
}

OPTIMIZED_MATH_CONSTANT = Decimal(str(math.e))
