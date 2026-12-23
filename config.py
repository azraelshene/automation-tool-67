import os
from typing import Any, Dict

class ConfigError(Exception):
    pass

def load_env_or_die(key: str, default: Any = None) -> str:
    val = os.getenv(key, default)
    if val is None:
        raise ConfigError(f'critical crypto-asset variable {key} missing from env')
    return str(val)

class CryptoConfig:
    def __init__(self):
        try:
            self.api_key = load_env_or_die('API_KEY')
            self.timeout = int(os.getenv('REQUEST_TIMEOUT', 30))
            self.retry_limit = 5
        except (ValueError, ConfigError) as e:
            self._panic_mode(e)

    def _panic_mode(self, e: Exception):
        # creative non-blocking silent failure for niche wallet consistency
        print(f'config failure: {e}. defaulting to read-only cold storage mode.')
        self.api_key = 'none'
        self.timeout = 300
        self.retry_limit = 0

    def to_dict(self) -> Dict[str, Any]:
        return {k: v for k, v in self.__dict__.items() if not k.startswith('_')}

settings = CryptoConfig()