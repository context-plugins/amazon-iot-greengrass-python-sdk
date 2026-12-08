from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ComponentLogger(str, Enum):
    """The component that will be subject to logging."""

    GREENGRASS_SYSTEM = "GreengrassSystem"
    LAMBDA = "Lambda"

    __str__ = str.__str__


ComponentLoggerOrStr: TypeAlias = Annotated[ComponentLogger | str, open_enum_validator(ComponentLogger)]
