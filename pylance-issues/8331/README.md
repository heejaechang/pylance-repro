# Annotated Envelope fields display Any in hover with the external Pyrefly backend

- Issue: https://github.com/microsoft/pylance-release/issues/8331
- Previously published partial workspace: https://github.com/heejaechang/pylance-repro/tree/main/pylance-issues/8331
- Labels at saved fetch: none.

The saved report shows `Any` for `Envelope.name` and `Envelope.count` instead of
their declared `str` and `int`. Callable hover, member completion, and signature
help continued working after a hover-dismissal sequence. The original model and
backend connection settings were not retained.

## Reproduction steps

1. Open this directory. `consumer.py` preserves the reported seven-line entry
   file; `model.py` is the explicitly unverified reconstruction supplied with the
   issue. No third-party model package is required.
2. The recorded environment was Python 3.13.14, Pylance 2026.3.1, external
   Pyrefly 1.4.1. `requirements.txt` retains the backend pin. Install it in an
   isolated environment, verify `pyrefly --version`, select that environment in
   VS Code, and configure the actual executable before enabling
   `python.analysis.diagnosticsSource = "Pylance + Pyrefly"`. The portable
   `.vscode/settings.json` starts with built-in Pylance; it is not evidence that
   Pyrefly was connected.
3. Before any dismissal, hover `name` (line 5, column 22) and `count` (line 6,
   column 21) in `consumer.py`. Record complete hover text as initial controls.
4. Hover `render` at line 3, column 21. Move to line 7, column 10, dispatch
   `editor.action.showHover` without waiting, press Escape, then move to line 5,
   column 21. Do not edit either Python document or restart during this sequence.
5. Repeat the `render`, `name`, and `count` hovers. Expected field types: `str`
   and `int`. Request completion immediately after `value.` at zero-based line
   4, character 20; expected members include name, count, render, weights.
   Request weights signature help at zero-based line 3, character 38.
6. Inspect diagnostics for both files and verify their contents are unchanged.
   Repeat with built-in Pylance as a separate backend control.

## Evidence and limitations

- Scenario files: `consumer.py` and supporting `model.py`. The model constructor
  and method bodies are harmless reconstructed values, not the original fixture.
- Saved observations, not freshly verified here: `render` signature was unchanged,
  completion and weights signature help worked, both field hovers showed `Any`,
  both diagnostic lists were empty, consumer document version remained 1.
- The saved sequence has no initial field-hover controls; dismissal causality,
  cancellation, cache corruption, and Pylance-versus-Pyrefly ownership are unproven.
- Exact backend connection settings, original model, VS Code version, OS, and
  the other compared Pylance build version were not supplied. This is a concrete
  partial repro, not a claim that the reconstruction reproduces the failure.
- Fresh investigation observations and setup limitations will be recorded here;
  raw evidence belongs outside this public workspace.

### Fresh investigation: 2026-12-02

- Real headless VS Code 1.149.0, verified 1920x1080 workbench; organization
  Marketplace prerelease Pylance 2026.4.101, Python 3.13.14, installed and
  executable-verified Pyrefly 1.4.1.
- Built-in Pylance displayed `name: str` and `count: int`. After selecting the
  verified Pyrefly executable and enabling its backend, both fields displayed
  `Any` **before and after** the reported dismissal sequence. The complete
  render signature stayed identical; completion and weights signature help
  remained available. Both Python files were unchanged, live document version
  1, with empty diagnostics.
- Logs and creation-owned process lineage established startup and connection of
  the pinned external process. A successful correlated TSP request/response was
  not captured from that live Marketplace process; do not treat the public
  backend-state API's `inconclusive` result as proof of readiness.
- A separate real-Pyrefly test on the current source checkout reproduced loss
  of field hover type, displaying `Unknown` rather than the Marketplace build's
  `Any`. Debugger inspection found token-only computed-type requests returned
  null, while declared-type requests and full member-access computed-type
  requests returned the declared types. This independently verified checkout
  mechanism is not yet proven to explain the installed build's result.
- Dismissal is not necessary for the observed failure in this reconstruction.
  The original model and original backend settings remain unavailable; exact
  reported Pylance 2026.3.1 was not rerun. No regression is established.
- The owned editor and backend processes were stopped. Machine-specific runtime
  settings were removed after preserving their exact effective values in private
  evidence; this workspace intentionally starts with built-in Pylance.
