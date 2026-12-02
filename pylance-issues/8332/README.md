Issue: https://github.com/microsoft/pylance-release/issues/8332

## Saved failed scenarios
- Inspect aliased callable signature, its ordered tuple return, then first-element str completions.

## Reproduction steps
1. Open the supplied repro folder in VS Code with the Microsoft Python and Pylance extensions enabled. The recorded baseline used Pylance 2026.3.1, which was published on Visual Studio Marketplace at report preparation.
2. Prepare a workspace-local environment: run `python -m venv .venv`, then `.\.venv\Scripts\python.exe -m pip install -r requirements.txt` on Windows. The dependency declaration pins the recorded Pyrefly version, 1.4.1; its public package availability was not established by the saved evidence.
3. Run `Python: Select Interpreter` and select the environment created in `.venv`.
4. Use the supplied `.vscode/settings.json`, which selects `Pylance + Pyrefly` and pins `python.analysis.pyreflyVersion` to `1.4.1`. Allow the external type server to initialize before requesting language features.
5. Open `main.py` without modifying it. `transform` declares a `tuple[str, int]` return, `chosen = transform` aliases the callable, and `converted = chosen(b"qa", 2, suffix="!")` invokes that alias.
6. On line 5, column 30, request signature help. The saved check invoked `vscode.executeSignatureHelpProvider` at zero-based position `(4, 29)`. Inspect the return annotation as well as the positional-only parameter, defaulted count, and keyword-only suffix.
7. Hover over `converted` on line 5, column 5. Inspect whether its type retains the annotated ordered tuple.
8. Keeping the file unchanged, request completions on line 6, column 24, immediately after `converted[0].` and before `upper()`. The saved check invoked `vscode.executeCompletionItemProvider` at zero-based position `(5, 23)` with trigger `.`. This completes the recorded signature-help, hover, and completion request order; completion was not a failed assertion.

Saved entry file: `main.py`.

## Expected behavior
Signature help for `chosen` should retain the annotated return type: `(data: bytes, /, count: int = 1, *, suffix: str = "") -> tuple[str, int]`.
Hovering over `converted` should show `tuple[str, int]`, retaining `str` as the first element and `int` as the second, rather than reducing the result to `Any`.

## Actual behavior
Signature help returned `(data: bytes, /, count: int = 1, *, suffix: str = "") -> Any`. The parameter types, positional-only slash, defaults, and keyword-only star were preserved, but the annotated tuple return was replaced with `Any`.
Hovering over `converted` returned `(variable) converted: Any` instead of the annotated ordered tuple. Both return-type mismatches were recorded in the candidate and the 2026.3.1 baseline.

## Environment
- Target version: 2026.3.1
- Public availability at report preparation: This version is published on Visual Studio Marketplace (checked 2026-12-02 20:27 UTC).
- Observed Pylance version: 2026.3.1 (recorded baseline; exact candidate version unknown)
- Build availability: 2026.3.1 was published on Visual Studio Marketplace, according to the recorded lookup on 2026-12-02 at 20:27 UTC. Candidate build availability was not recorded.
- VS Code version: unknown (not recorded)
- Python version: unknown (not recorded)
- Operating system: unknown (not recorded)

## Evidence and limitations
This report uses saved test results and a public copy of the retained repro. Verification was not rerun. Any privacy or portability changes to the public copy are listed below.

The saved comparison classified both incorrect return-type assertions as baseline-reproduced and suppressed them from regression findings. It did not identify a candidate-specific regression or establish which integration component caused the behavior.
The recorded environment used Pyrefly 1.4.1. The public copy replaces machine-specific executable selection with a portable version setting and a public package declaration. Public availability of that exact Pyrefly version was not recorded.
The supplied settings selected Pylance alone, while the completed check explicitly enabled Pylance + Pyrefly. The public settings now reflect the recorded integration mode. The Python source is unchanged and requires no third-party imports.
The final completion response included `upper` and `split` and reported `isIncomplete: true`; those completion assertions did not fail. The incidental diagnostics snapshot was empty.
The saved requests used the unchanged document, with no edits or cancellation, in signature-help, hover, then completion order.
This public copy was prepared from completed saved evidence. The portable setup and its behavior have not been freshly tested; the recorded Python, VS Code, and operating-system versions were not available.
.vscode/settings.json was adjusted for public sharing; the original saved file was not changed or rerun.
requirements.txt was adjusted for public sharing; the original saved file was not changed or rerun.
