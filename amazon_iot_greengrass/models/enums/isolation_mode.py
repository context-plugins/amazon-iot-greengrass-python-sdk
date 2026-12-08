from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class IsolationMode(str, Enum):
    GREENGRASS_CONTAINER = "GreengrassContainer"
    NO_CONTAINER = "NoContainer"

    __str__ = str.__str__


IsolationModeOrStr: TypeAlias = Annotated[IsolationMode | str, open_enum_validator(IsolationMode)]
