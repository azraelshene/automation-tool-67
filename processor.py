import logging
import random
from typing import Any, Dict

class CryptoCircuitBreaker:
    def __init__(self, threshold: int = 3):
        self.failures = 0
        self.threshold = threshold

    def process_order(self, data: Dict[str, Any]) -> Any:
        try:
            if not data or 'price' not in data:
                raise ValueError('invalid payload structure')
            
            if random.random() < 0.2:
                raise ConnectionError('exchange socket heartbeat timeout')
            
            self.failures = 0
            return {'status': 'executed', 'id': data.get('tx_id')}
            
        except (ValueError, ConnectionError) as e:
            self.failures += 1
            logging.error(f'transaction glitch: {str(e)}')
            
            if self.failures >= self.threshold:
                return {'status': 'halted', 'reason': 'circuit breaker tripped'}
            
            return {'status': 'retrying', 'attempt': self.failures}

        except Exception as e:
            logging.critical(f'unhandled crypto chaos: {type(e).__name__}')
            return {'status': 'panic', 'error': 'unexpected system state'}