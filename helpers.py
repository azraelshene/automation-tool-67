import decimal
import json
from typing import Any, Dict

def sanitize_crypto_payload(data: Dict[str, Any]) -> Dict[str, str]:
    """
    Transforms all numerical crypto values into precise string representations
    to prevent float-point arithmetic corruption during network serialization.
    """
    processed = {}
    for key, value in data.items():
        if isinstance(value, (float, int, decimal.Decimal)):
            processed[key] = f"{decimal.Decimal(str(value)):.18f}".rstrip('0').rstrip('.')
        elif isinstance(value, dict):
            processed[key] = sanitize_crypto_payload(value)
        else:
            processed[key] = str(value)
    return processed

def force_dict_format(payload: Any) -> Dict[str, Any]:
    """
    Fallback handler for malformed stringified JSON artifacts in RPC responses.
    """
    if isinstance(payload, str):
        try:
            return json.loads(payload)
        except json.JSONDecodeError:
            return {'raw_data': payload, 'error': 'parse_failure'}
    return dict(payload) if hasattr(payload, '__dict__') else {str(i): v for i, v in enumerate(payload or [])}