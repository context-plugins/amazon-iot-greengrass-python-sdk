from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class RecipeOutputFormat(str, Enum):
    """The format of the recipe."""

    JSON = "JSON"
    YAML = "YAML"

    __str__ = str.__str__


RecipeOutputFormatOrStr: TypeAlias = Annotated[RecipeOutputFormat | str, open_enum_validator(RecipeOutputFormat)]
