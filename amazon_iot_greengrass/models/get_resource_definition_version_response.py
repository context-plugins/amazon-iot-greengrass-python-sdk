from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .resource_definition_version import ResourceDefinitionVersion, ResourceDefinitionVersionDict


class GetResourceDefinitionVersionResponse(SdkBaseModel):
    arn: Optional[str] = Field(default=UNSET, alias="Arn")
    """Arn of the resource definition version."""

    creation_timestamp: Optional[str] = Field(default=UNSET, alias="CreationTimestamp")
    """The time, in milliseconds since the epoch, when the resource definition version was created."""

    definition: Optional[ResourceDefinitionVersion] = Field(default=UNSET, alias="Definition")
    id: Optional[str] = Field(default=UNSET, alias="Id")
    """The ID of the resource definition version."""

    version: Optional[str] = Field(default=UNSET, alias="Version")
    """The version of the resource definition version."""


class GetResourceDefinitionVersionResponseDict(TypedDict):
    arn: NotRequired[str]
    creation_timestamp: NotRequired[str]
    definition: NotRequired[ResourceDefinitionVersionDict]
    id: NotRequired[str]
    version: NotRequired[str]
