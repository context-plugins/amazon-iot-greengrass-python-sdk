from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .device import Device, DeviceDict


class DeviceDefinitionVersion(SdkBaseModel):
    devices: Optional[list[Device]] = Field(default=UNSET, alias="Devices")
    """A list of devices in the definition version."""


class DeviceDefinitionVersionDict(TypedDict):
    devices: NotRequired[list[DeviceDict]]
