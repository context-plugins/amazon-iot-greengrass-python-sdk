from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.permission_lambda_device_mount import PermissionLambdaDeviceMountOrStr


class LambdaDeviceMount(SdkBaseModel):
    path: str
    """The mount path for the device in the file system."""

    permission: Optional[PermissionLambdaDeviceMountOrStr] = UNSET
    """The permission to access the device: read/only (ro) or read/write (rw). Default: ro"""

    add_group_owner: Optional[bool] = Field(default=UNSET, alias="addGroupOwner")
    """Whether or not to add the component's system user as an owner of the device. Default: false"""


class LambdaDeviceMountDict(TypedDict):
    path: str
    permission: NotRequired[PermissionLambdaDeviceMountOrStr]
    add_group_owner: NotRequired[bool]
