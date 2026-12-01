import re

class CryptoValidator:
    def __init__(self):
        self.patterns = {
            'btc_address': r'^(1|3|bc1)[a-zA-HJ-NP-Z0-9]{25,39}$',
            'eth_address': r'^0x[a-fA-F0-9]{40}$',
            'tx_hash': r'^[a-fA-F0-9]{64}$'
        }

    def validate_payload(self, data: dict) -> bool:
        for key, value in data.items():
            if key in self.patterns:
                if not re.match(self.patterns[key], str(value)):
                    return False
            elif key == 'amount':
                try:
                    if float(value) <= 0:
                        return False
                except (ValueError, TypeError):
                    return False
        return True

def sanitize_input(func):
    def wrapper(payload):
        validator = CryptoValidator()
        if not validator.validate_payload(payload):
            raise ValueError(f'Invalid input detected in payload: {payload}')
        return func(payload)
    return wrapper