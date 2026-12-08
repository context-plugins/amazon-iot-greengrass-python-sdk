from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .component_platform import ComponentPlatform, ComponentPlatformDict


class ComponentLatestVersion(SdkBaseModel):
    arn: Optional[str] = UNSET
    """The ARN of the component version."""

    component_version: Optional[str] = Field(default=UNSET, alias="componentVersion")
    """The version of the component."""

    creation_timestamp: Optional[RFC3339DateTime] = Field(default=UNSET, alias="creationTimestamp")
    """The time at which the component was created, expressed in ISO 8601 format."""

    description: Optional[str] = UNSET
    """The description of the component version."""

    publisher: Optional[str] = UNSET
    """The publisher of the component version."""

    platforms: Optional[list[ComponentPlatform]] = UNSET
    """The platforms that the component version supports."""


class ComponentLatestVersionDict(TypedDict):
    arn: NotRequired[str]
    component_version: NotRequired[str]
    creation_timestamp: NotRequired[RFC3339DateTime]
    description: NotRequired[str]
    publisher: NotRequired[str]
    platforms: NotRequired[list[ComponentPlatformDict]]
