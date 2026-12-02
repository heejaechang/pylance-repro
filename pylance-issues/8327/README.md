# Issue 8327: Disposed type server forwarding error during a native startup-root switch

Issue: https://github.com/microsoft/pylance-release/issues/8327
Public fixture: https://github.com/heejaechang/pylance-repro/tree/main/pylance-issues/8327
Labels at analysis fetch: none. Classification: bug; complex; low importance.

The report records a disposed-server forwarding diagnostic during a native
Python `.start` root switch, on both saved candidate and baseline runs. Active
type servers still received the update. No lost update or crash was established.
This directory retains the concrete partial, reconstructed public fixture.

## Reproduction steps

1. Use Python 3.15 with native `.start` support (original recorded version:
   3.15.0b3). Create a dedicated venv **outside this workspace** with
   `python -m venv --without-pip <external-env>`. No pip packages are needed.
2. Run `<external-env>/Scripts/python.exe -B prepare_repro.py install`.
   The helper installs `support/qa_native_roots.py`, both `support/roots/`
   packages, and `support/qa_roots.start` into that environment.
3. Open this directory alone in VS Code with Python and Pylance. Select that
   exact external interpreter and retain `.vscode/settings.json`.
4. Record the original profile-local User value/presence of
   `python.analysis.enableEditableInstalls`, then set it to `false` at User
   scope (not workspace scope). Verify actual distinct foreground/background
   TSP processes, retaining their IDs and creation times.
5. Open unchanged `main.py` and `removed.py`. In a fresh interpreter, inspect
   `qa_tsp_pkg.__file__` and `type(qa_tsp_pkg.value()).__name__`. Confirm root A,
   hover `observed` as `int`, and definition of `value` in root A.
6. In the **same editor session**, run
   `<external-env>/Scripts/python.exe -B prepare_repro.py use_b`.
   Change only the installed `qa_roots.start`; do not edit consumers, restart,
   switch interpreters, or manually reanalyze.
7. Inspect Output for the exact message:
   `Type server is disposed. Cannot forward notification: workspace/didChangeWatchedFiles`.
   Correlate the `.start` changed-file event (type 2) with active TSP delivery.
   Capture process identities again.
8. Independently inspect fresh native root B (`str`, `"from B"`), `main.py`
   hover/definition, and `removed.py` missing-import diagnostic.
9. Run `prepare_repro.py use_a` in the same external interpreter, restore the
   original User setting (remove it if absent), and close only the owned session.

## Evidence and limitations

- Scenario files: `main.py`, `removed.py`; helper: `prepare_repro.py`; installed
  hook and roots: `support/qa_native_roots.py`, `support/roots/a/`,
  `support/roots/b/`, and `support/qa_roots.start`.
- Exact trigger: only installed `qa_roots.start` changes from
  `qa_native_roots:use_a\n` to `qa_native_roots:use_b\n` within one live session.
- Saved reporter observations: diagnostic on both builds; semantic propagation
  succeeded (`int` to `str`, root A to B, `qa_only_a` becomes missing).
  These historical observations are not a fresh result of this investigation.
- Supporting fixture sources are reconstructed public material, not the original
  hook. Original OS/VS Code, tested build artifacts, and TSP tracing toggle are
  unknown; matching Python version does not prove matching interpreter artifact.
- Public `prepare_repro.py` refers to `support/qa_roots.start`, but that raw URL
  returned HTTP 404 on this attempt. This workspace supplies its exact initial
  entry from issue step 3; no unrelated scenario or settings were invented.
- Fresh execution results and any environment blockers will be appended below.
  Acceptance cannot establish a fix without distinct baseline/fix provenance.

### Fresh attempt: 2026-12-02 UTC

- Tested the partial public fixture on Windows, VS Code 1.148.0, Marketplace
  Pylance 2026.3.1, and Python 3.15.0b3, headless at verified 1920x1080.
- Initial `main.py` hover was `int`, and definition opened installed root A.
  Running only `prepare_repro.py use_b` produced the exact forwarding diagnostic
  immediately after the installed `.start` change-type-2 notification.
  Two distinct type-server process identities persisted across that mutation.
- Fresh native Python selected root B and returned `str`, `"from B"`.
  Unlike the historical report, editor hover/definition remained `int`/root A,
  and `removed.py` did not acquire `reportMissingImports` during bounded checks.
  This difference is retained as a fidelity limitation, not attributed to the
  diagnostic. Active-server delivery was not captured.
- A later log contained `RangeError: Maximum call stack size exceeded`, with
  unknown cause, and log truncation limited subsequent trace continuity.
- Pylance 2026.3.1 did not register the supplied legacy-background-process
  setting. It remained on disk; actual distinct processes were observed rather
  than inferred from that flag.
- Restored root A and byte-identical User settings; consumers remained unchanged;
  stopped only the owned editor session. Removed attempt-local interpreter and
  trace instrumentation from this portable workspace afterward.
- Conclusion: exact diagnostic reproduced; lifecycle cause and the historical
  successful-delivery conjunction remain unproven. No local fix was evaluated.
