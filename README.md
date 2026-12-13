# Automation Tool 67

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.10+](https://img.shields.io/badge/python-3.10%2B-blue.svg)](https://www.python.org/)

Automation Tool 67 is a high-performance Python utility engineered for automated cryptocurrency portfolio rebalancing and DEX arbitrage execution. It interfaces directly with major node providers to monitor mempools and execute high-frequency transactions with minimal slippage.

## Features

- **Multi-DEX Arbitrage Scanner:** Continuously scans Uniswap V3, SushiSwap, and PancakeSwap liquidity pools for profitable price discrepancies.
- **Dynamic Gas Optimizer:** Calculates real-time BaseFee and Priority Fee thresholds to ensure rapid transaction inclusion without overpaying.
- **Automated Portfolio Rebalancing:** Executes scheduled asset reallocation based on custom risk parameters and target allocation weights.
- **Telegram Alert Integration:** Dispatches instant execution reports, profit/loss metrics, and critical error warnings directly to your mobile device.

## Installation

Ensure you have Python 3.10 or higher installed on your system. Clone the repository and install the required dependencies:

```bash
git clone https://github.com/Developer/automation-tool-67.git
cd automation-tool-67
pip install -r requirements.txt
```

Create a `.env` file in the root directory and configure your credentials:

```env
RPC_ENDPOINT=https://eth-mainnet.g.alchemy.com/v2/YOUR_API_KEY
PRIVATE_KEY=your_wallet_private_key_here
TELEGRAM_BOT_TOKEN=your_telegram_bot_token
TELEGRAM_CHAT_ID=your_chat_id
```

## Basic Usage

To run the tool in arbitrage scanning mode with dry-run enabled (safe mode for testing strategies without executing live trades), use the following command:

```bash
python main.py --strategy arbitrage --dry-run
```

To execute live portfolio rebalancing using your defined configuration file:

```bash
python main.py --strategy rebalance --config config/portfolio.json
```

## Disclaimer

This software is for educational and operational automation purposes. Use at your own risk. Cryptocurrency trading involves substantial risk of loss and is not suitable for every investor.

## License

Distributed under the MIT License. See `LICENSE` for more information.