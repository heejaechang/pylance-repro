Issue: https://github.com/microsoft/pylance-release/issues/8334

## Saved failed scenarios
- Replace ready executable A with separately installed B without changing interpreter; repair the original cross-file argument.

## Reproduction steps
1. Open the prepared folder in VS Code with Pylance enabled. The saved environment records Pylance 2026.3.1. These steps require a build exposing the external diagnostics-source selection and the pyreflyVersion executable setting.
2. Create two separate provider installations from the included requirements.txt. Windows example commands:
```powershell
python -m venv .pyrefly-a
python -m venv .pyrefly-b
.\.pyrefly-a\Scripts\python.exe -m pip install -r requirements.txt
.\.pyrefly-b\Scripts\python.exe -m pip install -r requirements.txt
```
3. Select the primary Python interpreter for the workspace and keep it unchanged throughout. Do not select either provider installation as the workspace interpreter.
4. Keep main.py initially unchanged:
```python
from api import is_ready

status: bool = is_ready(41)
```
The accompanying api.py declares is_ready(value: str) -> bool. Workspace settings retain basic type checking and openFilesOnly diagnostics.
5. Select the external Pyrefly diagnostics source. Set pyreflyVersion to executable A, .\.pyrefly-a\Scripts\pyrefly.exe, resolving that workspace-relative location in the setting's path picker if necessary.
6. Open main.py. Wait for A to start and its background connection to become ready, then hover over is_ready to obtain its semantic signature. Inspect the complete diagnostics for main.py and wait 10 seconds for bad-argument-type.
7. After A is ready, change only pyreflyVersion to executable B, .\.pyrefly-b\Scripts\pyrefly.exe. Leave the Python interpreter, source files, diagnostics source, and other settings unchanged.
8. Observe whether B starts and A retires. Hover over is_ready again, inspect the complete diagnostics, and wait another 10 seconds for bad-argument-type.
9. Change only is_ready(41) to is_ready("yes") in main.py and save. Obtain the current hover and inspect two subsequent complete diagnostic inventories.

Saved entry file: `main.py`.

## Expected behavior
With executable A ready, passing the integer 41 to a parameter annotated str should produce the required bad-argument-type diagnostic.
Changing only pyreflyVersion from A to B should start B and retire A without changing the workspace interpreter.
After B becomes ready, the unchanged invalid call should still have its argument-type diagnostic.
After saving is_ready("yes"), the argument-type diagnostic should disappear while the function signature remains available.

## Actual behavior
Both recorded runs returned the expected string-parameter, bool-returning hover before the executable switch, but their complete diagnostic inventories were empty. Each initial 10-second wait for bad-argument-type timed out.
In one run, B started and connected after the executable setting changed, and A retired. The hover remained correct, but the diagnostic inventory was still empty and another 10-second wait for bad-argument-type timed out.
In the comparison run, selecting B did not start B: A remained alive with its original executable. The hover remained correct, the diagnostic inventory was empty, and the second 10-second diagnostic wait timed out.
After changing the argument to "yes" and saving, both runs returned correct hovers and two empty diagnostic inventories. Because neither run had reported the original error, these observations do not demonstrate diagnostic removal.

## Environment
- Target version: 2026.3.1
- Public availability at report preparation: This version is published on Visual Studio Marketplace (checked 2026-12-02 20:38 UTC).
- Observed Pylance version: 2026.3.1
- Build availability: Version 2026.3.1 was published on Visual Studio Marketplace according to the lookup at 2026-12-02 20:38 UTC. The recorded runs used locally installed VSIX builds.
- VS Code version: unknown (not recorded)
- Python version: unknown (not recorded)
- Operating system: unknown (not recorded)

## Evidence and limitations
This report uses saved test results and a public copy of the retained repro. Verification was not rerun. Any privacy or portability changes to the public copy are listed below.

This public copy was prepared from saved evidence. It was not freshly installed, executed, or verified.
The accepted check failed on both compared builds; the recorded comparison did not identify the missing diagnostic as a regression introduced by the candidate build.
The missing diagnostic was already observed before changing executables. The comparison run retained A, so its post-selection observations cannot be attributed to B.
The original api.py was not included in the supplied files. A minimal supporting implementation was reconstructed from the recorded is_ready(value: str) -> bool signature. Its runtime implementation is not claimed to match the original fixture.
The supplied settings explicitly selected Pylance diagnostics, while the recorded procedure selected an external source. That override was removed. External-source selection and executable pinning remain explicit reproduction steps because their complete JSON setting names and accepted values were not supplied.
requirements.txt declares the recorded Pyrefly version, 1.4.1, using the public package name. Dependency installation was not attempted during preparation.
Setup commands use Windows virtual-environment layouts for portability of the prepared instructions; the verification operating system was not recorded.
Marketplace availability of the version label does not establish that its published artifact matches either locally installed build or exposes the same external-provider controls.
Local-only and unrelated editor settings were omitted. The invalid call in main.py was preserved.
Local-only or unrelated editor settings were omitted from the portable copy.
.vscode/settings.json was adjusted for public sharing; the original saved file was not changed or rerun.
api.py was adjusted for public sharing; the original saved file was not changed or rerun.
requirements.txt was adjusted for public sharing; the original saved file was not changed or rerun.
