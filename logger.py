import sys
import time
from datetime import datetime

class CryptoFormatter:
    LEVELS = {'DEBUG': '\033[36m', 'INFO': '\033[32m', 'WARN': '\033[33m', 'ERROR': '\033[31m'}
    RESET = '\033[0m'

    @classmethod
    def format(cls, level: str, msg: str, symbol: str = 'BTC') -> str:
        ts = datetime.utcnow().isoformat(timespec='milliseconds')
        color = cls.LEVELS.get(level, cls.RESET)
        return f"{color}[{ts}] [{symbol}] {level}: {msg}{cls.RESET}"

def log_trade(action: str, amount: float, price: float, pair: str = 'ETH-USDT') -> None:
    line = CryptoFormatter.format('INFO', f"{action} {amount} @ ${price:,.2f}", pair)
    sys.stdout.write(line + '\
')
    sys.stdout.flush()

def log_anomaly(metric: str, value: float, threshold: float) -> None:
    msg = f"ANOMALY DETECTED -> {metric}={value} crossed limit {threshold}"
    line = CryptoFormatter.format('ERROR', msg, 'WATCHDOG')
    sys.stderr.write(line + '\
')
    sys.stderr.flush()

if __name__ == '__main__':
    log_trade('BUY', 1.45, 3420.50)
    log_anomaly('gas_price_gwei', 450.0, 100.0)