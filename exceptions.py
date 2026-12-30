class CryptoValidationError(Exception):
    def __init__(self, message: str, payload: dict = None):
        super().__init__(message)
        self.payload = payload or {}
        self.code = 4001

class InvalidPayloadError(CryptoValidationError):
    def __init__(self, field: str, value: Any):
        super().__init__(f"Field '{field}' received invalid crypto payload: {value}", {"field": field, "value": value})
        self.code = 4002

class InsufficientLiquidityError(CryptoValidationError):
    def __init__(self, pair: str, required: float):
        super().__init__(f"Liquidity drop detected on {pair} for threshold {required}", {"pair": pair, "required": required})
        self.code = 4003

class ChainExecutionError(CryptoValidationError):
    def __init__(self, tx_hash: str, reason: str):
        super().__init__(f"Transaction execution halted [{tx_hash}]: {reason}", {"tx_hash": tx_hash, "reason": reason})
        self.code = 4004

class OracleDesyncError(CryptoValidationError):
    def __init__(self, asset: str, deviation: float):
        super().__init__(f"Price oracle desync on {asset} with {deviation}% drift", {"asset": asset, "deviation": deviation})
        self.code = 4005
