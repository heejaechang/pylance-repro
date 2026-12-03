# Auto-import completion omits the public export alias PublicWidget

Issue: https://github.com/microsoft/pylance-release/issues/8338
Public fixture: https://github.com/heejaechang/pylance-repro/tree/main/pylance-issues/8338
Issue labels at analysis fetch: none.

The saved report says auto-import suggestions omit the public class alias
`PublicWidget`, while an explicitly imported alias has the `ready` member.
The original package was missing; the public fixture reconstructs it. This
workspace preserves that concrete partial scenario, not an asserted copy of
the missing original package.

## Reproduction steps

1. Open this directory as the VS Code workspace root with Python and Pylance.
   The reported build is Pylance 2026.3.1. No third-party packages are needed.
   Select a Python interpreter; the reporter's Python version is unknown.
2. Keep the supplied `.vscode/settings.json`, `main.py`, `alias_client.py`,
   `widgets/__init__.py`, and `widgets/_widget.py` together. The package exports
   `Widget` as `PublicWidget`; `Widget.ready()` returns `True`.
3. Restore `main.py` to `value = PublicWid`, reopen it, and invoke Trigger Suggest
   immediately after `PublicWid`: one-based line 1 column 18, zero-based [0,17].
4. Look for a Class candidate `PublicWidget` from `widgets`. If present, accept it
   and verify `value = PublicWidget` and `from widgets import PublicWidget`.
   Restore the file after acceptance.
5. Independently open `alias_client.py` and trigger suggestions after
   `AliasWidget.rea`: one-based line 2 column 16, zero-based [1,15]. Expect `ready`.

## Evidence and limitations

- The issue's saved runs reported an empty complete completion list and no
  suggest widget for `main.py` in both recorded program modes. The `ready`
  Method appeared in `alias_client.py`. These are historical claims, not fresh
  observations for this reconstructed workspace.
- The public fixture's step 5 and this workspace's step 3 match the issue's
  exact entry text and cursor position. Root-level file topology is preserved;
  no extra scenarios directory changes package discovery.
- The original `widgets` implementation, VS Code version, OS, Python version,
  and exact program-mode setting were not recorded. No program-mode setting
  has been invented. Resolution and acceptance were untested in the saved runs
  because the candidate was absent.
- Fresh repro on December 2, 2026: Windows, VS Code 1.149.0, Pylance 2026.3.1,
  Python 3.14.6, headless workbench verified at 1920x1080. After interpreter,
  language-client, diagnostics and indexing readiness, Trigger Suggest at the
  exact `main.py` position displayed `No suggestions.` throughout a 30-second
  observation. The independent `alias_client.py` control displayed `ready` as a
  Method. Thus the primary missing-candidate symptom reproduces on this
  reconstruction. Acceptance/import insertion and undo could not be exercised
  because the required candidate was absent; both files were left unchanged.
- Only the normally provisioned default program mode was tested. The two
  historical program modes were not claimed as freshly tested. This run does
  not establish the behavior of the latest prerelease.
- Installed version, extension path and physical bundle hashes were captured.
  The original Marketplace VSIX archive hash was unavailable, so the separate
  canonical acceptance record retains a provenance block. That limitation
  does not erase the observed missing-candidate symptom.
- A separate temporary current-source test/debugger probe isolates an internal
  alias-indexing option as a possible mechanism. Its live value in installed
  Pylance 2026.3.1 was not observed, so no complete root cause or fix is claimed.
  Private implementation and investigation evidence are not included here.
