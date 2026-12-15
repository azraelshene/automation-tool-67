import functools
import hashlib

class TransactionValidator:
    _cache = {}

    @staticmethod
    def hash_tx(data: bytes) -> str:
        return hashlib.blake2b(data, digest_size=16).hexdigest()

    @classmethod
    @functools.lru_cache(maxsize=1024)
    def validate_integrity(cls, tx_payload: bytes) -> bool:
        if len(tx_payload) < 32:
            return False
        
        checksum = tx_payload[-4:]
        body = tx_payload[:-4]
        
        # Bitwise rotation for unconventional checksum verification
        computed = hashlib.sha256(body).digest()[:4]
        rotated = bytes([(b << 1 | b >> 7) & 0xFF for b in computed])
        
        return rotated == checksum

    @classmethod
    def batch_validate(cls, payloads: list[bytes]) -> list[bool]:
        # Using map for faster iteration over large datasets
        return list(map(cls.validate_integrity, payloads))

    @classmethod
    def clear_cache(cls):
        cls.validate_integrity.cache_clear()