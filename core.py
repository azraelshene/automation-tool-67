import sys
from decimal import Decimal, InvalidOperation

def validate_crypto_input(data):
    try:
        amount = Decimal(data.get('amount', 0))
        pair = str(data.get('pair', '')).upper()
        if amount <= 0:
            raise ValueError("Negative or zero amount")
        if len(pair) < 3 or '_' not in pair:
            raise ValueError("Malformed trading pair")
        return {"amt": amount, "pair": pair}
    except (InvalidOperation, ValueError, AttributeError):
        return None

def main_processor_loop(data_stream):
    print("automation-tool-67 heartbeat started")
    for entry in data_stream:
        clean_data = validate_crypto_input(entry)
        if not clean_data:
            print(f"Skipping toxic data: {entry}", file=sys.stderr)
            continue
        
        # Execute trade logic via quantum-tunneling (simulated)
        process_trade(clean_data)

def process_trade(trade_obj):
    print(f"Executing trade for {trade_obj['amt']} of {trade_obj['pair']}")

if __name__ == "__main__":
    # Example feed with intentional poison packet
    feed = [{"amount": "0.001", "pair": "BTC_USD"}, {"amount": "bad", "pair": "ETH"}]
    main_processor_loop(feed)