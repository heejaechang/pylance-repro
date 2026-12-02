import sys
from pathlib import Path


def _use(root: str) -> None:
    sys.path.insert(0, str(Path(__file__).parent / "qa_native_roots_data" / root))


def use_a() -> None:
    _use("a")


def use_b() -> None:
    _use("b")
