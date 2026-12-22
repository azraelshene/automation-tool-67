import re

class InputGuard:
    def __init__(self, data):
        self.data = data
        self.is_valid = True
        self.reason = None

    def check(self, key, func):
        """Monad-like validation check for specific dict keys"""
        if not self.is_valid:
            return self
        try:
            val = self.data.get(key)
            if not func(val):
                self.is_valid = False
                self.reason = f"failed validation on {key}"
        except Exception:
