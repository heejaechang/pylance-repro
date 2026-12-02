import argparse
import hashlib
import shutil
import sys
import sysconfig
from pathlib import Path


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("action", choices=("install", "use_a", "use_b"))
    args = parser.parse_args()

    workspace = Path(__file__).resolve().parent
    site_packages = Path(sysconfig.get_path("purelib")).resolve()
    if sys.prefix == sys.base_prefix or site_packages.is_relative_to(workspace):
        raise SystemExit("Use a dedicated virtual environment outside this workspace.")

    startup = site_packages / "qa_roots.start"
    if args.action == "install":
        support = workspace / "support"
        shutil.copyfile(
            support / "qa_native_roots.py", site_packages / "qa_native_roots.py"
        )
        shutil.copytree(
            support / "roots",
            site_packages / "qa_native_roots_data",
            dirs_exist_ok=True,
        )
        startup.write_bytes(
            (support / "qa_roots.start").read_text(encoding="utf-8").encode("utf-8")
        )
    else:
        if not startup.is_file():
            raise SystemExit("Run the install action in this environment first.")
        # Switching roots changes only the startup file, not the hook or packages.
        startup.write_bytes(f"qa_native_roots:{args.action}\n".encode("utf-8"))

    data = startup.read_bytes()
    print(f"startup entry: {data.decode('utf-8').strip()}")
    print(f"sha256: {hashlib.sha256(data).hexdigest()}")
    print(f"mtime_ns: {startup.stat().st_mtime_ns}")


if __name__ == "__main__":
    main()
