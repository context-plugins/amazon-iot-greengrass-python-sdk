from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.recipe_output_format import RecipeOutputFormatOrStr


class GetComponentResponse(SdkBaseModel):
    recipe_output_format: RecipeOutputFormatOrStr = Field(alias="recipeOutputFormat")
    """The format of the recipe."""

    recipe: str
    """The recipe of the component version."""

    tags: Optional[dict[str, str]] = UNSET
    """A list of key-value pairs that contain metadata for the resource. For more information, see Tag your resources in
    the IoT Greengrass V2 Developer Guide."""


class GetComponentResponseDict(TypedDict):
    recipe_output_format: RecipeOutputFormatOrStr
    recipe: str
    tags: NotRequired[dict[str, str]]
