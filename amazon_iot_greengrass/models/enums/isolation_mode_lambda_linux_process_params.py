from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class IsolationModeLambdaLinuxProcessParams(str, Enum):
    """The isolation mode for the process that contains the Lambda function. The process can run in an isolated runtime
    environment inside the IoT Greengrass container, or as a regular process outside any container. Default:
    GreengrassContainer"""

    GREENGRASS_CONTAINER = "GreengrassContainer"
    NO_CONTAINER = "NoContainer"

    __str__ = str.__str__


IsolationModeLambdaLinuxProcessParamsOrStr: TypeAlias = Annotated[
    IsolationModeLambdaLinuxProcessParams | str, open_enum_validator(IsolationModeLambdaLinuxProcessParams)
]
