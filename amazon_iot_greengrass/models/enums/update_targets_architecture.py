from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class UpdateTargetsArchitecture(str, Enum):
    ARMV6L = "armv6l"
    ARMV7L = "armv7l"
    X86_64 = "x86_64"
    AARCH64 = "aarch64"

    __str__ = str.__str__


UpdateTargetsArchitectureOrStr: TypeAlias = Annotated[
    UpdateTargetsArchitecture | str, open_enum_validator(UpdateTargetsArchitecture)
]
