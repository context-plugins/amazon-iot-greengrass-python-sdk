from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .disassociate_client_device_from_core_device_error_entry import (
    DisassociateClientDeviceFromCoreDeviceErrorEntry,
    DisassociateClientDeviceFromCoreDeviceErrorEntryDict,
)


class BatchDisassociateClientDeviceFromCoreDeviceResponse(SdkBaseModel):
    error_entries: Optional[list[DisassociateClientDeviceFromCoreDeviceErrorEntry]] = Field(
        default=UNSET, alias="errorEntries"
    )
    """The list of any errors for the entries in the request. Each error entry contains the name of the IoT thing that
    failed to disassociate."""


class BatchDisassociateClientDeviceFromCoreDeviceResponseDict(TypedDict):
    error_entries: NotRequired[list[DisassociateClientDeviceFromCoreDeviceErrorEntryDict]]
