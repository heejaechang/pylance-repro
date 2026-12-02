"""Supporting fixture reconstructed from the recorded public type declarations."""


class Envelope:
    name: str = 'test'
    count: int = 1
    field_00: str = 'test'
    field_01: str = 'test'
    field_02: str = 'test'
    field_03: str = 'test'
    field_04: str = 'test'
    field_05: str = 'test'
    field_06: str = 'test'
    field_07: str = 'test'
    field_08: str = 'test'
    field_09: str = 'test'
    field_10: str = 'test'
    field_11: str = 'test'
    field_12: str = 'test'
    field_13: str = 'test'
    field_14: str = 'test'
    field_15: str = 'test'
    field_16: str = 'test'
    field_17: str = 'test'
    field_18: str = 'test'
    field_19: str = 'test'
    field_20: str = 'test'
    field_21: str = 'test'
    field_22: str = 'test'
    field_23: str = 'test'
    field_24: str = 'test'
    field_25: str = 'test'
    field_26: str = 'test'
    field_27: str = 'test'
    field_28: str = 'test'
    field_29: str = 'test'
    field_30: str = 'test'
    field_31: str = 'test'
    field_32: str = 'test'
    field_33: str = 'test'
    field_34: str = 'test'
    field_35: str = 'test'
    field_36: str = 'test'
    field_37: str = 'test'
    field_38: str = 'test'
    field_39: str = 'test'
    field_40: str = 'test'
    field_41: str = 'test'
    field_42: str = 'test'
    field_43: str = 'test'
    field_44: str = 'test'
    field_45: str = 'test'
    field_46: str = 'test'
    field_47: str = 'test'

    def render(self, prefix: str, repeat: int = 1) -> str:
        return prefix * repeat

    def weights(self, scale: float) -> list[float]:
        return [scale]


def build() -> Envelope:
    return Envelope()
