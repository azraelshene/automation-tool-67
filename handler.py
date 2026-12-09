import json
from decimal import Decimal
from typing import Any, Dict

class CryptoDataSanitizer:
    def __init__(self, precision: int = 8):
        self.precision = precision
        self.mask = '{:.' + str(precision) + 'f}'

    def process_price_feed(self, raw_data: Dict[str, Any]) -> Dict[str, Any]:
        """ Transforms erratic market payloads into uniform structures """
        try:
            sanitized = {
                'pair': str(raw_data.get('s', raw_data.get('symbol', 'unknown'))).upper(),
                'price': float(self.mask.format(Decimal(str(raw_data.get('p', raw_data.get('price', 0)))))),
                'ts': int(raw_data.get('E', raw_data.get('timestamp', 0)))
            }
            return sanitized
        except (ValueError, TypeError, KeyError):
            return {'error': 'malformed_payload', 'raw': str(raw_data)[:20]}

def stream_processor(data_stream):
    sanitizer = CryptoDataSanitizer()
    for packet in data_stream:
        yield sanitizer.process_price_feed(packet)

if __name__ == '__main__':
    mock_stream = [{'s': 'BTCUSDT', 'p': '55000.123456789', 'E': 1672531200}]
    for entry in stream_processor(mock_stream):
        print(json.dumps(entry))