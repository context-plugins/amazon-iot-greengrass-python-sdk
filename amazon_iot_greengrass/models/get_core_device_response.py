from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_get_core_device_response import StatusGetCoreDeviceResponseOrStr


class GetCoreDeviceResponse(SdkBaseModel):
    core_device_thing_name: Optional[str] = Field(default=UNSET, alias="coreDeviceThingName")
    """The name of the core device. This is also the name of the IoT thing."""

    core_version: Optional[str] = Field(default=UNSET, alias="coreVersion")
    """The version of the IoT Greengrass Core software that the core device runs. This version is equivalent to the
    version of the Greengrass nucleus component that runs on the core device. For more information, see the Greengrass
    nucleus component in the IoT Greengrass V2 Developer Guide."""

    platform: Optional[str] = UNSET
    """The operating system platform that the core device runs."""

    architecture: Optional[str] = UNSET
    """The computer architecture of the core device."""

    runtime: Optional[str] = UNSET
    """The runtime for the core device. The runtime can be: aws_nucleus_classic aws_nucleus_lite"""

    status: Optional[StatusGetCoreDeviceResponseOrStr] = UNSET
    """The status of the core device. The core device status can be: HEALTHY – The IoT Greengrass Core software and all
    components run on the core device without issue. UNHEALTHY – The IoT Greengrass Core software or a component is in a
    failed state on the core device."""

    last_status_update_timestamp: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastStatusUpdateTimestamp")
    """The time at which the core device's status last updated, expressed in ISO 8601 format."""

    tags: Optional[dict[str, str]] = UNSET
    """A list of key-value pairs that contain metadata for the resource. For more information, see Tag your resources in
    the IoT Greengrass V2 Developer Guide."""


class GetCoreDeviceResponseDict(TypedDict):
    core_device_thing_name: NotRequired[str]
    core_version: NotRequired[str]
    platform: NotRequired[str]
    architecture: NotRequired[str]
    runtime: NotRequired[str]
    status: NotRequired[StatusGetCoreDeviceResponseOrStr]
    last_status_update_timestamp: NotRequired[RFC3339DateTime]
    tags: NotRequired[dict[str, str]]
