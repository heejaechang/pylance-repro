# ENV: Python 3.14.5 was reported; record any substituted interpreter.
# Initial setting: python.analysis.enableAsyncProgram = true.
from union_alias_base_8276 import Base
from typing import override

class DerivedReturn(Base):
    # SCENARIO: accept return-only union alias override
    # TARGET: replace the assignment below with @override and indented def f
    # TRIGGER: explicitly trigger suggestions at def f| and accept func
    # EXPECT: the suggestion list offers func
    # VERIFY: def func(self) -> U: and return super().func(); import U from union_alias_base_8276
    # RECOVER: undo generated and setup edits until the original file is restored
    return_override_8276 = None

class DerivedParameter(Base):
    # SCENARIO: accept parameter-only union alias override
    # TARGET: replace the assignment below with @override and indented def co
    # TRIGGER: explicitly trigger suggestions at def co| and accept consume
    # EXPECT: the suggestion list offers consume
    # VERIFY: def consume(self, u: U) -> None: and return super().consume(u); import U from union_alias_base_8276
    # RECOVER: undo generated and setup edits until the original file is restored
    parameter_override_8276 = None

class DerivedBoth(Base):
    # SCENARIO: accept combined union alias override
    # TARGET: replace the assignment below with @override and indented def ex
    # TRIGGER: explicitly trigger suggestions at def ex| and accept exchange
    # EXPECT: the suggestion list offers exchange
    # VERIFY: def exchange(self, u: U) -> U: and return super().exchange(u); import U from union_alias_base_8276
    # RECOVER: undo generated and setup edits until the original file is restored
    combined_override_8276 = None
