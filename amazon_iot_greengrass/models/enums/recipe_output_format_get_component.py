from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class RecipeOutputFormatGetComponent(str, Enum):
    JSON = "JSON"
    YAML = "YAML"

    __str__ = str.__str__


RecipeOutputFormatGetComponentOrStr: TypeAlias = Annotated[
    RecipeOutputFormatGetComponent | str, open_enum_validator(RecipeOutputFormatGetComponent)
]
