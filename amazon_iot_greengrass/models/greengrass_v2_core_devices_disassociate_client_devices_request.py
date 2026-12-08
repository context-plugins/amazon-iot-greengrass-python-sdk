from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .disassociate_client_device_from_core_device_entry import (
    DisassociateClientDeviceFromCoreDeviceEntry,
    DisassociateClientDeviceFromCoreDeviceEntryDict,
)


class GreengrassV2CoreDevicesDisassociateClientDevicesRequest(SdkBaseModel):
    entries: Optional[list[DisassociateClientDeviceFromCoreDeviceEntry]] = UNSET
    """The list of client devices to disassociate."""


class GreengrassV2CoreDevicesDisassociateClientDevicesRequestDict(TypedDict):
    entries: NotRequired[list[DisassociateClientDeviceFromCoreDeviceEntryDict]]
