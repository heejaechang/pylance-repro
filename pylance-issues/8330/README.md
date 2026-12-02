Issue: https://github.com/microsoft/pylance-release/issues/8330

## Saved failed scenarios
- Hover two independently specialized generic methods, hover their union result, then complete a concretely specialized str result.

## Reproduction steps
1. Open the prepared folder containing main.py, requirements.txt, and .vscode\settings.json in VS Code with the Python and Pylance extensions. Pylance 2026.3.1 is the published version recorded as exhibiting this behavior.
2. Create a virtual environment using `python -m venv .venv`, activate it using your platform's activation command, and install the declared backend using `python -m pip install -r requirements.txt`. The fixture uses Python 3.10+ union syntax; the original Python version was not recorded.
3. Select the virtual environment with Python: Select Interpreter. Set `python.analysis.pyreflyVersion` to the Pyrefly executable installed in that environment. This machine-specific executable path is intentionally not embedded in the public settings.
4. Use the supplied workspace settings: `python.analysis.diagnosticsSource` is `Pylance + Pyrefly`, and `python.analysis.enableAsyncProgram` is true. The saved session used Pyrefly 1.4.1 and recorded successful backend initialization.
5. Open main.py without changing its contents. Request a hover over `get` in `text = text_box.get()` at one-based line 18, column 18. The receiver is explicitly declared as `Box[str]`.
6. Next, request a hover over `get` in `number = number_box.get()` at one-based line 19, column 22. The receiver is explicitly declared as `Box[int]`. Compare both displayed return types with their concrete receiver specializations.
7. For the recorded comparison context, next hover over `value` at one-based line 17, column 3, in `value = mixed.get()`.
8. Finally, request completion immediately after `text.` in the existing `capital = text.upper()` expression. The saved call was `vscode.executeCompletionItemProvider` at zero-based line 19, character 15, with trigger character `.`. This completion observation was supporting context, not another failure.

Saved entry file: `main.py`.

## Expected behavior
Hovering over `text_box.get` shows a method return type specialized to `str`.
Hovering over `number_box.get` shows a method return type specialized to `int`.

## Actual behavior
Both method hovers in the comparison build returned `(method) def get(self: Self@Box) -> T@get`, leaving the return type unresolved instead of displaying the respective `str` and `int` specializations.
Pylance 2026.3.1 exhibited the same specialization failure: both method hovers returned `(method) def get(self: Self@Box) -> T`.

## Environment
- Target version: 2026.3.1
- Public availability at report preparation: This version is published on Visual Studio Marketplace (checked 2026-12-02 20:27 UTC).
- Observed Pylance version: 2026.3.1 (recorded baseline); comparison build version unknown (not recorded)
- Build availability: 2026.3.1 is published on Visual Studio Marketplace, according to the availability lookup recorded on 2026-12-02. Comparison build availability: unknown (not recorded).
- VS Code version: unknown (not recorded)
- Python version: unknown (not recorded)
- Operating system: unknown (not recorded)

## Evidence and limitations
This report uses saved test results and a public copy of the retained repro. Verification was not rerun. Any privacy or portability changes to the public copy are listed below.

The saved comparison observed the failure on both builds and did not identify it as a regression. Both used the same interpreter, Pyrefly 1.4.1 executable, settings, unchanged fixture, and ordered provider calls.
The recorded configuration combined Pylance and Pyrefly with asynchronous analysis enabled. These observations do not establish which component owns the hover behavior.
The `value` hover correctly displayed `value: int | str`. Completion included `upper` and `split`, satisfying the recorded positive-member expectation, but returned `isIncomplete: true`; no complete completion inventory is claimed.
The saved complete diagnostics snapshot was empty, and main.py remained at document version 1. No diagnostic failure is reported.
The public settings restore the recorded diagnostics source and asynchronous-analysis setting. The environment-specific backend path is omitted and must be selected for the local installation.
requirements.txt declares the recorded Pyrefly version using its public package name. Availability of a matching public package was not established by the supplied evidence.
The public copy preserves main.py unchanged and was prepared from saved evidence, not freshly executed.
.vscode/settings.json was adjusted for public sharing; the original saved file was not changed or rerun.
requirements.txt was adjusted for public sharing; the original saved file was not changed or rerun.
