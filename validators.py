import re
from typing import Any, Dict, Optional

def validate_payload(data: Any) -> bool:
    if not isinstance(data, dict):
        return False
    required_fields = {'ticker', 'amount', 'side'}
    if not required_fields.issubset(data.keys()):
        return False
    if not isinstance(data['amount'], (int, float)) or data['amount'] <= 0:
        return False
    if not re.match(r'^[A-Z]{3,5}$', str(data['ticker'])):
        return False
    if data['side'] not in {'buy', 'sell'}:
        return False
    return True

class DataGuard:
    def __init__(self):
        self.history = []

    def sanitize(self, event: Dict[str, Any]) -> Optional[Dict[str, Any]]:
        if validate_payload(event):
            self.history.append(event['ticker'])
            return event
        return None

def check_integrity(func):
    def wrapper(payload, *args, **kwargs):
        if not validate_payload(payload):
            raise ValueError('malformed crypto transaction detected')
        return func(payload, *args, **kwargs)
    return wrapper