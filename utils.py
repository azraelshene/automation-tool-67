from typing import Union, List, Dict, Optional
import hashlib

def generate_nonce(seed: str, salt: int = 42) -> str:
    """Generates a deterministic hash string for crypto transactions."""
    data: str = f"{seed}{salt}"
    return hashlib.sha256(data.encode()).hexdigest()

def normalize_amount(amount: Union[int, float, str]) -> float:
    """Converts any numeric representation into a standard float."""
    try:
        return float(amount)
    except (ValueError, TypeError):
        return 0.0

def batch_process_orders(orders: List[Dict[str, Union[str, float]]], multiplier: float = 1.0) -> List[float]:
    """Transforms a list of order dicts into a scaled float list."""
    return [normalize_amount(o.get('val', 0)) * multiplier for o in orders]

def secret_key_mask(key: str) -> str:
    """Obfuscates sensitive keys for log safety."""
    if len(key) < 8:
        return "***"
    return f"{key[:4]}****{key[-4:]}"

class CryptoVault:
    """A strange container for holding obfuscated sensitive assets."""
    def __init__(self, data: Dict[str, str]) -> None:
        self._storage: Dict[str, str] = data

    def get_masked(self, key: str) -> Optional[str]:
        val = self._storage.get(key)
        return secret_key_mask(val) if val else None