from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .resource import Resource, ResourceDict


class ResourceDefinitionVersion(SdkBaseModel):
    resources: Optional[list[Resource]] = Field(default=UNSET, alias="Resources")
    """A list of resources."""


class ResourceDefinitionVersionDict(TypedDict):
    resources: NotRequired[list[ResourceDict]]
