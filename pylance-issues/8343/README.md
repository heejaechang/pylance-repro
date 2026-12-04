# Issue #8343: Issues with abstract checks on None

- Original issue: https://github.com/microsoft/pylance-release/issues/8343
- Labels at investigation: none.
- Reporter environment: Pylance 2026.4.1, macOS Sequoia 15.8.3, Python 3.14.2.
- Report summary: `instance.error.model_dump_json()` receives a None-related
  diagnostic after `if instance.has_error`, where the property returns
  `self.error is not None`. The reporter says `if bool(instance.error)` works.

## Reproduction steps

1. Open this folder in VS Code with Python and Pylance enabled. Select a Python
   interpreter. No third-party packages are needed for this partial scenario.
2. Open `scenarios/issue_8343.py`. Basic type checking is enabled here to make
   optional-member diagnostics observable; the reporter's actual mode is unknown.
3. In `check_property`, inspect `instance.error` and the diagnostic on
   `model_dump_json()` after `if instance.has_error`. This is the primary
   reported trigger. The getter is deliberately unannotated, as reported.
4. As secondary comparisons, inspect the same access in `check_direct` after
   `instance.error is not None`, and in `check_bool` after `bool(instance.error)`.
5. Expected by the reporter: the property check removes None from the error
   attribute. Record actual types and diagnostics for all three branches.

## Evidence and limitations

- Scenario file: `scenarios/issue_8343.py`. The primary snippet's property,
  condition, logging f-string, method name, and returned attribute are retained.
- The missing initializer, optional attribute declaration, logger, and enclosing
  function are supplied explicitly. `ErrorModel.model_dump_json()` is a tiny,
  dependency-free model-like stand-in; no real library/version was named.
- The original issue contains no attachments or comments. It omits the complete
  class, model package/version, VS Code version, and effective analysis settings.
  Exact reporter setup and steps remain unconfirmed.
- Observed in real VS Code 1.149.0 on Windows, Pylance 2026.4.102 prerelease,
  Python 3.14.6, a verified 1920x1080 workbench, and basic checking:
  - `check_property`: `instance.error` hovers as `ErrorModel | None`;
    `model_dump_json()` receives `"model_dump_json" is not a known attribute of
    "None"` (`reportOptionalMemberAccess`, line 37).
  - `check_direct` and `check_bool`: `instance.error` hovers as `ErrorModel`;
    neither method call receives a diagnostic.
  - The primary symptom is reproduced under these conditions, not claimed to
    reproduce the reporter's complete original environment.
- A separate current-source language-info probe targeting Python 3.14/Darwin
  agrees with all three branch types. This does not constitute a real macOS run.
- Comparison caveat: `bool(error)` tests truthiness, not just non-None. The stand-in
  does not implement a falsey `__bool__` or `__len__`.
- Public-safe reproduction only: no private product source, environment files,
  credentials, or investigation logs belong in this directory.
- A machine-specific interpreter setting added during testing was removed after
  the owned VS Code session stopped. Select your own interpreter when replaying.
