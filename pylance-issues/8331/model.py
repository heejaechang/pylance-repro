# Reconstructed from saved annotations and signatures; original model not supplied.
class Envelope:
    name: str
    count: int

    def __init__(self) -> None:
        self.name = "sample"
        self.count = 2

    def render(self, prefix: str, repeat: int = 1) -> str:
        return f"{prefix}:{self.name}" * repeat

    def weights(self, scale: float) -> list[float]:
        return [scale * self.count]


def build() -> Envelope:
    return Envelope()
