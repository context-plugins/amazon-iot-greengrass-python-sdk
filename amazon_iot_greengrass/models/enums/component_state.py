from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ComponentState(str, Enum):
    """The state of the component version."""

    REQUESTED = "REQUESTED"
    INITIATED = "INITIATED"
    DEPLOYABLE = "DEPLOYABLE"
    FAILED = "FAILED"
    DEPRECATED = "DEPRECATED"

    __str__ = str.__str__


ComponentStateOrStr: TypeAlias = Annotated[ComponentState | str, open_enum_validator(ComponentState)]
