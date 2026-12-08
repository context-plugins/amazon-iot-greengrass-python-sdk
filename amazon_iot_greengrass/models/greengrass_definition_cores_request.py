from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .core_definition_version import CoreDefinitionVersion, CoreDefinitionVersionDict


class GreengrassDefinitionCoresRequest(SdkBaseModel):
    initial_version: Optional[CoreDefinitionVersion] = Field(default=UNSET, alias="InitialVersion")
    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the core definition."""

    tags: Optional[dict[str, str]] = UNSET
    """Tag(s) to add to the new resource."""


class GreengrassDefinitionCoresRequestDict(TypedDict):
    initial_version: NotRequired[CoreDefinitionVersionDict]
    name: NotRequired[str]
    tags: NotRequired[dict[str, str]]
