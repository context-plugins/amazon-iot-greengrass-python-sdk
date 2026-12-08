from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class FailureType(str, Enum):
    """The type of job deployment failure that can cancel a job."""

    FAILED = "FAILED"
    REJECTED = "REJECTED"
    TIMED_OUT = "TIMED_OUT"
    ALL = "ALL"

    __str__ = str.__str__


FailureTypeOrStr: TypeAlias = Annotated[FailureType | str, open_enum_validator(FailureType)]
