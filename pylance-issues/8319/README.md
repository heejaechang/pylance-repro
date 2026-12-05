# Issue 8319: Override completions omit cross-module union alias annotations and import

Original issue: https://github.com/microsoft/pylance-release/issues/8319
Related reporter example: https://github.com/microsoft/pylance-release/issues/8276
Labels at saved fetch: none.

The saved report describes three accepted override completions that omit union
alias annotations and their import. It records Pylance release candidate
2026.4.102, Python 3.14.5, and `python.analysis.enableAsyncProgram: true`.
The exact attached/public workspace, its requirements, and the reporter's VS Code
version and OS were not supplied. This is an explicitly partial reconstruction,
not a recovered copy of that workspace.

`scenarios/union_alias_base_8276.py` transcribes the public `A`, `B`, `type U`,
and `Base.func` example from issue 8276. Its `consume` declaration follows that
issue's stated variant; `exchange` follows issue 8319's explicit expected
signature. `scenarios/union_override_8276.py` preserves the three class and
placeholder names and the trigger recorded in issue 8319.

## Reproduction steps

1. Open this folder in VS Code with Pylance and select Python 3.14.5 when
   available. Python 3.12 or newer supports the syntax; any substitute version
   must be recorded as a limitation. There are no third-party dependencies in
   this partial fixture. Keep the included async-program setting enabled.
2. Open `scenarios/union_override_8276.py`. In `DerivedReturn`, replace
   `return_override_8276 = None` with `@override` and an indented `def f`.
   Put the cursor immediately after `f`, explicitly trigger suggestions, and
   select/accept `func`.
3. Inspect the full live editor text. Expected: `def func(self) -> U:`,
   `return super().func()`, and an import of `U` from `union_alias_base_8276`.
4. Undo all generated and setup edits to restore the file. In
   `DerivedParameter`, replace `parameter_override_8276 = None` with
   `@override` and an indented `def co`. Trigger suggestions at the token end
   and accept `consume`. Expected: `def consume(self, u: U) -> None:`,
   `return super().consume(u)`, and the same alias import.
5. Restore the file again. In `DerivedBoth`, replace
   `combined_override_8276 = None` with `@override` and an indented `def ex`.
   Trigger suggestions and accept `exchange`. Expected:
   `def exchange(self, u: U) -> U:`, `return super().exchange(u)`, and the alias
   import.
6. For a controlled comparison, restore the same file and repeat with
   `python.analysis.enableAsyncProgram: false`. Record effective
   `python.analysis.typeCheckingMode` and
   `python.analysis.generateWithTypeAnnotation`; do not assume their reporter
   values. If annotation generation is disabled, repeat as a separately labeled
   experiment with `python.analysis.generateWithTypeAnnotation: true`.
   Restore all changed settings after the experiment.

## Evidence and limitations

- Saved observations (not freshly verified): `func(self)`, `consume(self, u)`,
  and `exchange(self, u)` without alias annotations/imports; `consume` also
  lacked `-> None`. A saved base hover showed `-> U`.
- The linked issue 8276's image instead shows `def func(self) -> A | B:` with
  unresolved member names. That is a distinct observation, not proof of the
  missing-annotation mechanism in issue 8319.
- No save or format-on-save setting is invented here. The only seeded analysis
  setting is the explicitly reported async-program flag.
- This reconstruction uses the literal public declarations above, not unknown
  private code. The original requirements, exact executable workspace, and
  release-candidate artifact remain unconfirmed.
- Fresh headless VS Code checks used Pylance 2026.4.102, VS Code 1.149.0,
  Python 3.13.16 (a substitute), and 1920x1080 workbenches. With effective
  type-checking mode `off` and annotation generation disabled, accepting all
  three completions omitted annotations and imports in both async modes.
- In a separately labeled `generateWithTypeAnnotation: true` experiment,
  all annotations were retained. Async mode omitted the `U` import for
  `consume` and `exchange`; sync mode imported it. Return-only imported it in
  both modes. A fresh run using the exact retained 2026.4.102 VSIX repeated
  both async import omissions. No expanded `A | B` annotation was observed.
- Added imports used `from scenarios.union_alias_base_8276 import U`, reflecting
  this reconstructed folder topology. That spelling difference is not counted
  as evidence that the alias import is missing.
- Current-source provider tests passed all 24 combinations of method, async
  mode, eager/lazy completion edits, and annotation suppression. Current-source
  debugger inspection confirmed intentional annotation/import suppression
  gates. It did not identify the shipped async missing-import cause.
- The original reporter setting for annotation generation is still unknown.
  The observed configuration-dependent omission is not proof of an
  async-specific loss of annotation metadata. Local fixed acceptance remains
  blocked: no paired built local product inputs or fix identity were supplied.
- Keep this public partial repro. UI evidence, exact-build provenance, temporary
  harness results, and investigation reports are stored separately; they are
  not part of this portable workspace.
