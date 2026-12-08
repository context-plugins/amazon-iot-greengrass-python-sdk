from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class InputPayloadEncodingType(str, Enum):
    """The encoding type that the Lambda function supports. Default: json"""

    JSON = "json"
    BINARY = "binary"

    __str__ = str.__str__


InputPayloadEncodingTypeOrStr: TypeAlias = Annotated[
    InputPayloadEncodingType | str, open_enum_validator(InputPayloadEncodingType)
]
