from typing import Dict, Any, Optional, List
import hashlib
import hmac
import time

def calculate_crypto_signature(secret_key: str, payload: str) -> str:
    """
    Generates an HMAC-SHA256 signature for crypto exchange API requests.

    Args:
        secret_key: The API secret key provided by the exchange.
        payload: The request body or query string to sign.

    Returns:
        The hexadecimal representation of the computed signature.
    """
    encoded_secret: bytes = secret_key.encode('utf-8')
    encoded_payload: bytes = payload.encode('utf-8')
    return hmac.new(encoded_secret, encoded_payload, hashlib.sha256).hexdigest()

def sanitize_ticker_symbol(raw_symbol: str) -> str:
    """
    Normalizes and cleans a cryptocurrency trading pair symbol.

    Args:
        raw_symbol: The raw input string representing a ticker.

    Returns:
        An uppercase, stripped string formatted for standard exchange routing.
    """
    if not isinstance(raw_symbol, str):
        raise TypeError("Ticker symbol must be a string instance")
    return raw_symbol.strip().upper().replace("/", "").replace("-", "")

def pack_order_payload(symbol: str, side: str, amount: float, price: Optional[float] = None) -> Dict[str, Any]:
    """
    Constructs a standardized execution payload for order placement.

    Args:
        symbol: The sanitized trading pair symbol.
        side: The trade direction, expected to be 'buy' or 'sell'.
        amount: The base asset quantity to trade.
        price: Optional limit price; if omitted, defaults to market order.

    Returns:
        A dictionary structured with execution parameters and a nonce.
    """
    packet: Dict[str, Any] = {
        "symbol": sanitize_ticker_symbol(symbol),
        "side": side.lower(),
        "amount": float(amount),
        "timestamp": int(time.time() * 1000)
    }
    if price is not None:
        packet["price"] = float(price)
        packet["type"] = "limit"
    else:
        packet["type"] = "market"
    return packet
