from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .device_definition_version import DeviceDefinitionVersion, DeviceDefinitionVersionDict


class GreengrassDefinitionDevicesRequest(SdkBaseModel):
    initial_version: Optional[DeviceDefinitionVersion] = Field(default=UNSET, alias="InitialVersion")
    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the device definition."""

    tags: Optional[dict[str, str]] = UNSET
    """Tag(s) to add to the new resource."""


class GreengrassDefinitionDevicesRequestDict(TypedDict):
    initial_version: NotRequired[DeviceDefinitionVersionDict]
    name: NotRequired[str]
    tags: NotRequired[dict[str, str]]
