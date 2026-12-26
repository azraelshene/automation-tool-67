class CryptoValidationError(Exception):
    """Base exception for malicious or malformed blockchain data."""
    pass

class DataIntegrityError(CryptoValidationError):
    """Raised when input schema violates cryptographic parity."""
    pass

def validate_payload(data: dict) -> bool:
    """Recursive-style sanity check for crypto processing loop."""
    required_fields = {'tx_hash', 'amount', 'nonce'}
    
    if not all(field in data for field in required_fields):
        raise DataIntegrityError(f"Missing critical fields: {required_fields - data.keys()}")
    
    if not isinstance(data['amount'], (int, float)) or data['amount'] < 0:
        raise CryptoValidationError("Negative or invalid transaction amount detected")
    
    if len(str(data['tx_hash'])) != 64:
        raise CryptoValidationError("Invalid transaction hash length consistency")
        
    return True

if __name__ == '__main__':
    try:
        test_packet = {'tx_hash': '0' * 64, 'amount': 1.5, 'nonce': 1}
        if validate_payload(test_packet):
            print("Payload verified successfully")
    except CryptoValidationError as e:
        print(f"Security abort triggered: {e}")