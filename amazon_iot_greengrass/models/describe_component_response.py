from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .cloud_component_status import CloudComponentStatus, CloudComponentStatusDict
from .component_platform import ComponentPlatform, ComponentPlatformDict


class DescribeComponentResponse(SdkBaseModel):
    arn: Optional[str] = UNSET
    """The ARN of the component version."""

    component_name: Optional[str] = Field(default=UNSET, alias="componentName")
    """The name of the component."""

    component_version: Optional[str] = Field(default=UNSET, alias="componentVersion")
    """The version of the component."""

    creation_timestamp: Optional[RFC3339DateTime] = Field(default=UNSET, alias="creationTimestamp")
    """The time at which the component was created, expressed in ISO 8601 format."""

    publisher: Optional[str] = UNSET
    """The publisher of the component version."""

    description: Optional[str] = UNSET
    """The description of the component version."""

    status: Optional[CloudComponentStatus] = UNSET
    platforms: Optional[list[ComponentPlatform]] = UNSET
    """The platforms that the component version supports."""

    tags: Optional[dict[str, str]] = UNSET
    """A list of key-value pairs that contain metadata for the resource. For more information, see Tag your resources in
    the IoT Greengrass V2 Developer Guide."""


class DescribeComponentResponseDict(TypedDict):
    arn: NotRequired[str]
    component_name: NotRequired[str]
    component_version: NotRequired[str]
    creation_timestamp: NotRequired[RFC3339DateTime]
    publisher: NotRequired[str]
    description: NotRequired[str]
    status: NotRequired[CloudComponentStatusDict]
    platforms: NotRequired[list[ComponentPlatformDict]]
    tags: NotRequired[dict[str, str]]
