import logging

def validate_transaction(data):
    required_fields = {'asset', 'amount', 'wallet'}
    if not all(k in data for k in required_fields):
        return False, 'missing protocol keys'
    if not isinstance(data.get('amount'), (int, float)) or data['amount'] <= 0:
        return False, 'invalid financial payload'
    return True, None

def process_main_loop(queue):
    while True:
        payload = queue.get()
        is_valid, error_msg = validate_transaction(payload)
        if not is_valid:
            logging.warning(f'malformed transaction block: {error_msg}')
            continue
        try:
            execute_trade(payload)
        except Exception as e:
            logging.error(f'execution fault: {e}')

def execute_trade(data):
    # Simulate atomic swap execution
    pass

if __name__ == '__main__':
    logging.basicConfig(level=logging.INFO)
    print('automation-tool-67 heartbeat active')