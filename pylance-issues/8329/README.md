# #8329: Pyrefly-backed attribute hovers report Any for explicitly typed Envelope fields

- Issue: https://github.com/microsoft/pylance-release/issues/8329
- Public reconstruction: https://github.com/heejaechang/pylance-repro/tree/82ba08f00a947d7a9d4a192c4b4cd8773c932d57/pylance-issues/8329
- Labels at intake: none.
- Summary: saved runs showed `Any` for explicitly typed `Envelope` members through a Pyrefly TSP backend. The public `model.py` is reconstructed, not the original fixture. Fresh reproduction was not established by the reporter.

## Reproduction steps

1. Use Python 3.13.14 and install `requirements.txt` in an issue-owned `.venv`. The verification used the helper-managed reusable environment at `../../evidence/8329/.venv`, outside the publishable scenario folder.
2. Open this folder in VS Code with Pylance 2026.3.1. Select the `.venv` interpreter. Verify the `.venv` Pyrefly executable reports version 1.4.1.
3. The supplied `.vscode/settings.json` intentionally retains the reported `Pylance` value. For the verification run, after interpreter selection, set workspace `python.analysis.pyreflyVersion` to the verified absolute executable path, then set `python.analysis.diagnosticsSource` to `Pylance + Pyrefly`. These are documented test setup choices, not recovered reporter configuration. Require evidence that the external process starts with `tsp` and serves requests.
4. Open the complete eight-line `consumer.py`, which imports sibling `model.py`. Hover `value.name` (line 5, column 22) and `value.count` (line 6, column 21). Expected types: `str` and `int`.
5. Append and save `first: str = value.field_00` and `last: str = value.field_47` after `# churn`. Hover both attributes; expected `str`.
6. Remove the two probe lines, save, and restore `consumer.py` byte-for-byte. Request fresh name/count hovers.

## Evidence and limitations

- Scenario files: `consumer.py` and supporting `model.py`; dependency pin: `requirements.txt`; reported baseline setting: `.vscode/settings.json`.
- No code from the original private fixture is included. This is the issue-linked public reconstruction, retaining all 48 typed fields, method signatures, full consumer text, and comment.
- The original backend launch/selection configuration, VS Code version, OS, and saved artifact hashes are unknown.
- Saved evidence reported `Any` both before and after edits; it does not establish a regression or churn causation.
- Exact suggestion-pressure history and invalid intermediate text cannot be recovered. The defined, valid-source append/save/remove/save sequence above is testable; pressure is a supplemental check only.
- Fresh verification reproduced all six hover mismatches: initial name/count, appended field_00/field_47, and restored name/count all rendered `Any`. Tested with Pylance 2026.3.1, Pyrefly 1.4.1, Python 3.13.14, Windows 10.0.26300.0, and VS Code 1.149.0 in a headless 1920x1080 workbench.
- External backend readiness was established with the launch-owned Pyrefly executable running `tsp`, startup/connection logs, and completed editor-origin hover requests. The diagnostics-source setting alone was not treated as proof.
- The append/save/remove/save trigger was tested; no pressure sequence was needed because initial hovers already failed. Consumer/model diagnostics were empty after readiness. Consumer and settings bytes were restored and the owned VS Code/Pylance/Pyrefly processes exited.
- A separate current-repository TSP test found bare member-name queries return `null` while full member-access expressions return correct `str`/`int`. Current source displays `Unknown`, unlike the installed build's `Any`: the exact installed-build producer remains untraced.
- Evidence is outside this folder under `.generated/issueSweeper/evidence/8329/attempts/20261202T203336Z-12b34e8f-67b4-4267-b58e-9ee57e0c0651/`, including `report.md`, `playwright-result.json`, hover screenshots/receipts, `runtime-provenance.json`, `mechanism-trace-confirmation.json`, and `RCA_EVIDENCE_REPORT.md`.
- The tested exact-version installed package and loaded bundles were fingerprinted, but the original Marketplace VSIX hash was not available. No equivalence to the reporter's saved builds or claim that a fix was verified is made.
- Intake MODE=verify means verify whether the report reproduces, not verify a code fix. There is no supplied fix, DIFF_ID, or paired baseline/fix build.
