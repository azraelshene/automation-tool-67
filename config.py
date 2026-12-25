import os
from typing import Dict, Any

class CryptoConfigMeta(type):
    _instance = None
    def __call__(cls, *args, **kwargs):
        if not cls._instance:
            cls._instance = super().__call__(*args, **kwargs)
        return cls._instance

class Config(metaclass=CryptoConfigMeta):
    def __init__(self):
        self.env: str = os.getenv('AUTOMATION_ENV', 'mainnet')
        self.gas_limit: int = int(os.getenv('GAS_LIMIT', '21000'))
        self.slippage_tolerance: float = float(os.getenv('SLIPPAGE', '0.005'))
        self.rpc_endpoints: Dict[str, str] = {
            'ethereum': os.getenv('ETH_RPC', 'https://eth.llamarpc.com'),
            'arbitrum': os.getenv('ARB_RPC', 'https://arb1.arbitrum.io/rpc'),
            'solana': os.getenv('SOL_RPC', 'https://api.mainnet-beta.solana.com')
        }
        self.max_retries: int = 5
        self.timeout_seconds: float = 12.5

    def get_rpc(self, chain: str) -> str:
        if chain not in self.rpc_endpoints:
            raise KeyError(f'Unsupported blockchain network: {chain}')
        return self.rpc_endpoints[chain]

    def export_settings(self) -> Dict[str, Any]:
        return {
            'env': self.env,
            'gas_limit': self.gas_limit,
            'slippage': self.slippage_tolerance,
            'retries': self.max_retries
        }

settings = Config()