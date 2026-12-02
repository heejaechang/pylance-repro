Issue: https://github.com/microsoft/pylance-release/issues/8326

## Saved failed scenarios
- Workspace-disable the real optional extension, reload with false preference, then verify legacy interpreter selection and Pylance semantics.

## Reproduction steps
1. Open the prepared folder containing boundary.py and .vscode/settings.json in VS Code. Have a Python interpreter available; boundary.py uses only the Python standard library and requires no third-party Python packages.
2. Start with Python, Pylance, and Python Environments installed and enabled. Jupyter was also enabled and ready in the recorded setup.
3. Use the supplied workspace settings: "python.useEnvironmentsExtension": false and "python.analysis.typeCheckingMode": "basic".
4. In the Extensions view, open the installed Python Environments extension's Manage menu and choose Disable (Workspace). Leave Python and Pylance enabled. The recorded operation did not display a dependency warning or require disabling either extension.
5. Run Developer: Reload Window once. Inspect the extension-host output for an error while Python Environments deactivates during that reload.
6. After reload, inspect the Python Environments extension details and confirm that it is disabled for this workspace. The saved checks confirmed that the same workspace remained open and Python, Pylance, and Jupyter were ready.
7. With the preference still false, select the prepared interpreter for this folder using legacy Python interpreter selection. The saved checks invoked the legacy selection callback and confirmed that the selected executable matched the prepared interpreter.
8. Open boundary.py and hover over marker at line 5, column 3. Inspect the complete diagnostic list without filtering out diagnostic categories. These follow-up observations distinguish the deactivation error from a loss of Pylance functionality.

Saved entry file: `boundary.py`.

## Expected behavior
Disabling Python Environments for the workspace and reloading should complete without a deactivation TypeError involving subscriptions.
Python Environments should remain disabled for that workspace while Python and Pylance remain available.
With the preference false, legacy interpreter selection should retain the selected interpreter, and boundary.py should provide the marker: str hover with no diagnostics.

## Actual behavior
Python Environments deactivation reported a TypeError involving subscriptions during the requested reload after Disable (Workspace). The extension was confirmed disabled for the workspace afterward, but the expected absence of Python integration boundary errors was violated.

## Environment
- Target version: 2026.3.1
- Public availability at report preparation: This version is published on Visual Studio Marketplace (checked 2026-12-02 01:06 UTC).
- Observed Pylance version: 2026.3.1
- Build availability: Version 2026.3.1 is published on Visual Studio Marketplace, according to the lookup recorded at 2026-12-02 01:06 UTC. The saved checks used locally supplied builds; equivalence to the Marketplace package was not established.
- VS Code version: unknown (not recorded)
- Python version: unknown (not recorded)
- Operating system: unknown (not recorded)

## Evidence and limitations
This report uses saved test results and a public copy of the retained repro. Verification was not rerun. Any privacy or portability changes to the public copy are listed below.

The same deactivation error occurred in both compared builds. The saved comparison did not identify this as a regression.
The recorded failure concerns the optional Python Environments extension's deactivation. It does not establish a Pylance semantic defect.
Despite the deactivation error, legacy selection retained the intended interpreter, the hover returned marker: str, and the complete diagnostic inventory was empty in both recorded sequences.
The saved checks confirmed workspace identity and extension readiness after reload. The original extension host exited normally, and its replacement responded.
The exact Python, Python Environments, and Jupyter extension versions were not recorded. Jupyter's presence is an observed setup fact, not an established prerequisite.
The portable settings explicitly preserve the recorded false preference and basic type-checking mode. Local-only or unrelated editor settings were omitted, and no machine-specific interpreter path is included; select an available interpreter for the public workspace.
Keep boundary.py unchanged alongside .vscode/settings.json. Its imports are standard-library dependencies, so no Python dependency manifest is necessary.
This public copy was prepared from completed saved evidence. It was not freshly tested, and no new reproduction result is claimed.
Local-only or unrelated editor settings were omitted from the portable copy.
.vscode/settings.json was adjusted for public sharing; the original saved file was not changed or rerun.
