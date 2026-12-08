from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PermissionLambdaVolumeMount(str, Enum):
    """The permission to access the volume: read/only (ro) or read/write (rw). Default: ro"""

    RO = "ro"
    RW = "rw"

    __str__ = str.__str__


PermissionLambdaVolumeMountOrStr: TypeAlias = Annotated[
    PermissionLambdaVolumeMount | str, open_enum_validator(PermissionLambdaVolumeMount)
]
