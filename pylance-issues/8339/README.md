# Issue #8339: Limits.RL completions include an unrelated constant with detail 99 in both analysis modes

- Original issue: https://github.com/microsoft/pylance-release/issues/8339
- Linked public copy: https://github.com/heejaechang/pylance-repro/tree/main/pylance-issues/8339
- Reported labels: none.
- Reported Pylance: 2026.3.1. Reporter VS Code, Python version, and OS were not recorded.

The saved exclusion check reported an unrelated Constant completion with detail
99 after `Limits.RL`, in both synchronous and asynchronous analysis. The saved
failure also occurred on the released baseline; it did not establish a regression.
This workspace preserves the issue-grounded public reconstruction, not the
unavailable original fixture or raw completion output.

## Reproduction steps

1. Open this directory in VS Code with Python and Pylance enabled. Select an
   interpreter with `typing.Final` (Python 3.8 or newer); no third-party packages
   are required.
2. Keep `main.py` and supporting `limits.py` unchanged. The issue's recorded
   basic checking, disabled auto-import completions, disabled function parentheses,
   and initial `enableAsyncProgram: false` are in `.vscode/settings.json`.
3. In `main.py`, place the cursor immediately after `Limits.RL`, zero-based
   position `[2, 9]`, and trigger suggestions. Record the rendered list separately
   from raw provider candidates. The saved expectation excludes a constant with
   detail 99; the reconstructed identifier is `UNRELATED`.
4. Restore `main.py` to its original four lines, set
   `python.analysis.enableAsyncProgram` to `true`, and repeat step 3. Restore the
   initial setting after testing.

## Evidence and limitations

- Scenario files: `main.py` and `limits.py`. Tested trigger: completion request
  after `Limits.RL` at `[2, 9]` in both analysis modes.
- Prior observations are historical only: saved checks reported the unrelated
  Constant/detail 99 on both compared builds.
- This reconstruction was rerun on 2026-12-03 UTC using Pylance 2026.3.1,
  VS Code 1.149.0 on Windows, Python 3.14.6 with `typing.Final`, and a headless
  1920x1080 workbench. Both effective `enableAsyncProgram` settings were tested.
  In both modes the rendered suggestion list contained only `RETRY_LABEL` and
  `RETRY_LIMIT`; `UNRELATED` was not displayed.
- Supporting `vscode.executeCompletionItemProvider` requests at `[2, 9]`
  returned all three reconstructed class constants in both modes, including
  `UNRELATED` with kind `Constant` and detail `99` (`isIncomplete: true`).
  Thus the reconstructed raw-provider exclusion check fails, while the
  rendered UI excludes the stand-in. Provider results are not rendered-list
  acceptance evidence and were not captured as a byte-for-byte LSP wire dump.
- `limits.py` reconstructs `Final` declarations for `RETRY_LABEL = "retry"`,
  `RETRY_LIMIT = 7`, and `MODULE_LIMIT = 19`. `UNRELATED = 99` is an explicit
  stand-in: its original identifier, declaration form, and placement are unknown.
- Original raw completion output and original supporting module are unavailable.
  The original assertion may concern unfiltered provider candidates rather than
  the displayed suggestion list; these surfaces must not be conflated.
- No assertion about a fix, regression, or faithful exclusion of the original
  unknown identifier can be established from this reconstruction alone.
- Original-issue verification remains blocked by fixture fidelity and the
  unresolved distinction between the original assertion's raw-provider
  contract and the actual editor-visible behavior. Retain this useful partial
  repro; do not treat it as definitive unable-to-reproduce closure evidence.
- `main.py` and `limits.py` stayed unchanged during the rerun.
  `enableAsyncProgram` was restored to `false`; the owned VS Code session was
  stopped. Preparation explicitly selected the built-in Pylance diagnostics
  backend; that recorded setup assumption is retained in settings.
- The reporter's original interpreter, OS, VS Code version, earlier operations,
  and any unrecorded setup steps remain unconfirmed. No private code or
  interpreter paths are included in this public workspace.
