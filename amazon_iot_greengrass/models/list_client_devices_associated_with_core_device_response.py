from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .associated_client_device import AssociatedClientDevice, AssociatedClientDeviceDict


class ListClientDevicesAssociatedWithCoreDeviceResponse(SdkBaseModel):
    associated_client_devices: Optional[list[AssociatedClientDevice]] = Field(
        default=UNSET, alias="associatedClientDevices"
    )
    """A list that describes the client devices that are associated with the core device."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token for the next set of results, or null if there are no additional results."""


class ListClientDevicesAssociatedWithCoreDeviceResponseDict(TypedDict):
    associated_client_devices: NotRequired[list[AssociatedClientDeviceDict]]
    next_token: NotRequired[str]
