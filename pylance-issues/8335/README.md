# Missing cross-file argument diagnostic after switching to Pyrefly

Issue: https://github.com/microsoft/pylance-release/issues/8335

Public source: https://github.com/heejaechang/pylance-repro/tree/main/pylance-issues/8335

Labels at investigation: none. Issue opened 2026-12-02.

The reporter's saved runs found a Pylance argument error on `encode(5)` before
a single diagnostic-source change. After Pyrefly connected, the error disappeared
without a Pyrefly replacement, despite correct hover text. Both saved builds
failed; the report did not establish a candidate-build regression.

## Reproduction steps

1. Open this folder. The entry scenario is `main.py`, importing `service.py`
   from the same directory. Keep both files unchanged initially.
2. Create/select a Python environment, install `requirements.txt`
   (`pyrefly==1.4.1`), and verify that environment's Pyrefly executable with
   `--version`. The saved comparison used Python 3.13.14.
3. Select that interpreter in VS Code. Set workspace
   `python.analysis.pyreflyVersion` to its absolute Pyrefly executable path.
   Leave `python.analysis.diagnosticsSource` as `Pylance`, with
   `typeCheckingMode=basic` and `diagnosticMode=openFilesOnly` as supplied in
   `.vscode/settings.json`.
4. Open `main.py` containing `payload: bytes = encode(5)`. Inspect the hover on
   the call's `encode` and all diagnostics. Expect an `encode(value: str) -> bytes`
   signature and a Pylance `reportArgumentType` on `5` (zero-based line 2,
   characters 24-25).
5. Change `python.analysis.diagnosticsSource` **exactly once**, from `Pylance`
   to `Pylance + Pyrefly`. Do not edit or save either Python file during this
   transition. Establish external-server startup/connection and request readiness.
6. Inspect hover and all diagnostics for `main.py`, allowing 10 seconds for
   Pyrefly `bad-argument-type`. Expected: the invalid call remains diagnosed.
7. Replace only `encode(5)` with `encode("ok")` in `main.py`, save once, and
   inspect hover plus two complete diagnostic inventories. Expected: no argument
   diagnostic and the same string-to-bytes signature.

## Evidence and limitations

- `main.py`, `service.py`, `requirements.txt`, and `.vscode/settings.json`
  preserve the concrete public scenario. Keeping the original root-level
  `main.py` topology avoids changing cross-file import resolution.
- Fresh verification on 2026-12-02 reproduced the single-switch symptom using
  Marketplace Pylance 2026.3.1, Pyrefly 1.4.1, Python 3.13.14, VS Code 1.149.0,
  Windows 11, and a 1920x1080 headless workbench. Initial `reportArgumentType`
  became an empty complete inventory after the single switch; the 10-second
  `bad-argument-type` wait timed out. The hover remained correct. After the
  single repair/save, both complete inventories were empty; this does not prove
  clearing of a previously published Pyrefly diagnostic.
- The same binary's CLI reports zero errors under Pyrefly's `basic` preset,
  but reports `bad-argument-type` when that rule alone is enabled, or when
  `--preset default` is selected. Pyrefly's basic preset intentionally suppresses
  broader argument-type checks; Pylance and Pyrefly preset names do not promise
  identical diagnostic coverage.
- A separate real-editor counterfactual retained the same invalid Python
  files, settings, versions, interpreter, and one-switch sequence, but added
  `pyrefly.toml` containing `preset = "basic"` and an `[errors]` section with
  `bad-argument-type = "error"`. It published the expected Pyrefly diagnostic
  at the same range within 2.57 seconds of the setting dispatch, with correct
  hover. This supports a checker-policy explanation for this adapted fixture,
  not a demonstrated diagnostic-transport regression. That counterfactual
  config is deliberately absent here so the original trigger remains replayable.
- Original `service.py` was not retained in the saved report. The public file
  implements its recorded `str -> bytes` contract. `requirements.txt` was added
  for portability. Original unrelated/local settings, VS Code/OS versions,
  candidate identity, and original raw run evidence are not supplied.
- A correct hover and empty diagnostics alone do not prove external diagnostics
  readiness or diagnostic clearing. Backend startup/connection and the separate
  positive Pyrefly publication were also checked. Direct internal TSP frames
  were not captured; no original candidate-build regression is established.
- Exact installed extension/server bundle hashes were retained privately.
  The original Marketplace VSIX archive hash was unavailable, so strict artifact
  acceptance remains provenance-blocked despite the reproduced editor symptom.
- Interpreter paths, package-feed configuration, logs, screenshots, and private
  environment receipts belong outside this publishable workspace. Reconfigure
  the executable path for each machine.
