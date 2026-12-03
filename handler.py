import hashlib
import hmac
import time
from typing import Any, Dict

class CryptoDataSanitizer:
    def __init__(self, secret: str):
        self._secret = secret.encode('utf-8')

    def sign_payload(self, data: Dict[str, Any]) -> str:
        """
        creates a deterministic signature of payload dictionary
        keys are sorted to ensure consistency across network nodes
        """
        payload_string = "&".join([f"{k}={data[k]}" for k in sorted(data.keys())])
        return hmac.new(self._secret, payload_string.encode(), hashlib.sha256).hexdigest()

    def transform_stream(self, raw_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        injects cryptographic metadata into the pipeline flow
        """
        processed = {k: float(v) if isinstance(v, (int, float)) else str(v) for k, v in raw_data.items()}
        processed['timestamp'] = int(time.time() * 1000)
        processed['signature'] = self.sign_payload(processed)
        return processed

    @staticmethod
    def verify_integrity(data: Dict[str, Any], secret: str) -> bool:
        signature = data.pop('signature', None)
        if not signature:
            return False
        verifier = CryptoDataSanitizer(secret)
        return hmac.compare_digest(signature, verifier.sign_payload(data))

def process_market_tick(raw_tick: Dict[str, Any], key: str) -> Dict[str, Any]:
    handler = CryptoDataSanitizer(key)
    return handler.transform_stream(raw_tick)