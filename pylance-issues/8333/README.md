# Inherited attribute and property hovers with Pyrefly

Original issue: https://github.com/microsoft/pylance-release/issues/8333

Reporter context: after member completion on a `Gauge` instance, an inherited
`str` attribute hovered as `Any`. A `float` property also hovered as a callable
on the saved Pylance 2026.3.1 comparison. The saved candidate showed the expected
property type but still showed `Any` for the inherited attribute.

Analysis-suggested labels: `bug`, `hover`, `pyrefly` (live labels not rechecked).
No additional linked issue or duplicate is established by this investigation.

## Reproduction steps

1. Use `scenarios/issue_8333.py`, `requirements.txt`, and
   `.vscode/settings.json` together. The Python scenario preserves the complete
   supplied public `main.py` code and its line positions.
2. Create an isolated Python virtual environment and install `requirements.txt`.
   Verify that its Pyrefly executable reports version 1.4.1. Install the Python
   extension and Pylance in VS Code. The historical comparison used Pylance
   2026.3.1; record the exact build for any fresh run.
3. Temporarily select `python.analysis.diagnosticsSource = "Pylance"`. Select the
   virtual environment's interpreter, then set the workspace's
   `python.analysis.pyreflyVersion` to its absolute verified Pyrefly executable.
   Restore `python.analysis.diagnosticsSource = "Pylance + Pyrefly"` and leave
   `python.analysis.enableAsyncProgram = true`. The executable path is
   machine-local setup, intentionally not embedded in this public workspace.
4. Open `scenarios/issue_8333.py`. Wait for Python, Pylance and the external TSP
   server to initialize. Leave the file unchanged throughout the sequence.
5. First request member completion immediately after `gauge.` and before the
   existing `render` on line 20, column 18 (zero-based position `(19, 17)`,
   trigger character `.`). Do **not** insert another period. The saved sequence
   used `vscode.executeCompletionItemProvider`; a rendered editor suggest
   invocation is a separately identified user-boundary observation.
6. Hover inherited `label` in `label = gauge.label` at one-based line 18,
   column 16. Expected type: `str`, not `Any`.
7. Hover `scaled` in `reading = gauge.scaled` at one-based line 19, column 18.
   Expected property value type: `float`, not a callable signature.
8. Keep completion, label hover, and property hover in that order, with no edits.
   Record diagnostics, completion labels and whether the list is incomplete.

## Evidence and limitations

At workspace creation, the evidence is historical and supplied by the caller,
not a fresh observation. Both saved builds showed `(variable) label: Any`.
Pylance 2026.3.1 showed `(property) scaled: (self: Self@Gauge) -> float`; the
unnamed candidate showed `(property) scaled: float`. Completion included
`label`, `value`, `scaled`, and `render`, with `isIncomplete: true`; saved
diagnostics were empty.

Fresh verification on 2026-12-02 used real headless VS Code 1.149.0 on Windows,
Python 3.14.6, and a verified 1920x1080 workbench. The exact no-edit provider
sequence and corresponding editor-originated suggest/hover sequence both ran.
External Pyrefly startup and TSP connection were established for each run.

| Pylance | Pyrefly | Inherited `label` hover | `scaled` property hover |
| --- | --- | --- | --- |
| 2026.3.1 | 1.4.1 | `(variable) label: Any` | `(property) scaled: (self: Self@Gauge) -> float` |
| 2026.4.101 prerelease | 1.4.1 | `(variable) label: Any` | `(property) scaled: float` |
| 2026.4.101 prerelease | 1.5.0 | `(variable) label: Any` | `(property) scaled: float` |

Completion included all four expected members; the supporting provider result
was incomplete and diagnostics were empty. The file remained at document
version 1, with no extra period or accepted completion. The portable two-key
settings were restored after testing. The 1.5.0 comparison used a separate
environment; `requirements.txt` intentionally retains the original 1.4.1 pin.

The prerelease was the latest compatible version served by the configured
Marketplace during the run, not a claim about all available builds. These are
behavior comparisons, not proof that an identified local fix works.
Screenshots, logs, setup receipts and result JSON are retained separately from
this public workspace.

The original VS Code, Python and OS versions and candidate build identity were
not recorded. Exact reporter setup beyond the supplied public settings and
sequence is unconfirmed. No save behavior or extra analysis settings are
assumed. Pyrefly 1.5.0 did not resolve the inherited-label symptom in the tested
prerelease combination. A separate current-checkout provider harness returned
`Unknown`, not the product's `Any`; its debugger observed a null TSP response
for the exact member query. That is a narrower mechanism observation, not a
proven cause of the editor result. Any duplicate relationship and the full
product causal producer remain unproven.
