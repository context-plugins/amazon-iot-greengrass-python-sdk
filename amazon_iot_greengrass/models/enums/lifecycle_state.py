from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class LifecycleState(str, Enum):
    """The lifecycle state of the component."""

    NEW = "NEW"
    INSTALLED = "INSTALLED"
    STARTING = "STARTING"
    RUNNING = "RUNNING"
    STOPPING = "STOPPING"
    ERRORED = "ERRORED"
    BROKEN = "BROKEN"
    FINISHED = "FINISHED"

    __str__ = str.__str__


LifecycleStateOrStr: TypeAlias = Annotated[LifecycleState | str, open_enum_validator(LifecycleState)]
