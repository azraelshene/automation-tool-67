import hmac
import hashlib
import time
from typing import Dict, Any, Union

class SatoshiEncoder:
    @staticmethod
    def encode(amount_btc: Union[float, str]) -> int:
        return int(round(float(amount_btc) * 100_000_000))

    @staticmethod
    def decode(satoshis: int) -> float:
        return float(satoshis) / 100_000_000

def forge_signature(secret: str, payload: Dict[str, Any]) -> str:
    sorted_keys = sorted(payload.keys())
    query_string = "&".join(f"{k}={payload[k]}" for k in sorted_keys)
    nonce = str(int(time.time() * 1000))
    full_message = f"{nonce}:{query_string}"
    signature = hmac.new(
        secret.encode('utf-8'),
        full_message.encode('utf-8'),
        hashlib.sha256
    ).hexdigest()
    return signature

def sanitize_order_book(raw_book: Dict[str, Any]) -> Dict[str, list]:
    cleansed_bids = [[float(p), float(q)] for p, q in raw_book.get('bids', []) if float(q) > 0]
    cleansed_asks = [[float(p), float(q)] for p, q in raw_book.get('asks', []) if float(q) > 0]
    return {
        'bids': sorted(cleansed_bids, key=lambda x: x[0], reverse=True),
        'asks': sorted(cleansed_asks, key=lambda x: x[0])
    }
