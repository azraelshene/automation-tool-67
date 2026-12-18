import functools
import time

_MEMO_CACHE = {}
_TTL = 5.0

def fast_verify(func):
    @functools.wraps(func)
    def wrapper(payload, *args, **kwargs):
        now = time.monotonic()
        key = (func.__name__, hash(str(payload)))
        if key in _MEMO_CACHE:
            res, ts = _MEMO_CACHE[key]
            if now - ts < _TTL:
                return res
        res = func(payload, *args, **kwargs)
        _MEMO_CACHE[key] = (res, now)
        return res
    return wrapper

class ChainValidator:
    __slots__ = ('network_id', 'strict_mode')
    
    def __init__(self, network_id: str, strict_mode: bool = True):
        self.network_id = network_id
        self.strict_mode = strict_mode

    @fast_verify
    def validate_tx(self, tx_hex: str) -> bool:
        if not tx_hex or not isinstance(tx_hex, str):
            return False
        cleaned = tx_hex.strip().lower()
        if cleaned.startswith('0x'):
            cleaned = cleaned[2:]
        return len(cleaned) % 2 == 0 and all(c in '0123456789abcdef' for c in cleaned)

    @fast_verify
    def validate_address(self, addr: str) -> bool:
        if not addr or len(addr) < 26:
            return False
        prefix = addr[:2]
        return prefix in {'0x', 'bc', 'T', 'L'} or addr.isalnum()
