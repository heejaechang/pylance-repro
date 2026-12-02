Issue: https://github.com/microsoft/pylance-release/issues/8336

## Saved failed scenarios
- Imported function inference and complete argument diagnostics across ordered external launch A-B-A writes, compared with approved baseline

## Reproduction steps
1. Open the prepared folder as a VS Code workspace. Keep main.py and provider.py together at the workspace root, alongside requirements.txt and .vscode/settings.json.
2. Use Pylance 2026.3.1 for the recorded public-version comparison. This version was confirmed published on Visual Studio Marketplace at report preparation.
3. Create a local Python environment with `python -m venv .venv`. Using that environment's Python interpreter, run `python -m pip install -r requirements.txt`, then select the environment in VS Code.
4. Configure the external server using the recorded values: pyreflyVersion = 1.4.1, typeServerExecutable pointing to the installed environment's Pyrefly executable, and executable arguments ["tsp"]. Resolve the executable locally rather than copying an absolute path from another machine.
5. Keep the supplied workspace settings: `python.analysis.diagnosticsSource` = `Pylance + Pyrefly` and `python.analysis.typeCheckingMode` = `standard`. Confirm these are the effective settings; the saved checks initially encountered type checking set to off.
6. Open main.py. It imports choose_label from provider.py and contains both `choose_label(7)` and `choose_label("wrong")`. Hover over choose_label and inspect the complete diagnostic inventory for the file.
7. Change `choose_label("wrong")` to `choose_label("wrong_value")` and save. Inspect the complete diagnostic inventory again. In the saved check, this real edit advanced the open document to version 2.
8. As a comparison, change `python.analysis.diagnosticsSource` to `Pylance`. Inspect the same call and hover again. The saved built-in Pylance state reported reportArgumentType while retaining the correct signature.
9. For the additional recorded transition scenario, re-enable external diagnostics and select executable A, a byte-identical executable alias B, then executable A again through ordered settings writes, without external-readiness waits between writes. Inspect hover immediately after the transition and again after it recovers, and inspect the complete external diagnostic inventory. The missing diagnostics were already observed before this sequence.

Saved entry file: `main.py`.

## Expected behavior
With external diagnostics enabled and typeCheckingMode explicitly set to standard, `choose_label("wrong")` should produce an argument-type error because provider.py declares the parameter as int.
After saving the replacement string `"wrong_value"`, the argument-type error should remain and diagnostics should reflect the current document.
Hover should show `def choose_label(value: int) -> str`. After the A-B-A transition settles, the invalid call should still be diagnosed.

## Actual behavior
With `Pylance + Pyrefly`, the complete diagnostic inventory was empty even though hover correctly showed `def choose_label(value: int) -> str`. Explicitly changing the effective typeCheckingMode from off to standard did not restore the missing error.
The saved edit from `"wrong"` to `"wrong_value"` advanced the document to version 2, but the complete inventory remained empty. Recorded diagnostic responses still referred to version 0 rather than the edited document.
Switching diagnosticsSource to Pylance produced the expected reportArgumentType diagnostic for the same fixture, with correct hover.
After the ordered A-B-A executable selection, hover eventually recovered the original signature, but the complete external diagnostic inventory remained empty.
The missing external diagnostics occurred on both compared builds, including Pylance 2026.3.1. The completed comparison did not identify this as a regression between those builds.

## Environment
- Target version: 2026.3.1
- Public availability at report preparation: This version is published on Visual Studio Marketplace (checked 2026-12-02 20:38 UTC).
- Observed Pylance version: 2026.3.1; the exact version of the other compared build is unknown (not recorded)
- Build availability: 2026.3.1 was published on Visual Studio Marketplace, checked 2026-12-02 at 20:38 UTC. Public availability of the other compared build is unknown (not recorded).
- VS Code version: unknown (not recorded)
- Python version: unknown (not recorded)
- Operating system: unknown (not recorded)

## Evidence and limitations
This report uses saved test results and a public copy of the retained repro. Verification was not rerun. Any privacy or portability changes to the public copy are listed below.

This public copy was prepared from completed saved evidence. It has not been freshly tested, and no new reproduction or verification claim is made.
The original provider.py was absent from the supplied files. The added implementation preserves the recorded int parameter and str return annotation; its body is a minimal reconstruction, not recovered original source.
requirements.txt declares Pyrefly 1.4.1 using the public dependency name. The saved checks used a separately provisioned executable; matching the package name and version does not establish binary equivalence or public package availability.
The workspace settings now select external diagnostics and standard type checking rather than the final built-in Pylance comparison state. No machine-specific interpreter or executable path is embedded; executable selection is part of local reproduction setup.
The saved external states initially had typeCheckingMode off. The failure persisted after standard was explicitly applied and its effective workspace value confirmed.
A bounded wait for the expected bad-argument diagnostic timed out. This was not a pending LSP request, and the empty inventory is not claimed to establish external diagnostic readiness.
The initial failure preceded the A-B-A sequence, so changed-code causality was not established. The recorded result is an observed failure of the tested external configuration, not a confirmed attribution to a particular product component.
The saved A-B-A sequence used executable aliases with identical hashes. Exact original settings-write payloads were not supplied; the sequence above describes the recorded operation without claiming to reconstruct those payloads.
Immediate transition hover was empty on both compared builds, then recovered. This transient observation is not presented as a separate persistent hover defect.
Settings transitions restarted Pylance, so no same-lifecycle overlap of pending generations was demonstrated.
The 2026.3.1 comparison recorded an external server exit with code 10 and automatic recreation around A-B-A. Those transitions were not attributed to changes in the other build.
.vscode/settings.json was adjusted for public sharing; the original saved file was not changed or rerun.
provider.py was adjusted for public sharing; the original saved file was not changed or rerun.
requirements.txt was adjusted for public sharing; the original saved file was not changed or rerun.
