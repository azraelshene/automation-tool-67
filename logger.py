import logging
from logging.handlers import RotatingFileHandler
from pathlib import Path
import sys

class CryptoLogger:
    def __init__(self, name='automation-tool-67', log_file='crypto_ops.log'):
        self.logger = logging.getLogger(name)
        self.logger.setLevel(logging.DEBUG)
        
        log_path = Path(__file__).parent / 'logs' / log_file
        log_path.parent.mkdir(exist_ok=True)
        
        formatter = logging.Formatter(
            '%(asctime)s | %(levelname)s | %(name)s | %(message)s',
            datefmt='%Y-%m-%d %H:%M:%S'
        )

        # Rotates at 5MB, keeps 3 backups
        file_handler = RotatingFileHandler(
            log_path, maxBytes=5*1024*1024, backupCount=3
        )
        file_handler.setFormatter(formatter)
        
        console_handler = logging.StreamHandler(sys.stdout)
        console_handler.setFormatter(formatter)

        self.logger.addHandler(file_handler)
        self.logger.addHandler(console_handler)

    def get_logger(self):
        return self.logger

def setup_crypto_logger():
    return CryptoLogger().get_logger()