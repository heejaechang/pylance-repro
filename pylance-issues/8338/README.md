Issue: https://github.com/microsoft/pylance-release/issues/8338

## Saved failed scenarios
- Auto-import public export alias, deferred resolution/import edits and independent aliased member

## Reproduction steps
1. Install the published Pylance version 2026.3.1 in VS Code with Python support enabled. This is the released version recorded in the saved comparison.
2. Open the prepared folder as the workspace root, keeping main.py, alias_client.py, the widgets package, and .vscode/settings.json together. Select a Python interpreter; the original interpreter version was not recorded. The prepared Python files require no third-party packages.
3. Use the supplied workspace settings: basic type checking, completeFunctionParens=false, autoImportCompletions=true, and indexing=true.
4. Before each attempt, restore main.py to exactly `value = PublicWid` and leave alias_client.py as supplied. Reopen main.py after restoring the files and applying any configuration changes.
5. Place the cursor immediately after PublicWid in main.py: line 1, column 18, equivalent to zero-based position [0,17]. Invoke Trigger Suggest and look for a Class completion named PublicWidget exported from widgets.
6. If PublicWidget appears, resolve and accept that candidate to examine completion and import edits. In the recorded failure, the candidate was absent, so these dependent actions could not be performed.
7. For the independent comparison, open alias_client.py and invoke suggestions immediately after AliasWidget.rea: line 2, column 16, equivalent to zero-based position [1,15]. The recorded ready Method completion worked; this is supporting context, not another reported failure.

Saved entry file: `main.py`.

## Expected behavior
At main.py position [0,17], auto-import completion should offer PublicWidget as a Class exported from widgets.
The candidate should support resolution and acceptance, completing PublicWid to PublicWidget and adding `from widgets import PublicWidget`.

## Actual behavior
On released Pylance 2026.3.1, the completion request returned an empty, complete list with no PublicWidget candidate in either recorded program mode.
The editor suggestion widget was also absent at the corresponding cursor position in both modes.
Because no candidate was available, candidate-dependent resolution, acceptance, and import-edit checks did not run. No separate failure of those operations is claimed.

## Environment
- Target version: 2026.3.1
- Public availability at report preparation: This version is published on Visual Studio Marketplace (checked 2026-12-02 20:39 UTC).
- Observed Pylance version: 2026.3.1
- Build availability: 2026.3.1 is published on Visual Studio Marketplace, according to the supplied lookup checked on 2026-12-02 at 20:39 UTC.
- VS Code version: unknown (not recorded)
- Python version: unknown (not recorded)
- Operating system: unknown (not recorded)

## Evidence and limitations
This report uses saved test results and a public copy of the retained repro. Verification was not rerun. Any privacy or portability changes to the public copy are listed below.

This public copy was prepared from saved evidence. It was not freshly executed, and the reported observations are from the saved runs.
The supplied files referenced widgets but did not include its implementation or dependency declaration. The prepared copy adds a minimal local widgets package that re-exports Widget as PublicWidget and supplies a static ready() -> bool method. This reconstructs the recorded interface, not the original missing implementation; reproduction with these added supporting files has not been established.
The workspace settings now explicitly declare the recorded analysis options without introducing a machine-specific interpreter path. The original main.py and alias_client.py contents are unchanged.
The saved runs covered enableAsyncProgram=false and enableAsyncProgram=true, restoring the fixture before applying each mode and reopening main.py. The exact configuration key for that mode control was not supplied, so the public settings do not invent one.
The saved comparison reproduced the missing candidate and missing suggestion widget on both compared builds. The recorded result was not identified as a regression specific to the compared change and was not reclassified as a pass.
Independent completion of AliasWidget.rea produced ready as a Method in both recorded modes. Its resolved signature was `def ready() -> bool`, with no additional import edit. The recorded asynchronous completion edit replaced only zero-based range [1,12] through [1,15].
.vscode/settings.json was adjusted for public sharing; the original saved file was not changed or rerun.
widgets/__init__.py was adjusted for public sharing; the original saved file was not changed or rerun.
widgets/_widget.py was adjusted for public sharing; the original saved file was not changed or rerun.
