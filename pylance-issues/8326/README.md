# Issue 8326: subscriptions TypeError during reload after disabling Python Environments for a workspace

Original issue: https://github.com/microsoft/pylance-release/issues/8326

Linked public repro: https://github.com/heejaechang/pylance-repro/tree/main/pylance-issues/8326

Labels at analysis fetch: none.

The reporter observed a subscriptions-related TypeError while Python Environments deactivated during a reload after Disable (Workspace). Interpreter selection, `marker: str` hover, and the complete diagnostic inventory reportedly remained healthy. The error occurred in both previously compared local builds; their equivalence to Marketplace Pylance 2026.3.1 was not established.

## Reproduction steps

1. Open this folder in VS Code. Install and initially enable Python, Pylance, and Python Environments. Jupyter was enabled in the report, but is not an established requirement.
2. Provide an available Python interpreter. `boundary.py` uses only the standard library; no third-party packages are needed.
3. Keep `.vscode/settings.json` with `python.useEnvironmentsExtension` explicitly `false` and `python.analysis.typeCheckingMode` explicitly `basic`. Verify their effective values.
4. Open `boundary.py`. In the Extensions view, open the Python Environments Manage menu and choose **Disable (Workspace)**. Leave Python and Pylance enabled. Record any dependency warning rather than assuming it is absent.
5. Run **Developer: Reload Window** once. Preserve the pre-reload and replacement extension-host logs and the full text and stack of any deactivation error.
6. Confirm the same workspace is open and Python Environments is disabled for this workspace while Python and Pylance remain available.
7. With the preference still false, use legacy **Python: Select Interpreter** and select the available interpreter. Confirm the selected executable.
8. In `boundary.py`, hover over `marker` at line 5, column 3. Expected: `marker: str`. After analysis settles, inspect all diagnostic categories. Expected: no diagnostics.

`scenarios/issue_8326.py` is an identical conventional scenario entry; use `boundary.py` for the reporter's original file name and coordinates. Do not edit either Python file during the disable/reload check.

## Evidence and limitations

At preparation time this retained workspace has not yet been freshly tested. The tested trigger to attempt is Disable (Workspace) for Python Environments followed by one Reload Window, not merely changing the preference.

Historical observations supplied by the reporter: a subscriptions TypeError during deactivation, but a retained interpreter, `marker: str`, and an empty complete diagnostic inventory afterward. These are not new observations from this workspace.

Unconfirmed reporter prerequisites: original VS Code, OS, Python, Python Environments, Python and Jupyter versions, full TypeError stack, effective original settings beyond the two explicit settings, and compared local build identities. Target Pylance was 2026.3.1. No fix commit or paired baseline/fix build provenance was supplied. Fresh results and exact tested versions must be recorded separately before claiming reproduction or resolution.

This is a concrete partial repro, not proof of Pylance ownership or a semantic defect. No private source, credentials, machine-specific interpreter path, or original private logs are included. Keep runtime evidence outside this public workspace.

### Fresh verification — 2026-12-02 UTC

The sequence above was freshly executed in headless VS Code at an observed 1920×1080 with Marketplace Pylance 2026.3.1, VS Code 1.148.0, Python 3.14.6, Python extension 2026.10.0, Python Environments 1.44.0, and Jupyter 2025.9.1 on Windows 11.

The actual Python Environments Manage menu's **Disable (Workspace)** was followed by exactly one scenario **Reload Window**. A new error was recorded at 01:28:39.380 UTC: `TypeError: Cannot read properties of undefined (reading 'subscriptions')`. Its throwing frame was Python Environments 1.44.0, `dist/extension.js:2:1115566`, `Object.ue [as deactivate]`. This attributes the exception's throw site to Python Environments, not a proven deeper cause or Pylance regression.

After reload, the same folder remained open, Python Environments was explicitly workspace-disabled, and Python/Pylance/Jupyter were ready. The effective false preference and basic type-checking mode were independently read back. Legacy interpreter selection verified the intended existing interpreter. The rendered hover in unchanged `boundary.py` at line 5, column 3 showed `(variable) marker: str`; the complete, untruncated diagnostic list for the analyzed open file was empty, with all Problems severities enabled and filters cleared.

No whole-workspace analysis of unopened files is claimed. Jupyter was present but its necessity was not tested. No fix or paired source builds were supplied, so this is a reproduced symptom, not fix acceptance. Historical versions and the original local builds' equivalence remain unknown. Runtime logs, full stack, screenshots, hashes, and machine-specific interpreter details were kept outside this portable workspace. The owned VS Code session was stopped successfully.
