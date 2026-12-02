# Pylance with Pyrefly: imported instance field hovers show Any despite explicit annotations

Original issue: https://github.com/microsoft/pylance-release/issues/8328
Public source: https://github.com/heejaechang/pylance-repro/tree/main/pylance-issues/8328
Labels at analysis: none.

The reporter retained revision A of a two-file workspace. `model.py` defines
`Envelope.name: str`, `Envelope.count: int`, two methods, and `build() -> Envelope`.
`consumer.py` imports `build`, creates an instance, and accesses those members.
Saved observations reported `Any` on the imported fields, with callable signatures
still available, initially and after an unspecified A-to-B-to-A edit sequence.

## Reproduction steps

1. Open this directory as the workspace root; retain `model.py` and `consumer.py`
   together without changing their text.
2. Create `.venv`, install `requirements.txt` with that environment's interpreter,
   and select it in VS Code with the Microsoft Python and Pylance extensions.
3. Use workspace setting `python.analysis.diagnosticsSource: "Pylance + Pyrefly"`.
   For controlled testing, select the verified venv Pyrefly executable using
   `python.analysis.pyreflyVersion`; do not publish a machine-specific path.
4. Open `model.py`, then `consumer.py`. Hover `name` at `consumer.py:5:22`
   and `count` at `consumer.py:6:21` (one-based). Expected: `str` and `int`,
   respectively, not `Any`.
5. Also inspect `render` and `weights` in `consumer.py` for callable context.
6. Compare unchanged sources with the diagnostics source switched to `Pylance`.

## Evidence and limitations

`model.py` and `consumer.py` were transcribed from the linked public workspace
and match the exact issue-described field-hover steps. The multi-file topology
is retained rather than flattened into a single scenario file.

On 2026-12-02, unchanged A reproduced in a real headless 1920x1080 VS Code
1.149.0 session on Windows, with Marketplace Pylance 2026.3.1, Python 3.14.6,
and verified Pyrefly 1.5.0. Actual editor hovers in `consumer.py` displayed
`name: Any` at 5:22 and `count: Any` at 6:21. Switching only the diagnostics
source to Pylance showed `name: str` and `count: int`. Both backends retained
the complete `render` and `weights` callable signatures. The external
Pyrefly TSP process and connection were verified, not inferred from settings.
The owned editor and backend were stopped after observation.

The portable dependency is intentionally unpinned (`pyrefly`); the original
executable/version, Python, VS Code, OS, and both compared build identities are
unknown. The recorded Pylance version is 2026.3.1. The public settings and
dependency file were adjusted after those observations.

The exact B source and edit timing were never supplied; no speculative B
fixture or interruption sequence is included. This workspace tests the
unchanged A field-hover failure, not the unconfirmed incremental sequence.
Investigation evidence is kept outside this public workspace.
The reusable `.venv` and setup/lock directories are local runtime artifacts,
not part of the public reproduction; export only this README, `model.py`,
`consumer.py`, `requirements.txt`, portable settings, and `.gitignore`.
