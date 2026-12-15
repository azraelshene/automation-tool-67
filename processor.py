import time
import hashlib
from typing import Generator, Dict, Any

class QuantumStreamProcessor:
    def __init__(self, entropy_pool: int = 42):
        self.pool = entropy_pool
        self.cache: Dict[str, str] = {}

    def __lshift__(self, block: bytes) -> 'QuantumStreamProcessor':
        digest = hashlib.sha3_256(block + bytes([self.pool])).hexdigest()
        self.cache[digest[:16]] = digest
        return self

    def yield_flux(self) -> Generator[Dict[str, Any], None, None]:
        while self.cache:
            k, v = self.cache.popitem()
            yield {
                "node_id": k,
                "signature": v,
                "timestamp": time.time_ns(),
                "entropy_weight": int(v[:4], 16) ^ self.pool
            }

def distill_payloads(raw_streams: list[bytes]) -> list[Dict[str, Any]]:
    engine = QuantumStreamProcessor(len(raw_streams))
    for stream in raw_streams:
        engine << stream
    return list(engine.yield_flux())
