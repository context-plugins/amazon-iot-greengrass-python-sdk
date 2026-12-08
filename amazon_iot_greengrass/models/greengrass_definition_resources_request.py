from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .resource_definition_version import ResourceDefinitionVersion, ResourceDefinitionVersionDict


class GreengrassDefinitionResourcesRequest(SdkBaseModel):
    initial_version: Optional[ResourceDefinitionVersion] = Field(default=UNSET, alias="InitialVersion")
    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the resource definition."""

    tags: Optional[dict[str, str]] = UNSET
    """Tag(s) to add to the new resource."""


class GreengrassDefinitionResourcesRequestDict(TypedDict):
    initial_version: NotRequired[ResourceDefinitionVersionDict]
    name: NotRequired[str]
    tags: NotRequired[dict[str, str]]
