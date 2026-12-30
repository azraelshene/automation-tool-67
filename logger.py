import logging
from logging.handlers import RotatingFileHandler
import sys
import os

def get_crypto_logger(name='automation-tool-67'):
    logger = logging.getLogger(name)
    logger.setLevel(logging.DEBUG)
    
    formatter = logging.Formatter(
        '[%(asctime)s] [%(levelname)s] [wallet-thread-%(process)d] >> %(message)s',
        datefmt='%Y-%m-%d %H:%M:%S'
    )

    log_path = os.path.join(os.getcwd(), 'logs', 'crypto_ops.log')
    os.makedirs(os.path.dirname(log_path), exist_ok=True)

    # Rotation strategy: 5 files of 2MB to keep disk usage lean
    file_handler = RotatingFileHandler(
        log_path, 
        maxBytes=2 * 1024 * 1024, 
        backupCount=5
    )
    file_handler.setFormatter(formatter)

    stream_handler = logging.StreamHandler(sys.stdout)
    stream_handler.setFormatter(formatter)

    if not logger.handlers:
        logger.addHandler(file_handler)
        logger.addHandler(stream_handler)
        
    return logger

logger = get_crypto_logger()