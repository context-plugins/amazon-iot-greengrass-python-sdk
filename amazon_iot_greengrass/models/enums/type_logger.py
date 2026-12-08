from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeLogger(str, Enum):
    """The type of log output which will be used."""

    FILE_SYSTEM = "FileSystem"
    AWS_CLOUD_WATCH = "AWSCloudWatch"

    __str__ = str.__str__


TypeLoggerOrStr: TypeAlias = Annotated[TypeLogger | str, open_enum_validator(TypeLogger)]
