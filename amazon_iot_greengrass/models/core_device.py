from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status import StatusOrStr


class CoreDevice(SdkBaseModel):
    core_device_thing_name: Optional[str] = Field(default=UNSET, alias="coreDeviceThingName")
    """The name of the core device. This is also the name of the IoT thing."""

    status: Optional[StatusOrStr] = UNSET
    """The status of the core device. Core devices can have the following statuses: HEALTHY – The IoT Greengrass Core
    software and all components run on the core device without issue. UNHEALTHY – The IoT Greengrass Core software or a
    component is in a failed state on the core device."""

    last_status_update_timestamp: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastStatusUpdateTimestamp")
    """The time at which the core device's status last updated, expressed in ISO 8601 format."""

    platform: Optional[str] = UNSET
    """The operating system platform that the core device runs."""

    architecture: Optional[str] = UNSET
    """The computer architecture of the core device."""

    runtime: Optional[str] = UNSET
    """The runtime for the core device. The runtime can be: aws_nucleus_classic aws_nucleus_lite"""


class CoreDeviceDict(TypedDict):
    core_device_thing_name: NotRequired[str]
    status: NotRequired[StatusOrStr]
    last_status_update_timestamp: NotRequired[RFC3339DateTime]
    platform: NotRequired[str]
    architecture: NotRequired[str]
    runtime: NotRequired[str]
