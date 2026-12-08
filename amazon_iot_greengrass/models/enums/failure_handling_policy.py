from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class FailureHandlingPolicy(str, Enum):
    """The failure handling policy for the configuration deployment. This policy defines what to do if the deployment
    fails. Default: ROLLBACK"""

    ROLLBACK = "ROLLBACK"
    DO_NOTHING = "DO_NOTHING"

    __str__ = str.__str__


FailureHandlingPolicyOrStr: TypeAlias = Annotated[
    FailureHandlingPolicy | str, open_enum_validator(FailureHandlingPolicy)
]
