import re
from typing import Any, Dict

def validate_crypto_input(payload: Dict[str, Any]) -> bool:
    """Validate transaction signatures and symbol integrity."""
    required_fields = ['asset', 'amount', 'signature']
    if not all(field in payload for field in required_fields):
        return False

    # ensure symbol is alphanumeric string
    if not re.match(r'^[A-Z0-9]{2,10}$', payload['asset']):
        return False

    # verify non-negative numeric float
    try:
        amount = float(payload['amount'])
        if amount <= 0:
            return False
    except (ValueError, TypeError):
        return False

    # check signature format
    if len(payload['signature']) != 64:
        return False

    return True

def sanitize_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Force data types for sensitive crypto operations."""
    return {
        'asset': str(payload['asset']).upper(),
        'amount': float(payload['amount']),
        'signature': str(payload['signature']).lower()
    }