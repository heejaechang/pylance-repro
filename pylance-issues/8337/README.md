Issue: https://github.com/microsoft/pylance-release/issues/8337

## Saved failed scenarios
- Complete fet in the middle of api.fet_tail and accept fetch_value normally

## Reproduction steps
1. Open the prepared folder in VS Code with the Python and Pylance extensions enabled. Keep api.py and main.py together, and retain the supplied .vscode/settings.json. The prepared Python files require no third-party packages.
2. Select a Python interpreter for the workspace. The interpreter version used in the saved checks was not recorded.
3. Open main.py with its supplied contents:
```python
from api import Api
api = Api()
result = api.fet_tail
```
4. On the third line, place the caret immediately after fet and before _tail: `result = api.fet|_tail`. This is zero-based position [2, 16], or line 3, column 17.
5. Request completions through the editor's suggestion widget, select fetch_value, and press Enter to accept it normally. Do not manually delete _tail or replace the identifier.
6. Inspect the resulting third line, hover over the completed attribute, and inspect its diagnostic in the Problems view.

Saved entry file: `main.py`.

## Expected behavior
Accepting fetch_value replaces the complete member identifier, producing exactly `result = api.fetch_value`, without the trailing _tail.
The completed access resolves to Api.fetch_value rather than Unknown and does not produce reportAttributeAccessIssue.

## Actual behavior
The saved checks recorded `result = api.fetch_value_tail`: accepting the suggestion retained _tail.
Hover showed Unknown for the resulting attribute.
The resulting attribute access produced reportAttributeAccessIssue.

## Environment
- Target version: 2026.3.1
- Public availability at report preparation: This version is published on Visual Studio Marketplace (checked 2026-12-02 20:39 UTC).
- Observed Pylance version: 2026.3.1
- Build availability: 2026.3.1 is published on Visual Studio Marketplace; availability lookup recorded on 2026-12-02 at 20:39 UTC.
- VS Code version: unknown (not recorded)
- Python version: unknown (not recorded)
- Operating system: unknown (not recorded)

## Evidence and limitations
This report uses saved test results and a public copy of the retained repro. Verification was not rerun. Any privacy or portability changes to the public copy are listed below.

The same failed check was recorded for both compared builds in both synchronous and asynchronous modes. The saved comparison did not identify this behavior as a newly introduced regression.
The saved environment lists Pylance 2026.3.1, but separate installed version identifiers for the compared builds were not recorded. Marketplace availability describes that version, not the publication status of every compared build.
The selected files omitted the original api.py. The public copy adds a minimal Api class with fetch_value to supply the recorded import and completion target. Its string return value is a harmless placeholder, not a reconstruction of the original implementation.
The supplied main.py and workspace settings are unchanged. The added supporting file uses no private paths, credentials, or external dependencies.
This report preserves previously completed failure observations. The prepared public copy, including the reconstructed supporting file, has not been run or freshly verified.
api.py was adjusted for public sharing; the original saved file was not changed or rerun.
