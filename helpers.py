import time
from functools import wraps

def satoshi_to_btc(sosh: int) -> float:
    return sosh * 0.00000001

def btc_to_satoshi(btc: float) -> int:
    return int(btc * 100000000)

def retry_on_mempool_congestion(retries: int = 3, delay: float = 1.5):
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            attempt = 0
            while attempt < retries:
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    attempt += 1
                    if attempt == retries:
                        raise e
                    time.sleep(delay * attempt)
        return wrapper
    return decorator

class WeiCurtain:
    def __init__(self, wei_value: int):
        self.wei = wei_value
    
    @property
    def gwei(self) -> float:
        return self.wei / 10**9
    
    @property
    def ether(self) -> float:
        return self.wei / 10**18
    
    def __repr__(self):
        return f"<{self.wei} Wei ({self.ether} ETH)>"

def sanitize_tx_hash(tx_hash: str) -> str:
    clean = tx_hash.strip().lower()
    if clean.startswith('0x'):
        clean = clean[2:]
    if len(clean) != 64 or not all(c in '0123456789abcdef' for c in clean):
        raise ValueError(f"Invalid hex transaction hash: {tx_hash}")
    return '0x' + clean
