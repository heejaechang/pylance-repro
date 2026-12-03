# Imported-function argument diagnostics with external Pyrefly

Original issue: https://github.com/microsoft/pylance-release/issues/8336

Issue title: External Pyrefly diagnostics omit an imported function's argument-type error despite correct hover

Labels at analysis time: none.

Reported public fixture: https://github.com/heejaechang/pylance-repro/tree/main/pylance-issues/8336

The report describes correct hover for an imported function, but no argument-type
diagnostic with external Pyrefly, including after saving an edit. Built-in Pylance
reported the expected error. Missing diagnostics preceded a later executable
A-B-A transition; no regression or component-level cause was established.

## Reproduction steps

1. Open this directory as a VS Code folder. Keep `main.py` and `provider.py`
   together at the root, with `requirements.txt` and `.vscode/settings.json`.
2. Use Pylance 2026.3.1 for the report's recorded public-version comparison.
3. Create a Python environment, install `requirements.txt` into it, and select
   that exact interpreter in VS Code. Verify the installed Pyrefly executable
   using `--version`; matching the version is not proof of the original binary.
4. Configure the local Pyrefly executable using its absolute path. The report
   names `python.analysis.pyreflyVersion = "1.4.1"`, an explicit
   `python.analysis.typeServerExecutable`, and executable arguments `["tsp"]`.
   Preserve these inputs where supported by the tested extension. If using the
   supported absolute-path form of `python.analysis.pyreflyVersion` instead,
   record that substitution in the evidence; do not copy another machine's path.
5. Confirm effective `python.analysis.diagnosticsSource = "Pylance + Pyrefly"`
   and `python.analysis.typeCheckingMode = "standard"`. Establish that the
   selected external server is actually ready and serving this workspace.
6. In `main.py`, hover over `choose_label` in `choose_label("wrong")` and inspect
   the complete diagnostic inventory. Expected: signature
   `def choose_label(value: int) -> str` and an argument-type error on the string.
7. Change `"wrong"` to `"wrong_value"` in `main.py`, save, and inspect hover and
   the complete diagnostic inventory again. The error should remain and refer
   to the current document.
8. Switch the diagnostics source to `"Pylance"` as a control and inspect the
   same invalid call. Expected built-in code: `reportArgumentType`.
9. Optional additional reported trigger: select external executable A, a
   byte-identical alias B, then A through ordered settings writes without
   external-readiness waits between the writes. After the backend settles,
   inspect hover and diagnostics again. The initial failure did not require
   this transition. The exact original payloads were not supplied.

## Evidence and limitations

- Concrete scenario: `main.py`; support module: `provider.py`; package pin:
  `requirements.txt`; reported analysis settings: `.vscode/settings.json`.
- `main.py` preserves both calls from the report. `provider.py` is the report's
  public reconstruction: only its `int` parameter and `str` return annotations
  are established; the original function body was not retained.
- Tested trigger: initial invalid imported call in `main.py`, followed by the
  real `"wrong"` → `"wrong_value"` edit and save. Both had correct hover but
  empty external diagnostics. Merely empty diagnostics do not establish
  external readiness or diagnostic loss; the controls below provide stronger
  evidence.
- The report observed empty external diagnostics, correct hover, document
  version 2 with recorded diagnostic responses referring to version 0, and a
  built-in `reportArgumentType` control. These are historical observations, not
  fresh results.
- Original VS Code, OS, Python, the other compared Pylance build, original
  binary identity, provider body, and A-B-A settings payloads are unknown.
  Public Pyrefly 1.4.1 was installed and executed in this investigation; its
  equivalence to the reporter's original binary remains unconfirmed.
- No local paths, private product source, credentials, or original private
  evidence are required by this public workspace. Keep environment and
  Playwright evidence outside this directory.

### Current investigation

Tested in a real headless VS Code workbench at 1920×1080 with Pylance 2026.3.1,
Python 3.14.6, Python extension 2026.10.0, and Pyrefly 1.4.1. The selected
interpreter was verified in VS Code. The observed child process executed the
verified Pyrefly binary with the `tsp` argument.

| Configuration and action | Observed result |
| --- | --- |
| External Pyrefly, no Pyrefly project config; open `main.py` | Correct `choose_label(value: int) -> str` hover; no argument diagnostic |
| Same configuration; edit `"wrong"` to `"wrong_value"` and save | Correct hover; still no argument diagnostic |
| Built-in `"Pylance"` control, before and after the edit | `reportArgumentType` on the invalid call |
| Same edited document and external server; temporarily add `pyrefly.toml` containing `preset = "default"` | Pyrefly `bad-argument-type` appears |
| Remove that temporary config without editing `main.py` | Diagnostic inventory becomes empty again |

The configuration-only experiment kept the Python document at version 2.
Independent checks of the same saved `main.py` with Pyrefly 1.4.1 found zero
errors with `pyrefly check --summary --preset basic main.py`, and the expected
`bad-argument-type` with `--preset default`. Each checked the scenario module.
With no project configuration, the CLI explicitly reported using `basic`.

These observations support a Pyrefly preset/configuration explanation for this
fixture. They do **not** establish diagnostic transport loss, a cache/version
bug, a regression, or which component should translate Pylance's `standard`
setting into an external checker's policy. Correct hover alone was not used as
the external-diagnostics readiness proof: actual Pyrefly diagnostics also
reached the editor during the temporary configuration experiment.

To repeat the configuration counterfactual, after step 7 create a root
`pyrefly.toml` containing:

```toml
preset = "default"
```

Observe the error, then remove the file and observe again. This is an
investigation experiment and possible workaround, **not** a recovered reporter
setting. It is intentionally absent from the baseline workspace.

The executable-alias A-B-A sequence was not rerun. The historical diagnostic
response version-0 observation was not independently reproduced and must not
be treated as proof of staleness. The installed Pylance version and bundle
hashes were recorded privately, but the original Marketplace VSIX hash was not
recoverable; strict packaged-artifact acceptance therefore remains blocked.
This does not erase the observed initial/edit behavior or its preset controls.

The public fixture has been restored to `"wrong"` with portable analysis
settings only. No machine-specific executable path, temporary Pyrefly config,
private source, environment, screenshot, or log is included here.
