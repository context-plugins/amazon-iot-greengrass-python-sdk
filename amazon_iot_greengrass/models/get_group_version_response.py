from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .group_version import GroupVersion, GroupVersionDict


class GetGroupVersionResponse(SdkBaseModel):
    arn: Optional[str] = Field(default=UNSET, alias="Arn")
    """The ARN of the group version."""

    creation_timestamp: Optional[str] = Field(default=UNSET, alias="CreationTimestamp")
    """The time, in milliseconds since the epoch, when the group version was created."""

    definition: Optional[GroupVersion] = Field(default=UNSET, alias="Definition")
    id: Optional[str] = Field(default=UNSET, alias="Id")
    """The ID of the group that the version is associated with."""

    version: Optional[str] = Field(default=UNSET, alias="Version")
    """The ID of the group version."""


class GetGroupVersionResponseDict(TypedDict):
    arn: NotRequired[str]
    creation_timestamp: NotRequired[str]
    definition: NotRequired[GroupVersionDict]
    id: NotRequired[str]
    version: NotRequired[str]
