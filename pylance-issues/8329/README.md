Issue: https://github.com/microsoft/pylance-release/issues/8329

## Saved failed scenarios
- Repeated suggestion dismissal/edit pressure followed by fresh uncanceled complete callable, finite member inventory and typed-field requests.

## Reproduction steps
1. Open the prepared folder containing consumer.py, model.py, requirements.txt, and .vscode/settings.json. The supporting model.py reconstructs the recorded type declarations; it is not the original fixture.
2. Use Python 3.13.14 and install the declared dependency with `python -m pip install -r requirements.txt`.
3. Use Pylance with Pyrefly 1.4.1 configured as its external Type Server Protocol backend. The saved settings retain `python.analysis.diagnosticsSource: "Pylance"`, but do not include the backend launch or selection configuration; installing the Python package alone does not establish that this backend is active.
4. Open consumer.py in its supplied eight-line form. Hover the attribute name in `member: str = value.name` at line 5, column 22, and the attribute count in `count: int = value.count` at line 6, column 21. Compare the hover types with the declarations in model.py.
5. Append these temporary typed-field probes after `# churn`, save, and hover field_00 and field_47:
```python
first: str = value.field_00
last: str = value.field_47
```
These assignments provide the first/last field accesses described in the saved evidence; their original assignment text was not supplied.
6. Remove the two temporary probe lines and save, restoring consumer.py exactly to its supplied initial contents. Request fresh hovers for value.name and value.count.

Saved entry file: `consumer.py`.

## Expected behavior
The hover for value.name reports str, and the hover for value.count reports int, matching the model declarations.
The hovers for value.field_00 and value.field_47 report str, matching their explicit annotations.

## Actual behavior
In the saved observations, value.name and value.count hovered as Any while the source was valid after repair.
The temporary value.field_00 and value.field_47 accesses also hovered as Any despite their recorded str annotations. Model and consumer diagnostic inventories were empty after repair.
After removing the temporary accesses and restoring the entire initial consumer text exactly, fresh name and count hovers still returned Any.

## Environment
- Target version: 2026.3.1
- Public availability at report preparation: This version is published on Visual Studio Marketplace (checked 2026-12-02 20:00 UTC).
- Observed Pylance version: 2026.3.1
- Build availability: 2026.3.1 is published on Visual Studio Marketplace, checked 2026-12-02 20:00 UTC. The saved checks used candidate and comparison builds; equivalence of those artifacts to the Marketplace package was not recorded.
- VS Code version: unknown (not recorded)
- Python version: 3.13.14
- Operating system: unknown (not recorded)

## Evidence and limitations
This report uses saved test results and a public copy of the retained repro. Verification was not rerun. Any privacy or portability changes to the public copy are listed below.

Prepared from completed saved evidence only. The public copy has not been freshly tested.
The original model.py was not supplied. The added model.py is a standalone supporting reconstruction with exactly field_00 through field_47, name: str, count: int, and the recorded render and weights signatures. Its defaults, method bodies, and build implementation are harmless supporting choices, not recovered original code. Reproduction of the saved mismatch with this reconstruction is not established.
The original consumer.py and supplied settings are unchanged. requirements.txt declares the recorded Pyrefly version without an interpreter-specific path. Exact external-backend launch and selection settings were absent and have not been guessed.
The typed-field mismatch occurred on both saved builds. On the comparison build, name and count already returned Any before the edit sequence. The evidence does not establish a newly introduced regression or a churn-induced failure.
The recorded pressure sequence delivered eight suggestion-trigger, Escape, End/type, and save cycles without awaiting completion contents. These were not purely nonsemantic edits: one observed line became `xxxx# churnxxxx`, and the unknown-name diagnostic for xxxx was expected for that text. Reported field comparisons exclude invalid intermediate source and were taken after repairs.
The comparison run did not naturally produce the same intermediate edit layout and used disclosed editor-range repairs. One incorrect repair temporarily left `namexx`; that intermediate hover was excluded from the field comparison.
Callable consistency and member inventory were not failures: fresh completions retained all 48 fields plus name, count, render, and weights; weights signature help returned `(scale: float) -> list[float]`; and the complete render hover was unchanged after restoring the initial consumer text.
model.py was adjusted for public sharing; the original saved file was not changed or rerun.
requirements.txt was adjusted for public sharing; the original saved file was not changed or rerun.
