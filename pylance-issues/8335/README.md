Issue: https://github.com/microsoft/pylance-release/issues/8335

## Saved failed scenarios
- Switch a ready built-in workspace once to external Pyrefly and repair the original cross-file argument.

## Reproduction steps
1. Open the prepared folder containing main.py, service.py, requirements.txt, and .vscode/settings.json. The supporting module defines encode(value: str) -> bytes; main.py imports it and contains the invalid call `payload: bytes = encode(5)`.
2. Install the declared dependency with `python -m pip install -r requirements.txt`. This pins Pyrefly to 1.4.1, the version used in the saved checks.
3. Select the Python interpreter for that environment. Configure Pylance's external Pyrefly executable selection to use that environment's installed executable, while leaving `python.analysis.diagnosticsSource` set to `Pylance`.
4. Keep `python.analysis.typeCheckingMode` set to `basic` and `python.analysis.diagnosticMode` set to `openFilesOnly`, as supplied in .vscode/settings.json.
5. Open main.py without changing `encode(5)`. Inspect the hover for encode and the complete diagnostics for main.py. The recorded starting state showed the expected string-to-bytes signature and a Pylance `reportArgumentType` Error on `5`.
6. Change `python.analysis.diagnosticsSource` exactly once from `Pylance` to `Pylance + Pyrefly`. Leave the Python files unchanged and allow the external server to start and connect.
7. Inspect the current hover and complete diagnostics for main.py. Allow 10 seconds for a Pyrefly `bad-argument-type` diagnostic to appear for `encode(5)`.
8. Replace only `encode(5)` with `encode("ok")` in main.py and save once. Inspect the current hover and obtain two complete diagnostic inventories for main.py.

Saved entry file: `main.py`.

## Expected behavior
Before switching diagnostic sources, Pylance reports an argument-type Error for passing the integer `5` to a parameter annotated as `str`.
After switching to Pylance + Pyrefly, the unchanged invalid call produces a Pyrefly `bad-argument-type` diagnostic rather than an empty diagnostic inventory.
After changing the argument to `"ok"` and saving, no argument-type diagnostic remains. The hover continues to show the string-to-bytes signature.

## Actual behavior
Both saved runs initially reported a Pylance `reportArgumentType` Error on `5`, at zero-based line 2, characters 24–25. The initial hover showed the correct string-to-bytes signature.
After the single diagnostic-source change, the external Pyrefly process launched and connected in both runs. The unchanged invalid call still had a correct hover, but its complete diagnostic inventory was empty. Waiting 10 seconds for `bad-argument-type` timed out.
The subsequent repair to `encode("ok")` produced a correct hover and two empty diagnostic inventories in each run. Those post-repair inventories do not show whether an existing external diagnostic would have cleared, because none appeared for the invalid call.

## Environment
- Target version: 2026.3.1
- Public availability at report preparation: This version is published on Visual Studio Marketplace (checked 2026-12-02 20:38 UTC).
- Observed Pylance version: 2026.3.1 (recorded in the saved environment)
- Build availability: 2026.3.1 is published on Visual Studio Marketplace, checked 2026-12-02 at 20:38 UTC. The saved checks also include a candidate build; this publication lookup does not establish that the candidate was publicly released.
- VS Code version: unknown (not recorded)
- Python version: 3.13.14 (recorded for the comparison run; not separately recorded for the candidate run)
- Operating system: unknown (not recorded)

## Evidence and limitations
This report uses saved test results and a public copy of the retained repro. Verification was not rerun. Any privacy or portability changes to the public copy are listed below.

Both builds failed the same check. The saved comparison did not identify this missing diagnostic as a regression introduced by the candidate build.
The candidate successfully restarted its language server during the diagnostic-source change; this was not a crash. The comparison build retained its foreground server. The saved evidence does not establish identical startup behavior or changed-code causality.
Pyrefly 1.4.1 was the selected external server in both runs, and its process remained alive before cleanup. Connection and correct hover results did not coincide with an argument diagnostic for the invalid call.
service.py was missing from the selected files. The prepared copy adds a minimal implementation of the recorded encode(str) -> bytes contract; its original implementation body was not supplied.
requirements.txt was added to declare the recorded Pyrefly dependency. No private package-feed configuration is included.
Local-only or unrelated editor settings were omitted from the portable copy. Interpreter and executable selections must refer to the environment where the public repro is opened, not a saved machine-specific path.
The public copy was prepared from completed saved evidence. It has not been freshly tested, and the supporting-file additions introduce no new verification claim.
Local-only or unrelated editor settings were omitted from the portable copy.
service.py was adjusted for public sharing; the original saved file was not changed or rerun.
requirements.txt was adjusted for public sharing; the original saved file was not changed or rerun.
