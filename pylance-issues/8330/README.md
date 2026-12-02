# Generic method hovers show unresolved return types for Box[str] and Box[int] with Pyrefly

- Issue: https://github.com/microsoft/pylance-release/issues/8330
- Public reporter fixture: https://github.com/heejaechang/pylance-repro/tree/main/pylance-issues/8330
- Labels at intake: none.

The reporter's saved comparison shows `T` or `T@get` in both independently
specialized `Box.get` method hovers, rather than `str` and `int`. The union
result hover and positive string-member completions are supporting controls,
not separate reported failures.

## Reproduction steps

1. Open this folder in VS Code with Python and Pylance. The reported published
   comparison used Pylance 2026.3.1; the other comparison build was not recorded.
2. Create and select a Python 3.10+ virtual environment, then install
   `requirements.txt` with that environment's interpreter. Verify the installed
   `pyrefly --version` and that the executable supports `tsp`.
3. Before enabling the Pyrefly backend, select the environment and set the
   workspace's `python.analysis.pyreflyVersion` to its literal absolute Pyrefly
   executable path. The portable settings deliberately omit this machine-local
   path. Keep `python.analysis.diagnosticsSource` as `"Pylance + Pyrefly"` and
   `python.analysis.enableAsyncProgram` as `true`; establish backend readiness.
4. Open `scenarios/issue_8330.py` unchanged. This is the reporter's complete
   `main.py` content, renamed without changing line positions.
5. First hover `get` on one-based line 18, column 18:
   `text = text_box.get()`. Expect the return type `str`.
6. Next hover `get` on one-based line 19, column 22:
   `number = number_box.get()`. Expect the return type `int`.
7. Next hover `value` on one-based line 17, column 3:
   `value = mixed.get()`. The saved control displayed `value: int | str`.
8. Finally request completion immediately after `text.` in
   `capital = text.upper()`, one-based line 20, column 16 (zero-based 19,15).
   The original saved provider request used trigger character `"."`. Check
   positive members `upper` and `split`; it returned `isIncomplete: true`,
   so do not claim a complete inventory.
9. Record diagnostics after analysis settles. The reporter's snapshot was empty.

## Evidence and limitations

`scenarios/issue_8330.py`, `requirements.txt`, and `.vscode/settings.json`
retain the concrete code, exact declared Pyrefly package pin, ordered hover
checks, union/completion controls, and async backend settings.

The reporter saved `(method) def get(self: Self@Box) -> T@get` for both
specializations on an unnamed comparison build, and `-> T` on Pylance
2026.3.1. Those are historical observations, not results from this workspace.
The public copy's requirements and settings were adjusted for sharing and were
not rerun by the reporter. Original OS, VS Code version, Python version,
comparison-build identity, and public Pyrefly 1.4.1 binary equivalence remain
unconfirmed. These gaps do not make the concrete scenario ineligible.

Investigation run `20261202T204605Z-387ec5f4-7e00-42bc-b71b-a701806a25c8`
reproduced both method-hover failures in real headless VS Code at 1920x1080,
using Marketplace prerelease Pylance 2026.4.101, Python 3.14.6 on Windows, and
the public Pyrefly 1.4.1 package. The requested prerelease channel resolved to
that exact Pylance build. The verified Pyrefly executable initialized a TSP
connection before the checks.

The ordered `get` hovers both displayed
`(method) def get(self: Self@Box) -> T@get`. The subsequent `value` hover
displayed `int | str`. The editor showed a populated string-completion widget;
the supporting original provider request returned `upper` and `split` with
`isIncomplete: true`. Diagnostics were empty after backend initialization.
The scenario remained unchanged at document version 1. The owned editor and
Pyrefly processes exited after testing, and portable settings were restored.

A separate temporary source-harness test reproduced both hovers. Debugger
inspection observed absent use-site types followed by a generic declaration
fallback. This narrows the integration mechanism but does not establish
upstream ownership: the source harness used a different Python language-version
configuration, and its checkout was not proven identical to the Marketplace
bundle. The original reporter environment and unnamed comparison build remain
unconfirmed.

Run-owned environment paths, logs, screenshots, debugger evidence, and acceptance
records are retained separately, outside this public workspace. No
machine-specific executable path is required in the shared files.
