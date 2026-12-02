from typing import Generic, TypeVar
T = TypeVar("T")

class Box(Generic[T]):
    def __init__(self, value: T) -> None:
        self.value = value

    def get(self) -> T:
        return self.value

def choose(flag: bool, left: Box[str], right: Box[int]) -> Box[str] | Box[int]:
    return left if flag else right

text_box: Box[str] = Box("qa")
number_box: Box[int] = Box(7)
mixed = choose(True, text_box, number_box)
value = mixed.get()
text = text_box.get()
number = number_box.get()
capital = text.upper()
