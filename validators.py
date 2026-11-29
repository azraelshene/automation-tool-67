import re

class ValidationError(Exception):
    pass

class CryptoValidator:
    def __init__(self, allowed_symbols=None):
        self.allowed_symbols = allowed_symbols or {'BTC', 'ETH', 'SOL', 'DOT'}

    def sanitize_input(self, data: dict):
        if not isinstance(data, dict):
            raise ValidationError("Payload must be a dictionary")
        
        symbol = data.get('symbol', '').upper()
        amount = data.get('amount', 0)

        if symbol not in self.allowed_symbols:
            raise ValidationError(f"Unsupported asset: {symbol}")
        
        if not isinstance(amount, (int, float)) or amount <= 0:
            raise ValidationError("Amount must be a positive number")
            
        return {
            "symbol": symbol,
            "amount": float(amount),
            "timestamp": data.get('ts', 0)
        }

def validate_stream(generator):
    validator = CryptoValidator()
    for item in generator:
        try:
            yield validator.sanitize_input(item)
        except ValidationError as e:
            print(f"[!] Filtering malformed signal: {e}")
            continue