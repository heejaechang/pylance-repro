import sys
from pathlib import Path
def selected_prefix() -> str:
    return sys.prefix
marker: str = selected_prefix()
project_root: Path = Path.cwd()
