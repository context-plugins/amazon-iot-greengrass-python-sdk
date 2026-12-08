from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DefinitionInformation(SdkBaseModel):
    arn: Optional[str] = Field(default=UNSET, alias="Arn")
    """The ARN of the definition."""

    creation_timestamp: Optional[str] = Field(default=UNSET, alias="CreationTimestamp")
    """The time, in milliseconds since the epoch, when the definition was created."""

    id: Optional[str] = Field(default=UNSET, alias="Id")
    """The ID of the definition."""

    last_updated_timestamp: Optional[str] = Field(default=UNSET, alias="LastUpdatedTimestamp")
    """The time, in milliseconds since the epoch, when the definition was last updated."""

    latest_version: Optional[str] = Field(default=UNSET, alias="LatestVersion")
    """The ID of the latest version associated with the definition."""

    latest_version_arn: Optional[str] = Field(default=UNSET, alias="LatestVersionArn")
    """The ARN of the latest version associated with the definition."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the definition."""

    tags: Optional[dict[str, str]] = Field(default=UNSET, alias="Tags")
    """Tag(s) attached to the resource arn."""


class DefinitionInformationDict(TypedDict):
    arn: NotRequired[str]
    creation_timestamp: NotRequired[str]
    id: NotRequired[str]
    last_updated_timestamp: NotRequired[str]
    latest_version: NotRequired[str]
    latest_version_arn: NotRequired[str]
    name: NotRequired[str]
    tags: NotRequired[dict[str, str]]
