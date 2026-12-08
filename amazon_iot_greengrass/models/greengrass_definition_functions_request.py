from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .function_definition_version import FunctionDefinitionVersion, FunctionDefinitionVersionDict


class GreengrassDefinitionFunctionsRequest(SdkBaseModel):
    initial_version: Optional[FunctionDefinitionVersion] = Field(default=UNSET, alias="InitialVersion")
    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the function definition."""

    tags: Optional[dict[str, str]] = UNSET
    """Tag(s) to add to the new resource."""


class GreengrassDefinitionFunctionsRequestDict(TypedDict):
    initial_version: NotRequired[FunctionDefinitionVersionDict]
    name: NotRequired[str]
    tags: NotRequired[dict[str, str]]
