# Pylance #8346 — repeated language-server crashes while editing

Original issue: https://github.com/microsoft/pylance-release/issues/8346

Reported title: Crashing with `Unhandled Rejection in Pylance: [CompileError: WebAssembly.compile(): expected version 01 00 00 00, found 0d 00 01 00 @+4]`

Labels at intake: none. Reporter repository: https://github.com/pt1243/advent-of-code

This workspace retains the complete fresh-clone source topology at revision
`f806c5724906347a9aa08294f7698af4c00562f4`, including year directories, `main.py`,
`pyproject.toml`, and `uv.lock`. `scenarios/issue_8346.py` is an unchanged copy of
the reporter repository's `main.py`, not a synthetic crash fixture.

Reporter context: Windows 11 Home 26H2, Pylance 2026.4.1, Python extension
2026.10.0, project CPython 3.15.2 venv created with `uv venv .venv -p 3.15`.
A separately installed CPython 3.16.0a2 appears in the reporter's `<default>`
service. The VS Code version and precise editing sequence were not provided.
Typing/editing any Python file reportedly crashes Pylance after 30 seconds to
five minutes, including in fresh clones; other repositories do not reproduce.
The project declares numpy and more-itertools without importing them from the
reported open files. The log shows exit code 10, restarts, and restart suppression.

Reporter attachments:
- https://github.com/user-attachments/files/35945767/settings.json
- https://github.com/user-attachments/files/35945808/trace.level.logging.log

## Reproduction steps

1. Open this directory itself in VS Code so `pyproject.toml`, year directories,
   and `.venv` remain at the reporter repository root.
2. Prefer the reporter setup: `uv venv .venv -p 3.15`, using CPython 3.15.2.
   Select `.venv/Scripts/python.exe`. Also preserve the separate 3.16.0a2
   interpreter if available; do not assume it is causal.
3. Preserve the dependency contract in `pyproject.toml` and `uv.lock`.
   The cloned lock selects numpy 2.5.5 and more-itertools 11.2.1.
   Use an approved package feed rather than blindly executing the public-index
   download URLs in the original lock. Do not run the pre-commit hooks.
4. Use Pylance 2026.4.1 for a reporter-version comparison. Open `main.py`,
   `2026/04.py`, or `scenarios/issue_8346.py`. Type/edit Python code repeatedly
   for at least five minutes, periodically saving. For example, insert and
   remove whitespace in the existing functions; the reporter did not specify
   particular edit text or gestures.
5. Inspect Pylance Output and language-service availability for the exact
   WebAssembly CompileError, server exits with code 10, restart messages, and
   eventual restart suppression. A diagnostic or `<default>` creation alone
   does not establish the crash.
6. As a separate issue-grounded observation, use `Pylance: Start logging`,
   which the reporter explicitly attempted. Retain command and interpreter
   traces; do not attribute a crash to that command without observing it.

## Evidence and limitations

- Scenario files: `main.py`, `2026/04.py`, and `scenarios/issue_8346.py`.
  Existing puzzle input files under `resources/` are ignored by the upstream
  repository and absent from a fresh clone. They are not needed to edit files;
  running puzzle programs is not this reproduction trigger.
- Exact reporter repository revision and edit sequence remain unconfirmed.
  The revision above is the fetched repository HEAD, not a claimed reporter SHA.
- Initial preparation succeeded with locally available CPython 3.15.0.
  `uv python install 3.15.2` and `uv python install 3.16.0a2` each reported
  “No download found”. The exact reporter interpreter combination is therefore
  not yet available in this investigation.
- Real VS Code attempt: Pylance 2026.4.1, Python extension 2026.10.0,
  VS Code 1.149.0, CPython 3.15.0, native headless viewport verified
  1920x1080. From 19:26:29.901Z to 19:31:51.668Z on 2026-12-06, 60
  whitespace insertions, 60 removals, and 60 saves exercised `main.py` and
  `2026/04.py`. The exact CompileError, exit code 10, and restart suppression
  were not observed in the preserved log. This is a bounded partial negative,
  NOT a faithful unable-to-reproduce verdict.
- The live log at 11:24:12.789 local time reported `Error creating python
  sandbox: Error: ENOENT`, opening the installed extension's
  `dist/wasi/python-3.15.0/python.wasm`. It then reported no sandbox available.
  The file was also absent in the post-run read-only asset probe. The reporter
  instead logged successful sandbox construction before the rejection.
  This is a material unexercised prerequisite, not proof of the reporter's
  root cause.
- `Pylance: Start Logging` was selected through the Command Palette. It
  created `<default>` at 11:25:26.195 local time; that service selected this
  workspace's 3.15.0 venv rather than the reporter's separate 3.16.0a2.
  `<default>` creation alone did not reproduce the crash.
- Dependency installation was not dispatched: the controller's shared feed
  configuration helper could not import `importlib_resources`. The selected
  venv has neither numpy nor more-itertools. No claim is made that the feed
  lacks the requested versions. No public-index fallback was used.
- `.vscode/settings.json` was added solely for investigation instrumentation:
  compact LSP trace, Pylance Trace logging, and a portable venv default.
  It is not a copy of the reporter's user settings. Format-on-type and paste
  reindent preferences from the reporter's attachment were not replayed.
- Execution verdict: **blocked**. Missing exact interpreters, absent Python
  WASM sandbox, and incomplete dependencies prevent a trustworthy negative.
  Retain this workspace; do not recommend closure from this attempt.
- Read-only standalone Node 24.22.2 compilation of the tested installation's
  `web-tree-sitter.wasm` and `tree-sitter-rst.wasm` succeeded; both had header
  `00 61 73 6d 01 00 00 00`. This does not identify or refute the unknown
  failing asset in the reporter's process.
- The sandbox constructor's source stores a `WebAssembly.compile` promise;
  “Sandbox created successfully” does not by itself prove successful
  compilation. The actual failing asset and rejection stack remain unproven.
- Investigation evidence is kept separately under
  `.generated/issueSweeper/evidence/8346/attempts/20261206T191806Z-defd92be-55ec-4237-9a85-9c9309933f89/`,
  including `investigation.md`, `edit-batch-01.json` through
  `edit-batch-15.json`, raw session logs, screenshots, and
  `tested-wasm-assets.json`. The owned VS Code session was stopped and
  original Python sources restored.
  Preserve this concrete partial reproduction even if exact setup is blocked.
- Public export guidance: retain source topology, scenario, README,
  `pyproject.toml`, `uv.lock`, and portable settings. Exclude `.git`, `.venv`,
  machine-local interpreter/download caches, and private raw session logs.
  The investigation itself did not export or publish anything.
