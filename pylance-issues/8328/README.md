Issue: https://github.com/microsoft/pylance-release/issues/8328

## Saved failed scenarios
- Dispatch hover, edit two importing files A to B, query current B, restore A in the same live editor, and compare fresh callable and member results.

## Reproduction steps
1. Use the supplied folder as the workspace root, retaining model.py, consumer.py, .vscode/settings.json, and requirements.txt. The Python files contain the original revision A fixture; no application dependencies beyond Python are required.
2. Prepare a Python environment with `python -m venv .venv`. Using that environment's interpreter, run `python -m pip install -r requirements.txt` to install the public Pyrefly backend package. The recorded backend version is unknown, so this is a portable setup rather than an exact backend-version reconstruction.
3. Open the folder in VS Code with the Microsoft Python and Pylance extensions installed. The recorded Pylance version is 2026.3.1. Use `Python: Select Interpreter` to select the environment containing Pyrefly.
4. Keep the supplied workspace setting `"python.analysis.diagnosticsSource": "Pylance + Pyrefly"` enabled so the reproduction uses the external Pyrefly Type Server Protocol backend rather than Pylance alone.
5. Open model.py and consumer.py without changing their contents. In model.py, Envelope declares `name: str = 'ready'` and `count: int = 7`, and `build() -> Envelope` returns an Envelope instance.
6. In consumer.py, hover over `name` in `member: str = value.name`, at line 5, column 22 using one-based coordinates. Compare the hover type with the explicit `str` annotation in model.py.
7. Hover over `count` in `count: int = value.count`, at line 6, column 21 using one-based coordinates. Compare the hover type with the explicit `int` annotation in model.py.
8. For context, also hover over `render` and `weights` in consumer.py. The saved observations retained their complete callable signatures while the two annotated field hovers showed Any; the reported failure is the field-hover mismatch, not a missing callable signature.

Saved entry file: `consumer.py`.

## Expected behavior
Hovering over `value.name` in consumer.py reports str, matching Envelope.name's explicit annotation.
Hovering over `value.count` in consumer.py reports int, matching Envelope.count's explicit annotation.
After restoring the original model.py and consumer.py in the same editor session, those field hovers still reflect the original str and int annotations.

## Actual behavior
In the original revision A fixture, the hover at consumer.py line 5, column 22 reported Any for `value.name`, despite the explicit str annotation.
The hover at consumer.py line 6, column 21 reported Any for `value.count`, despite the explicit int annotation.
The same field-hover mismatch was observed on both recorded builds, initially and after restoring revision A through editor edits in the same session. The recorded comparison did not identify this as a regression between those builds.
Annotated field hovers also remained Any in the repaired revision B observations. Complete callable signatures and current member inventories were available, so the recorded failure was not a general loss of imported class information.

## Environment
- Target version: 2026.3.1
- Public availability at report preparation: This version is published on Visual Studio Marketplace (checked 2026-12-02 19:15 UTC).
- Observed Pylance version: 2026.3.1
- Build availability: 2026.3.1 is published on Visual Studio Marketplace; availability lookup recorded at 2026-12-02 19:15 UTC.
- VS Code version: unknown (not recorded)
- Python version: unknown (not recorded)
- Operating system: unknown (not recorded)

## Evidence and limitations
This report uses saved test results and a public copy of the retained repro. Verification was not rerun. Any privacy or portability changes to the public copy are listed below.

Prepared from completed saved evidence only. The public copy and its portability adjustments have not been freshly tested.
The saved observations used a verified external Pyrefly Type Server Protocol backend. Its version, executable selection, and exact interpreter version were not supplied. The observations do not isolate responsibility between Pylance and Pyrefly.
The supplied workspace settings selected Pylance alone. The public copy changes diagnosticsSource to `Pylance + Pyrefly` to express the backend configuration described in the saved evidence, without retaining any machine-specific executable path.
requirements.txt was added to declare the public Pyrefly backend dependency. It is intentionally unpinned because no recorded backend version was supplied; installing it may select a different version from the one used for the saved observations.
The saved sequence dispatched a hover, edited model.py and then consumer.py from A to B, queried B, and restored model.py and then consumer.py without restarting. The exact B source was not supplied, so no replacement B fixture or speculative editing sequence is included. The attached original A fixture already exhibited the reported field-hover mismatch.
One intermediate editor-typing attempt introduced malformed B indentation and Pyrefly parse errors. The resulting intermediate Any callable hovers are not reported as product failures. The saved observations distinguish those results from the repaired B and restored A results.
After restoration, the render hover matched its original text, weights retained its complete callable signature, and the original member inventory returned. Final model.py and consumer.py diagnostic inventories were empty. The saved evidence therefore does not show a persistent callable-consistency failure or establish interruption as the cause of the field-hover mismatch.
.vscode/settings.json was adjusted for public sharing; the original saved file was not changed or rerun.
requirements.txt was adjusted for public sharing; the original saved file was not changed or rerun.
