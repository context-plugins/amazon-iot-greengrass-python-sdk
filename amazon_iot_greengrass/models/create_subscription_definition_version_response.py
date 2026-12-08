from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateSubscriptionDefinitionVersionResponse(SdkBaseModel):
    arn: Optional[str] = Field(default=UNSET, alias="Arn")
    """The ARN of the version."""

    creation_timestamp: Optional[str] = Field(default=UNSET, alias="CreationTimestamp")
    """The time, in milliseconds since the epoch, when the version was created."""

    id: Optional[str] = Field(default=UNSET, alias="Id")
    """The ID of the parent definition that the version is associated with."""

    version: Optional[str] = Field(default=UNSET, alias="Version")
    """The ID of the version."""


class CreateSubscriptionDefinitionVersionResponseDict(TypedDict):
    arn: NotRequired[str]
    creation_timestamp: NotRequired[str]
    id: NotRequired[str]
    version: NotRequired[str]
