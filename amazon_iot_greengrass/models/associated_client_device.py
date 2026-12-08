from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class AssociatedClientDevice(SdkBaseModel):
    thing_name: Optional[str] = Field(default=UNSET, alias="thingName")
    """The name of the IoT thing that represents the associated client device."""

    association_timestamp: Optional[RFC3339DateTime] = Field(default=UNSET, alias="associationTimestamp")
    """The time that the client device was associated, expressed in ISO 8601 format."""


class AssociatedClientDeviceDict(TypedDict):
    thing_name: NotRequired[str]
    association_timestamp: NotRequired[RFC3339DateTime]
