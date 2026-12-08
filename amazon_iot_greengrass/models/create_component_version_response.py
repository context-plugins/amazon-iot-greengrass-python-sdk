from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .cloud_component_status import CloudComponentStatus, CloudComponentStatusDict


class CreateComponentVersionResponse(SdkBaseModel):
    arn: Optional[str] = UNSET
    """The ARN of the component version."""

    component_name: str = Field(alias="componentName")
    """The name of the component."""

    component_version: str = Field(alias="componentVersion")
    """The version of the component."""

    creation_timestamp: RFC3339DateTime = Field(alias="creationTimestamp")
    """The time at which the component was created, expressed in ISO 8601 format."""

    status: CloudComponentStatus


class CreateComponentVersionResponseDict(TypedDict):
    arn: NotRequired[str]
    component_name: str
    component_version: str
    creation_timestamp: RFC3339DateTime
    status: CloudComponentStatusDict
