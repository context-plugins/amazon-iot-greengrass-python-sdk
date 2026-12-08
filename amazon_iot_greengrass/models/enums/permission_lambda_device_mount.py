from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PermissionLambdaDeviceMount(str, Enum):
    """The permission to access the device: read/only (ro) or read/write (rw). Default: ro"""

    RO = "ro"
    RW = "rw"

    __str__ = str.__str__


PermissionLambdaDeviceMountOrStr: TypeAlias = Annotated[
    PermissionLambdaDeviceMount | str, open_enum_validator(PermissionLambdaDeviceMount)
]
