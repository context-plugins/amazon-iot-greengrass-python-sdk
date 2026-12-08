from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Status(str, Enum):
    """The status of the core device. Core devices can have the following statuses: HEALTHY – The IoT Greengrass Core
    software and all components run on the core device without issue. UNHEALTHY – The IoT Greengrass Core software or a
    component is in a failed state on the core device."""

    HEALTHY = "HEALTHY"
    UNHEALTHY = "UNHEALTHY"

    __str__ = str.__str__


StatusOrStr: TypeAlias = Annotated[Status | str, open_enum_validator(Status)]
