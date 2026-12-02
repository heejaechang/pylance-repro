Issue: https://github.com/microsoft/pylance-release/issues/8331

## Saved failed scenarios
- Dismiss a hover in the same live document, move caret and request fresh complete callable and typed-member information without restart or edits.

## Reproduction steps
1. Open the prepared folder containing consumer.py, model.py, requirements.txt, and .vscode/settings.json. Important: model.py is a reconstruction of the recorded interface, not the original fixture; reproduction with this replacement has not been established.
2. Use the recorded environment: Python 3.13.14, Pylance 2026.3.1, and an external Pyrefly 1.4.1 type-server backend. requirements.txt declares the recorded backend dependency, but the original backend connection configuration was not supplied. The included VS Code settings alone do not configure that connection.
3. Inspect model.py: Envelope declares name: str and count: int. Open consumer.py, which obtains value through build() and accesses both fields. Keep both documents unchanged throughout the sequence.
4. Request hover on render in consumer.py at line 3, column 21, using one-based coordinates. Record the full signature. The saved initial result was render(self: Self@Envelope, prefix: str, repeat: int = 1) -> str.
5. Move the caret to line 7, column 10. Dispatch editor.action.showHover without waiting for completion, press Escape, then move the caret to line 5, column 21. Confirm the caret position. Do not edit documents or restart the editor or language server.
6. Request a fresh hover on render at line 3, column 21. In the saved sequence, its complete result remained identical to the initial hover.
7. Request member completion at zero-based line 4, character 20, immediately after value. on the member assignment. The saved completion included name, count, render, and weights. Request signature help for weights at zero-based line 3, character 38; the saved signature was (scale: float) -> list[float].
8. Independently request hover on name at one-based line 5, column 22, and count at line 6, column 21. Compare the displayed field types with the explicit str and int annotations in model.py.
9. Inspect the complete diagnostic lists for consumer.py and model.py and confirm neither document changed. The saved diagnostic lists were empty, and consumer.py remained at document version 1.

Saved entry file: `consumer.py`.

## Expected behavior
Hovering value.name displays str, matching Envelope.name: str.
Hovering value.count displays int, matching Envelope.count: int.

## Actual behavior
The saved field hover for value.name displayed Any instead of str.
The saved field hover for value.count displayed Any instead of int.

## Environment
- Target version: 2026.3.1
- Public availability at report preparation: This version is published on Visual Studio Marketplace (checked 2026-12-02 20:27 UTC).
- Observed Pylance version: 2026.3.1
- Build availability: 2026.3.1 is published on Visual Studio Marketplace; availability checked 2026-12-02 20:27 UTC.
- VS Code version: unknown (not recorded)
- Python version: 3.13.14
- Operating system: unknown (not recorded)

## Evidence and limitations
This report uses saved test results and a public copy of the retained repro. Verification was not rerun. Any privacy or portability changes to the public copy are listed below.

The original model.py was absent from the supplied files. The added model.py reconstructs only the recorded class name, field annotations, method signatures, and factory interface. Its constructor and method bodies use harmless sample values and are not saved test evidence. This replacement makes consumer.py self-contained, but may not reproduce the observed hover behavior.
The saved environment used an external Pyrefly 1.4.1 type-server backend. requirements.txt pins that recorded dependency without machine-specific paths. Backend launch and connection settings were not retained, so the public copy cannot reconstruct that configuration. Behavior with the default backend was not established.
The field-type failure occurred on both recorded builds, including Pylance 2026.3.1. The saved comparison did not establish a regression. The other build's installed version was not recorded.
The hover label differed between builds: one displayed property and the other variable. Both reported Any for the two fields.
No initial field hover control was captured. The evidence does not establish that dismissing hover caused the incorrect types, that an internal operation was canceled, or that a cache changed. Attribution to Pylance versus the external backend was not established.
Callable hover consistency, member completion, signature help, and liveness checks passed. Both diagnostic inventories were empty, both source documents were unchanged, and the complete render hover was identical before and after the sequence.
The public copy was prepared from saved evidence only. No tests were rerun, and the reconstructed supporting file and dependency declaration were not freshly tested. The supplied consumer.py and portable VS Code setting were preserved unchanged.
model.py was adjusted for public sharing; the original saved file was not changed or rerun.
requirements.txt was adjusted for public sharing; the original saved file was not changed or rerun.
