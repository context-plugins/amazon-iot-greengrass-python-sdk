from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DependencyType(str, Enum):
    """The type of this dependency. Choose from the following options: SOFT – The component doesn't restart if the
    dependency changes state. HARD – The component restarts if the dependency changes state. Default: HARD"""

    HARD = "HARD"
    SOFT = "SOFT"

    __str__ = str.__str__


DependencyTypeOrStr: TypeAlias = Annotated[DependencyType | str, open_enum_validator(DependencyType)]
