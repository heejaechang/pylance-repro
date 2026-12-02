# External Pyrefly: missing cross-file argument diagnostic and inconsistent executable replacement

Issue: https://github.com/microsoft/pylance-release/issues/8334
Public reconstructed repro: https://github.com/heejaechang/pylance-repro/tree/main/pylance-issues/8334
Labels at analysis: none.

The reporter's saved runs had a correct cross-file hover but no argument diagnostic.
One run replaced provider A with B; another retained A. Both compared builds
lacked the initial diagnostic, so no candidate regression was established.

## Reproduction steps

1. Use a Pylance build exposing `python.analysis.diagnosticsSource` and
   `python.analysis.pyreflyVersion`. Record its exact artifact and VS Code version.
2. Create separate provider virtual environments A and B. Install
   `requirements.txt` into each using its own Python, and verify both
   `pyrefly --version` executables. Select a third Python environment as the
   workspace interpreter; do not change it during the scenario.
3. Keep `main.py` and `api.py` unchanged initially. Basic checking and
   open-files-only diagnostics are recorded in `.vscode/settings.json`.
   The initial built-in source setting only prevents inherited provider startup.
4. Set `python.analysis.pyreflyVersion` to A's literal absolute executable path,
   then set `python.analysis.diagnosticsSource` to `Pylance + Pyrefly`.
5. Open `main.py`; establish A's startup and TSP connection readiness. Hover
   `is_ready` in the call and inspect complete diagnostics. Wait up to 10 seconds
   for `bad-argument-type` at `is_ready(41)`.
6. Change only `python.analysis.pyreflyVersion` to B's literal absolute path.
   Do not reload or change interpreters. Establish B's startup/connection and A's
   retirement; repeat hover and diagnostic observations.
7. Change only the call in `main.py` to `is_ready("yes")` and save. Inspect
   hover and two complete diagnostic inventories. Diagnostic removal can only
   pass if the invalid call first produced the expected error.

## Evidence and limitations

- `main.py` preserves the reported invalid call; `api.py` is reconstructed from
  the recorded signature, not the reporter's original implementation.
- The original runs recorded Pylance 2026.3.1 but used unidentified local VSIX
  builds. Their OS, VS Code version and Python version are unknown. A Marketplace
  version label is not proof of those original build bytes or controls.
- The public copy was previously unverified. Its main.py call, reconstructed
  api.py signature, package pin and action sequence match concrete issue steps.
- The complete original effective settings and readiness/process logs are
  unavailable. Missing diagnostics before switching and inconsistent replacement
  are separate assertions; a correct hover alone does not establish Pyrefly
  diagnostic readiness. Empty diagnostics after repair do not prove removal.
- This workspace is a useful partial scenario, not a proven full-fidelity
  reconstruction. Fresh investigation results will be summarized below; private
  environment paths and native logs belong outside this public workspace.

### Fresh investigation: 2026-12-02

Tested headlessly at 1920x1080 on Windows 11 build 26300, VS Code 1.149.0,
Marketplace prerelease Pylance 2026.4.101, Python 3.14.6 and separately installed
Pyrefly 1.4.1 providers. The primary interpreter remained a third environment.
These are not the unidentified original VSIX builds.

- Without a Pyrefly config, A and B both returned the expected signature and
  empty diagnostics; 10-second `bad-argument-type` waits timed out. Repair then
  yielded two empty inventories; this original sequence does not prove removal.
- A-to-B replacement succeeded: B started and initialized, and A retired.
  The reported retained-A behavior was not reproduced in this single transition.
- A discriminating CLI control on the same invalid files returned zero errors
  for Pyrefly's `basic` preset but `bad-argument-type` for `default` and `strict`.
- Changing only Pylance's checking setting to `standard` did not enable the
  diagnostic. Adding the following temporary **Pyrefly** config did:

  ```toml
  # pyrefly.toml in this workspace root
  preset = "default"
  ```

- With that config, the diagnostic appeared in VS Code, including a rendered
  Pyrefly hover, even with Pylance checking restored to `basic`. Repairing the
  call removed the observed error; restoring `41` returned it. Changing only
  the Pyrefly preset to `basic` cleared it again.

This demonstrates configuration-dependent Pyrefly behavior, not a proven
Pylance diagnostic-transport defect. No source fix or regression attribution
was established. Exact original VSIX artifacts and retained-A logs are still
needed for the replacement symptom. The temporary Pyrefly config was removed,
the invalid call restored, and machine-local executable paths removed from
settings so the retained workspace still exercises the original partial scenario.
