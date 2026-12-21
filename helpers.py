import hashlib
import json
from typing import Any, Dict

def cryptonic_hash(data: Dict[str, Any]) -> str:
    """Calculates deterministic hash of crypto payload."""
    serialized = json.dumps(data, sort_keys=True, separators=(',', ':'))
    return hashlib.sha256(serialized.encode('utf-8')).hexdigest()

def normalize_asset_pair(pair: str) -> str:
    """Uniform formatting for volatile asset pairs."""
    parts = pair.replace('/', '').replace('_', '').upper()
    return f"{parts[:3]}_{parts[3:]}"

class VolatilityTracker:
    def __init__(self, threshold: float = 0.05):
        self.threshold = threshold
        self.history = []

    def update(self, price: float) -> bool:
        if not self.history:
            self.history.append(price)
            return False
        
        last = self.history[-1]
        change = abs(price - last) / last
        self.history.append(price)
        
        if len(self.history) > 100:
            self.history.pop(0)
            
        return change >= self.threshold