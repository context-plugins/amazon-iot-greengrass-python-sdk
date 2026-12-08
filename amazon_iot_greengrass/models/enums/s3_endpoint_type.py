from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class S3EndpointType(str, Enum):
    REGIONAL = "REGIONAL"
    GLOBAL = "GLOBAL"

    __str__ = str.__str__


S3EndpointTypeOrStr: TypeAlias = Annotated[S3EndpointType | str, open_enum_validator(S3EndpointType)]
