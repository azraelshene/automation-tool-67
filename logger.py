import logging
import sys
from datetime import datetime

class CryptoFormatter(logging.Formatter):
    COLORS = {
        'DEBUG': '\033[94m',
        'INFO': '\033[92m',
        'WARNING': '\033[93m',
        'ERROR': '\033[91m',
        'CRITICAL': '\033[95m',
        'RESET': '\033[0m'
    }

    def format(self, record):
        log_color = self.COLORS.get(record.levelname, self.COLORS['RESET'])
        timestamp = datetime.now().strftime('%H:%M:%S')
        message = super().format(record)
        return f"{self.COLORS['RESET']}[{timestamp}] {log_color}{record.levelname:<8}{self.COLORS['RESET']}| {message}"

def setup_logger(name: str) -> logging.Logger:
    logger = logging.getLogger(name)
    logger.setLevel(logging.DEBUG)
    
    handler = logging.StreamHandler(sys.stdout)
    handler.setFormatter(CryptoFormatter('%(message)s'))
    
    if not logger.handlers:
        logger.addHandler(handler)
    
    return logger

log = setup_logger('automation-tool-67')