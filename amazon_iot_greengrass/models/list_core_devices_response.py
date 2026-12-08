from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .core_device import CoreDevice, CoreDeviceDict


class ListCoreDevicesResponse(SdkBaseModel):
    core_devices: Optional[list[CoreDevice]] = Field(default=UNSET, alias="coreDevices")
    """A list that summarizes each core device."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token for the next set of results, or null if there are no additional results."""


class ListCoreDevicesResponseDict(TypedDict):
    core_devices: NotRequired[list[CoreDeviceDict]]
    next_token: NotRequired[str]
