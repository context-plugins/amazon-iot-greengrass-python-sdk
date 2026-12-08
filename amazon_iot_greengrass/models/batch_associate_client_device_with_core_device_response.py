from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .associate_client_device_with_core_device_error_entry import (
    AssociateClientDeviceWithCoreDeviceErrorEntry,
    AssociateClientDeviceWithCoreDeviceErrorEntryDict,
)


class BatchAssociateClientDeviceWithCoreDeviceResponse(SdkBaseModel):
    error_entries: Optional[list[AssociateClientDeviceWithCoreDeviceErrorEntry]] = Field(
        default=UNSET, alias="errorEntries"
    )
    """The list of any errors for the entries in the request. Each error entry contains the name of the IoT thing that
    failed to associate."""


class BatchAssociateClientDeviceWithCoreDeviceResponseDict(TypedDict):
    error_entries: NotRequired[list[AssociateClientDeviceWithCoreDeviceErrorEntryDict]]
