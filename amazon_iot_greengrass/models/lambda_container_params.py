from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .lambda_device_mount import LambdaDeviceMount, LambdaDeviceMountDict
from .lambda_volume_mount import LambdaVolumeMount, LambdaVolumeMountDict


class LambdaContainerParams(SdkBaseModel):
    memory_size_in_kb: Optional[int] = Field(default=UNSET, alias="memorySizeInKB")
    """The memory size of the container, expressed in kilobytes. Default: 16384 (16 MB)"""

    mount_ro_sysfs: Optional[bool] = Field(default=UNSET, alias="mountROSysfs")
    """Whether or not the container can read information from the device's /sys folder. Default: false"""

    volumes: Optional[list[LambdaVolumeMount]] = UNSET
    """The list of volumes that the container can access."""

    devices: Optional[list[LambdaDeviceMount]] = UNSET
    """The list of system devices that the container can access."""


class LambdaContainerParamsDict(TypedDict):
    memory_size_in_kb: NotRequired[int]
    mount_ro_sysfs: NotRequired[bool]
    volumes: NotRequired[list[LambdaVolumeMountDict]]
    devices: NotRequired[list[LambdaDeviceMountDict]]
