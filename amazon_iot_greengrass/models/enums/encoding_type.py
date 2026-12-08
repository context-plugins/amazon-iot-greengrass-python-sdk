from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class EncodingType(str, Enum):
    """The expected encoding type of the input payload for the function. The default is ''json''."""

    BINARY = "binary"
    JSON = "json"

    __str__ = str.__str__


EncodingTypeOrStr: TypeAlias = Annotated[EncodingType | str, open_enum_validator(EncodingType)]
