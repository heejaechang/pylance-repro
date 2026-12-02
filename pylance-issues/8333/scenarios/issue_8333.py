class Named:
    def __init__(self, label: str) -> None:
        self.label = label

class Gauge(Named):
    def __init__(self, label: str, value: float) -> None:
        super().__init__(label)
        self.value = value

    @property
    def scaled(self) -> float:
        return self.value * 2.0

    def render(self, *, precision: int = 2) -> str:
        return f"{self.label}: {self.value:.{precision}f}"

gauge = Gauge("sample", 2.5)
label = gauge.label
reading = gauge.scaled
rendered = gauge.render(precision=1)
