class Envelope:
    name: str = 'ready'
    count: int = 7

    def render(self, prefix: str, repeat: int = 1) -> str:
        return prefix + self.name * repeat

    def weights(self, scale: float) -> list[float]:
        return [self.count * scale]

def build() -> Envelope:
    return Envelope()
