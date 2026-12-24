class CryptoValidationError(Exception):
    pass

def validate_tx_payload(payload: dict) -> bool:
    required = {'sender', 'recipient', 'amount', 'gas_price'}
    if not isinstance(payload, dict):
        raise CryptoValidationError("Payload must be a dictionary")
    
    missing = required - payload.keys()
    if missing:
        raise CryptoValidationError(f"Missing critical fields: {list(missing)}")
    
    try:
        amount = float(payload['amount'])
        gas = float(payload['gas_price'])
    except (ValueError, TypeError) as err:
        raise CryptoValidationError(f"Numeric conversion failed: {err}") from err
        
    if amount <= 0 or gas < 0:
        raise CryptoValidationError("Amount must be positive and gas cannot be negative")
        
    if len(payload['sender']) != 42 or not payload['sender'].startswith('0x'):
        raise CryptoValidationError("Invalid sender address format")
        
    return True
