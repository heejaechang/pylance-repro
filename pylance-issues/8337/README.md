# Issue 8337: Completion acceptance retains an identifier suffix

- Original issue: https://github.com/microsoft/pylance-release/issues/8337
- Public reconstructed fixture: https://github.com/heejaechang/pylance-repro/tree/main/pylance-issues/8337
- Issue labels at saved analysis: none.
- Reporter summary: accepting `fetch_value` in `api.fet|_tail` reportedly leaves
  `api.fetch_value_tail`, with an Unknown hover and `reportAttributeAccessIssue`.
- Reported Pylance: 2026.3.1. Original VS Code, Python, OS, and editor acceptance
  settings were not recorded. No third-party packages are required.

## Reproduction steps

1. Open this folder in VS Code with Python and Pylance enabled and select an
   available Python interpreter. Retain `.vscode/settings.json`.
2. Open `scenarios/issue_8337.py`; `scenarios/api.py` supplies the adjacent import.
   The entry file is the public `main.py` contents, renamed without source changes.
3. On line 3 place the caret after `fet`, before `_tail`:
   `result = api.fet|_tail` (zero-based [2,16], line 3 column 17).
4. Request suggestions, select `fetch_value`, and press Enter normally.
   Do not delete the suffix, select the identifier, or replace it manually.
5. Inspect the complete resulting line, hover over the resulting attribute,
   and inspect diagnostics/Problems.
6. Expected: exactly `result = api.fetch_value`, resolving to `Api.fetch_value`
   without `reportAttributeAccessIssue`. Revert unsaved edits after checking.

## Evidence and limitations

- Scenario files: `scenarios/issue_8337.py` and supporting `scenarios/api.py`.
- Trigger parity with the saved issue is exact: suggestion acceptance at
  `api.fet|_tail`, not end-of-word completion or manual replacement.
- The supporting `Api.fetch_value` implementation is the minimal public
  reconstruction. The original `api.py` was omitted; the return value `"test"`
  is only a harmless placeholder.
- Historical saved checks reported suffix retention, Unknown hover, and an
  attribute-access diagnostic in both compared builds/modes; their independent
  build identities and editor settings were not recorded. Those observations
  are not inherited as a fresh verdict.
- Fresh headless VS Code investigation on 2026-12-02 used Pylance 2026.4.101
  prerelease, VS Code 1.149.0, Python 3.14.6, and a verified 1920x1080 workbench.
  At the exact trigger, normal Enter with effective
  `editor.suggest.insertMode=insert` produced `result = api.fetch_value_tail`.
  The rendered hover was `(function) fetch_value_tail: Any`, not Unknown.
  Type checking defaulted to off, so the reported attribute diagnostic was not
  reproduced. Empty diagnostics were not treated as proof of correctness.
- An investigation-only control changed `editor.suggest.insertMode` to `replace`.
  The same acceptance gesture then produced `result = api.fetch_value`, with
  `(method) def fetch_value() -> str` hover. This is not a product fix or a
  reporter prerequisite. The observed completion and resolve responses provided
  no explicit edit/replacement range. Only the default/synchronous path was run.
- Both completion edits were undone and verified. Temporary tracing and control
  settings were removed; the original supplied settings below were restored.
  Original save/acceptance settings and any unreported reporter actions remain
  unconfirmed; no save action is part of this trigger.
- Public fixture settings contain only `python.analysis.diagnosticsSource`.
  Any instrumentation or insert/replace comparison is investigation-only and
  must not be interpreted as a reporter prerequisite.
