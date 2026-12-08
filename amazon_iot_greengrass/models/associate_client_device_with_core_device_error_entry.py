from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AssociateClientDeviceWithCoreDeviceErrorEntry(SdkBaseModel):
    thing_name: Optional[str] = Field(default=UNSET, alias="thingName")
    """The name of the IoT thing whose associate request failed."""

    code: Optional[str] = UNSET
    """The error code for the request."""

    message: Optional[str] = UNSET
    """A message that provides additional information about the error."""


class AssociateClientDeviceWithCoreDeviceErrorEntryDict(TypedDict):
    thing_name: NotRequired[str]
    code: NotRequired[str]
    message: NotRequired[str]
