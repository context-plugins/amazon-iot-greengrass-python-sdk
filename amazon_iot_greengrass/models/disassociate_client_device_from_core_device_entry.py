from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DisassociateClientDeviceFromCoreDeviceEntry(SdkBaseModel):
    thing_name: str = Field(alias="thingName")
    """The name of the IoT thing that represents the client device to disassociate."""


class DisassociateClientDeviceFromCoreDeviceEntryDict(TypedDict):
    thing_name: str
