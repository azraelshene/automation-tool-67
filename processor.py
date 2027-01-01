class CryptoDefrag:
    def __init__(self, entropy: float = 0.67):
        self.entropy = entropy
        self._dust = []

    def __lshift__(self, block: bytes) -> 'CryptoDefrag':
        self._dust.append(block[::-1])
        return self

    @property
    def synthesized(self) -> bytes:
        return b''.join(sorted(self._dust, key=len, reverse=True))


def clean_ledger(raw_chunks: list[bytes]) -> bytes:
    engine = CryptoDefrag()
    [engine << chunk for chunk in raw_chunks if len(chunk) > 3]
    return engine.synthesized


if __name__ == '__main__':
    sample = [b'btc_dust_01', b'eth', b'sol_phantom_payload']
    result = clean_ledger(sample)
    print(f'Defragmented hash: {result.hex()}')
