Issue: https://github.com/microsoft/pylance-release/issues/8327

## Saved failed scenarios
- Refresh native startup roots across the same real separate Pylance TSP processes and assess the exact disposed-server forwarding error against baseline.

## Reproduction steps
1. Use VS Code with the Python and Pylance extensions and a Python 3.15 interpreter supporting native .start entry points. The recorded fixture used Python 3.15.0b3; its exact interpreter artifact was not supplied. In the following Windows command examples, `python` denotes the chosen Python 3.15 interpreter.
2. From the public repro directory, create a dedicated environment outside the workspace: `python -m venv --without-pip ..\native-startup-repro-env`. No third-party Python packages are required.
3. Run `..\native-startup-repro-env\Scripts\python.exe -B .\prepare_repro.py install`. This installs the supporting hook and both package roots into the external environment, and initializes `qa_roots.start` to exactly `qa_native_roots:use_a\n`. Root A provides an integer-returning `qa_tsp_pkg.value` and `qa_only_a`; root B provides a string-returning `qa_tsp_pkg.value` and no `qa_only_a`.
4. Open only the public repro directory as the VS Code workspace and select the external environment's interpreter. Retain the supplied workspace settings: asynchronous analysis, external type server, separate background-process setting, empty extraPaths, disabled autoSearchPaths, and workspace diagnostics. Leave main.py and removed.py unchanged throughout the root switch.
5. Record the existing profile-local User setting for `python.analysis.enableEditableInstalls`, including whether it is absent, then set it to false in User settings rather than workspace settings. The saved run used this supported scope for the machine-scoped setting.
6. Start analysis and retain the same VS Code/Pylance session throughout the mutation. Open the Pylance output channel. For comparison with the saved evidence, capture actual foreground and background TSP process identities, including creation times, and watched-file message delivery. Confirm separate running processes rather than relying only on configuration flags. The original TSP message-logging toggle was not included in the supplied configuration.
7. Before changing anything, run `..\native-startup-repro-env\Scripts\python.exe -B -c "import qa_tsp_pkg; print(qa_tsp_pkg.__file__); print(type(qa_tsp_pkg.value()).__name__, qa_tsp_pkg.value())"` to inspect native root A selection. In main.py, inspect the hover for `observed` and the definition of `value`; the saved initial observations were int and a definition in root A.
8. Change only the installed startup-file contents by running `..\native-startup-repro-env\Scripts\python.exe -B .\prepare_repro.py use_b`. The helper prints the resulting startup entry, SHA-256, and modification timestamp. It writes exactly `qa_native_roots:use_b\n` without modifying the hook, package sources, consumers, interpreter selection, or editor session. Do not restart Pylance or request manual reanalysis.
9. Run the native-origin command from the earlier step again in a fresh Python process. The saved native result selected root B and returned the string `from B`.
10. During the startup-file update, look for the exact diagnostic `Type server is disposed. Cannot forward notification: workspace/didChangeWatchedFiles`. Where message tracing is available, correlate it with the changed qa_roots.start event, watched-file change type 2, and adjacent delivery to the active background and foreground TSP processes. Check that their process identities remain unchanged.
11. Inspect main.py and removed.py without editing either file. Preserve these semantic observations separately from the forwarding diagnostic: the saved candidate observation changed the hover to str and the definition to root B, and added reportMissingImports for qa_only_a. These were successful propagation results, not additional failures.
12. Restore the startup entry with `..\native-startup-repro-env\Scripts\python.exe -B .\prepare_repro.py use_a`. Restore the original User setting, removing it if originally absent, and close only the session created for this reproduction.

Saved entry file: `main.py`.

## Expected behavior
Changing the native startup entry from root A to root B should deliver the watched-file notification to the active type servers without attempting forwarding through a disposed server or emitting the disposed-server forwarding diagnostic.
The update should occur within the existing session, without changing consumers, switching interpreters, restarting Pylance, or requesting manual reanalysis.

## Actual behavior
The saved candidate and baseline observations both recorded `Type server is disposed. Cannot forward notification: workspace/didChangeWatchedFiles` during the accepted qa_roots.start mutation, not during cleanup.
The baseline observation showed the changed startup file in the language-client watched-file batch. Immediately after the diagnostic, that same batch reached the active background TSP, and the foreground TSP also recorded receipt. The foreground and background process identities remained unchanged.
The saved comparison classified the check as failed on both builds, not as a candidate-build regression. The diagnostic alone did not establish lost updates.

## Environment
- Target version: 2026.3.1
- Public availability at report preparation: This version is published on Visual Studio Marketplace (checked 2026-12-02 01:21 UTC).
- Observed Pylance version: 2026.3.1 (recorded environment version; exact candidate and baseline build versions were not separately supplied)
- Build availability: 2026.3.1 is published on Visual Studio Marketplace, according to the lookup recorded at 2026-12-02 01:21 UTC. Equivalence between that published package and the exact tested artifacts is not established.
- VS Code version: unknown (not recorded)
- Python version: 3.15.0b3 (recorded original fixture interpreter)
- Operating system: unknown (not recorded)

## Evidence and limitations
This report uses saved test results and a public copy of the retained repro. Verification was not rerun. Any privacy or portability changes to the public copy are listed below.

This reports an observed forwarding diagnostic, not a confirmed product defect or user-visible regression. The saved notes established no lost current update, failed hover, or crash.
The candidate observation was retained from the completed run rather than replayed during the baseline comparison.
Semantic propagation passed in the saved candidate observation: observed changed from int to str, the definition moved from root A to root B, and native origins agreed. In unchanged removed.py, the previous unused-import Hint was replaced by Pylance Error reportMissingImports for qa_only_a at the recorded zero-based range [0,7]-[0,16]. These are context, not reported failures.
The supplied repro files contained only the consumers and workspace settings. The added hook and package sources reconstruct the described fixture; they are not the original hook implementation. Root A uses the harmless integer 1 because its concrete integer value was not recorded. Root B retains the recorded string value `from B`.
The public setup uses a dedicated external virtual environment and standard-library-only installation helper instead of private interpreter paths or undeclared external packages. The original consumer files and workspace settings are unchanged. The helper normalizes the startup file to UTF-8 with LF line endings.
The original session was launched headlessly with profile reuse and TSP message logging. Its controller, launch configuration, exact logging toggle, and tested build artifacts were not supplied. The public steps describe an editor-based attempt and do not claim controller or host equivalence.
The command examples use Windows executable paths for usability; they are not evidence of the original host operating system. The supporting Python files derive installation paths from the selected environment.
The public copy was prepared from saved evidence and was not freshly tested. No product tests, editor sessions, or verification runs were launched during preparation.
Local-only or unrelated editor settings were omitted from the portable copy.
prepare_repro.py was adjusted for public sharing; the original saved file was not changed or rerun.
support/qa_native_roots.py was adjusted for public sharing; the original saved file was not changed or rerun.
A generated non-source/config file was excluded from the public repro.
support/roots/a/qa_tsp_pkg/__init__.py was adjusted for public sharing; the original saved file was not changed or rerun.
support/roots/a/qa_only_a.py was adjusted for public sharing; the original saved file was not changed or rerun.
support/roots/b/qa_tsp_pkg/__init__.py was adjusted for public sharing; the original saved file was not changed or rerun.
