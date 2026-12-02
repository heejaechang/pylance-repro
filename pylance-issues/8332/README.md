# Aliased callable loses its ordered tuple return

Original issue: https://github.com/microsoft/pylance-release/issues/8332

Public reporter workspace: https://github.com/heejaechang/pylance-repro/tree/main/pylance-issues/8332

Issue title: Pylance + Pyrefly: aliased callable signature and result hover show Any instead of annotated tuple[str, int]

Labels at analysis fetch: none.

The saved report records signature help and result hover returning `Any` for an
aliased callable annotated `tuple[str, int]`, on both a candidate and Pylance
2026.3.1. Completion of its first element still included `upper` and `split`.
Component ownership and a candidate-specific regression were not established.

## Reproduction steps

1. Open this folder in VS Code with Microsoft Python and Pylance enabled.
2. Create `.venv` and install `requirements.txt` with that environment's Python.
   The reported pin is `pyrefly==1.4.1`; do not silently substitute another version.
3. Select that environment using **Python: Select Interpreter**.
4. The workspace settings retain the public report's `Pylance + Pyrefly` source
   and `1.4.1` version pin. Confirm the external server has initialized and serves
   the scenario; a setting or empty Problems list alone does not establish this.
5. Open `scenarios/issue_8332.py` unchanged. This is the exact six-line Python
   source reported as `main.py`, moved only to the conventional scenario path.
   Preserve `chosen = transform` and its aliased invocation.
6. Request signature help at zero-based `(4, 29)` (line 5, column 30).
7. Hover `converted` at line 5, column 5.
8. Request completions at zero-based `(5, 23)` (line 6, column 24), immediately
   after `converted[0].` and before `upper()`. Do not edit the file between steps.

Expected: signature help preserves the annotated `tuple[str, int]` return, the
positional-only slash, defaulted count, and keyword-only suffix; hover reports
`converted: tuple[str, int]`. Completion includes `upper` and `split`.

## Evidence and limitations

- `scenarios/issue_8332.py` preserves the known aliased-callable trigger verbatim.
- The issue's actual saved observations were signature return `Any` and hover
  `(variable) converted: Any`; completion was not a failed assertion.
- Exact original Python, VS Code, OS, and candidate Pylance versions are unknown.
  The recorded baseline was Pylance 2026.3.1.
- The public settings and requirements were portability edits and were not
  freshly tested in the supplied analysis. Availability and startup of the exact
  Pyrefly 1.4.1 pin must be verified before trusting a negative repro verdict.
- Fresh investigation on 2026-12-02 reproduced signature return `Any` and hover
  `converted: Any` in real headless VS Code 1.149.0 at a measured 1920x1080,
  using Pylance 2026.3.1, Python 3.14.6, and Pyrefly 1.4.1.
  The unchanged request order was signature help, hover, then completion;
  the completion widget included both `upper` and `split`.
- The exact `pyrefly==1.4.1` dependency installed successfully. The product's
  numeric-version downloader separately failed with a TLS handshake error.
  Feature verification used an explicit absolute path to the verified installed
  Pyrefly 1.4.1 executable after that failure and one reload. For a manual rerun
  encountering the same acquisition failure, verify `.venv`'s `pyrefly --version`,
  then set `python.analysis.pyreflyVersion` to its absolute executable path.
  Do not disable TLS validation. The retained portable settings are unchanged.
- Verification used an isolated issue-owned venv outside this public folder,
  rather than polluting the public repro with a machine-specific environment.
  The original reporter's interpreter/OS/editor versions remain unconfirmed.
- Runtime process ancestry, a connected external TSP server, and served scenario
  requests established initialization for the successful feature checks. The
  untouched portable downloader setup itself was not proven working.
- Signature help and hover already contained `Any` in outgoing LSP responses;
  the directly declared `transform` hover also displayed an `Any` return.
  The observation is therefore not confined to alias assignment or widget text.
- A supplemental current-source Jest/debugger investigation lost the same tuple
  annotation as `Unknown`, not the installed baseline's `Any`. Its incoming real
  TSP Class handle retained ordered `str`/`int` arguments but had a synthesized
  declaration with an empty URI. The decoder's evaluator produced no class type,
  and its shell-pass fallback created `Unknown`. Component ownership and the
  exact baseline `Any` mechanism remain unresolved.
- Formal product-artifact acceptance remains blocked because the tested
  Marketplace installation's original VSIX archive hash was unavailable.
  Running version/path and installed bundle hashes were captured; this is not
  a fixed claim or evidence of a candidate-specific regression.
