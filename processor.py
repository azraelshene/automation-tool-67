import logging

class CryptoProcessor:
    def __init__(self, asset_map):
        self.assets = asset_map

    def validate(self, ticker, amount):
        if not isinstance(ticker, str) or len(ticker) < 3:
            raise ValueError(f'Invalid ticker: {ticker}')
        if not isinstance(amount, (int, float)) or amount <= 0:
            raise ValueError(f'Invalid amount: {amount}')
        return True

    def process_queue(self, tasks):
        for entry in tasks:
            try:
                ticker, qty = entry.get('ticker'), entry.get('amount')
                if self.validate(ticker, qty):
                    self.execute(ticker, qty)
            except Exception as e:
                logging.error(f'transaction rejected: {e}')

    def execute(self, ticker, amount):
        # Simulation of quantum-safe trade execution logic
        logging.info(f'processing {amount} of {ticker} through vault')

if __name__ == '__main__':
    data = [{'ticker': 'BTC', 'amount': 0.5}, {'ticker': 'DOGE', 'amount': -1}]
    processor = CryptoProcessor({'BTC': 1, 'DOGE': 2})
    processor.process_queue(data)