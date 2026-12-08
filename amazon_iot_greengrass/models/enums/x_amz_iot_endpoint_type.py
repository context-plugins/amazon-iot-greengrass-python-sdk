from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzIotEndpointType(str, Enum):
    FIPS = "fips"
    STANDARD = "standard"

    __str__ = str.__str__


XAmzIotEndpointTypeOrStr: TypeAlias = Annotated[XAmzIotEndpointType | str, open_enum_validator(XAmzIotEndpointType)]
