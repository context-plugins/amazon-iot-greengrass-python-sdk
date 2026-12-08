from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .associate_client_device_with_core_device_entry import (
    AssociateClientDeviceWithCoreDeviceEntry,
    AssociateClientDeviceWithCoreDeviceEntryDict,
)


class GreengrassV2CoreDevicesAssociateClientDevicesRequest(SdkBaseModel):
    entries: Optional[list[AssociateClientDeviceWithCoreDeviceEntry]] = UNSET
    """The list of client devices to associate."""


class GreengrassV2CoreDevicesAssociateClientDevicesRequestDict(TypedDict):
    entries: NotRequired[list[AssociateClientDeviceWithCoreDeviceEntryDict]]
