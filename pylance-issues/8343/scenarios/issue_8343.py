"""Concrete partial reproduction of pylance-release issue #8343.

Primary scenario: check_property. Secondary comparisons: check_direct/check_bool.
No third-party packages are required; ErrorModel fills an omitted declaration.

UI investigation:
1. Open this file with Pylance and basic type checking enabled.
2. In check_property, hover instance.error inside the if branch and inspect the
   model_dump_json diagnostic. Record whether None remains in the type.
3. In check_direct and check_bool, inspect the corresponding types/diagnostics.
4. Record the property result independently of the secondary comparisons.
"""

import logging

logger = logging.getLogger(__name__)


class ErrorModel:
    def model_dump_json(self) -> str:
        return "{}"


class SomeClass:
    def __init__(self, error: ErrorModel | None = None):
        self.error: ErrorModel | None = error

    @property
    def has_error(self):
        return self.error is not None


def check_property(error: ErrorModel | None):
    instance = SomeClass(error)

    if instance.has_error:
        logger.error(f"An error occured: {instance.error.model_dump_json()}")
        return instance.error


def check_direct(error: ErrorModel | None):
    instance = SomeClass(error)

    if instance.error is not None:
        logger.error(f"An error occured: {instance.error.model_dump_json()}")
        return instance.error


def check_bool(error: ErrorModel | None):
    instance = SomeClass(error)

    if bool(instance.error):
        logger.error(f"An error occured: {instance.error.model_dump_json()}")
        return instance.error
