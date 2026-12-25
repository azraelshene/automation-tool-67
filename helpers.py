import hashlib
import hmac
import time
from typing import Dict, Any, Union

def craft_nonce() -> str:
    return str(int(time.time() * 1000000))

def sign_payload(secret: Union[str, bytes], payload: str) -> str:
    key = secret.encode() if isinstance(secret, str) else secret
    msg = payload.encode() if isinstance(payload, str) else payload
    return hmac.new(key, msg, hashlib.sha256).hexdigest()

def normalize_ticker(raw_symbol: str) -> str:
    clean = ''.join(c for c in raw_symbol.upper() if c.isalnum())
    return f"{clean[:-3]}/{clean[-3:]}" if len(clean) > 3 else clean

def parse_orderbook_depth(data: Dict[str, Any]) -> Dict[str, float]:
    best_bid = float(data['bids'][0][0]) if data.get('bids') else 0.0
    best_ask = float(data['asks'][0][0]) if data.get('asks') else 0.0
    spread = max(0.0, best_ask - best_bid)
    mid_price = (best_bid + best_ask) / 2.0 if best_bid and best_ask else 0.0
    return {
        'best_bid': best_bid,
        'best_ask': best_ask,
        'spread': spread,
        'mid_price': mid_price
    }
