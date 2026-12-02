Issue: https://github.com/microsoft/pylance-release/issues/8339

## Saved failed scenarios
- Final constant kinds, literal details, module alias and accepted constant hover

## Reproduction steps
1. Open the prepared folder containing main.py, limits.py, and .vscode/settings.json in VS Code with the Python and Pylance extensions enabled. The recorded Pylance version is 2026.3.1.
2. Select a Python interpreter that provides typing.Final. The prepared repro requires no third-party Python packages.
3. Use the supplied settings: basic type checking, auto-import completions disabled, function parentheses disabled, and python.analysis.enableAsyncProgram set to false.
4. Leave main.py unchanged:
```python
import limits as cfg
from limits import Limits
Limits.RL
cfg.ML
```
5. Request completions immediately after Limits.RL on line 3, at zero-based position [2, 9]. Inspect the completion candidates and their detail values for the unrelated constant with detail 99.
6. Restore main.py to the exact text above, explicitly set python.analysis.enableAsyncProgram to true after restoring the fixture, and repeat the same completion request. Compare against the same exclusion expectation. The supporting module was reconstructed from saved evidence; see the caveats.

Saved entry file: `main.py`.

## Expected behavior
The saved exclusion assertion expects the completion candidates for Limits.RL not to include the unrelated constant whose detail is 99, in either analysis mode.

## Actual behavior
The saved final failed check records an unrelated Constant completion with detail 99 for Limits.RL with python.analysis.enableAsyncProgram set to both false and true.
The same exclusion failure was recorded on both compared builds, including the released baseline.

## Environment
- Target version: 2026.3.1
- Public availability at report preparation: This version is published on Visual Studio Marketplace (checked 2026-12-02 20:39 UTC).
- Observed Pylance version: 2026.3.1
- Build availability: 2026.3.1 is published on Visual Studio Marketplace; publication checked on 2026-12-02 at 20:39 UTC. Availability of the other compared build: unknown (not recorded).
- VS Code version: unknown (not recorded)
- Python version: unknown (not recorded)
- Operating system: unknown (not recorded)

## Evidence and limitations
This report uses saved test results and a public copy of the retained repro. Verification was not rerun. Any privacy or portability changes to the public copy are listed below.

The observed failure also occurred on the released baseline, so the saved comparison did not identify it as a regression introduced by the other tested build. That build's installed version was not recorded.
The original limits.py was not supplied. The prepared supporting module reconstructs the recorded constants and values using typing.Final: RETRY_LABEL="retry", RETRY_LIMIT=7, and MODULE_LIMIT=19. UNRELATED is a public stand-in for the unrecorded identifier of the constant valued 99; its exact original declaration and placement are unknown.
The settings explicitly encode the recorded analysis options without an interpreter path. The reconstructed module uses only the Python standard library.
The saved comparison notes state that the original exclusion assertion was suppressed, not rewritten or made to pass. Only the pending Limits.RL comparison was repeated on the baseline; separate earlier operations were not replayed.
Separate checks for constant kinds, literal details, module-alias completion, accepted completion edits, and hover were recorded as passing and are not reported as failures here.
This public copy was prepared from saved evidence only. It was not freshly tested, and the reconstructed supporting module is not claimed to reproduce the original observation exactly.
.vscode/settings.json was adjusted for public sharing; the original saved file was not changed or rerun.
limits.py was adjusted for public sharing; the original saved file was not changed or rerun.
