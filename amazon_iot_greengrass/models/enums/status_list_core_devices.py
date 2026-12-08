from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusListCoreDevices(str, Enum):
    HEALTHY = "HEALTHY"
    UNHEALTHY = "UNHEALTHY"

    __str__ = str.__str__


StatusListCoreDevicesOrStr: TypeAlias = Annotated[
    StatusListCoreDevices | str, open_enum_validator(StatusListCoreDevices)
]
