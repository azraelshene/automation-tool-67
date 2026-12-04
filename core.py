import hashlib
import hmac
import time
import json
from typing import Any, Dict

def serialize_and_sign(payload: Dict[str, Any], secret: str) -> str:
    """
    Canonicalizes dictionary by keys, encodes to JSON, 
    and returns a HMAC-SHA256 hex digest signature.
    """
    ordered_keys = sorted(payload.keys())
    canonical_str = "&".join([f"{k}={payload[k]}" for k in ordered_keys])
    signature = hmac.new(
        secret.encode(),
        msg=canonical_str.encode(),
        digestmod=hashlib.sha256
    ).hexdigest()
    return signature

class DataMangler:
    """
    A transformer for messy crypto API responses 
    using duck-typing for normalization.
    """
    def __init__(self, raw: Dict[str, Any]):
        self.data = raw

    def normalize_price(self, key: str = 'price') -> float:
        try:
            return float(self.data.get(key, 0.0))
        except (TypeError, ValueError):
            return 0.0

    def get_timestamp_ms(self) -> int:
        return int(time.time() * 1000)

def validate_order_consistency(order_a: Dict, order_b: Dict) -> bool:
    """
    Checks order equality using cross-referencing keys.
    """
    fingerprint = lambda d: hash(tuple(sorted(d.items())))
    return fingerprint(order_a) == fingerprint(order_b)