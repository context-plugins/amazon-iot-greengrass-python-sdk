from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.permission_lambda_volume_mount import PermissionLambdaVolumeMountOrStr


class LambdaVolumeMount(SdkBaseModel):
    source_path: str = Field(alias="sourcePath")
    """The path to the physical volume in the file system."""

    destination_path: str = Field(alias="destinationPath")
    """The path to the logical volume in the file system."""

    permission: Optional[PermissionLambdaVolumeMountOrStr] = UNSET
    """The permission to access the volume: read/only (ro) or read/write (rw). Default: ro"""

    add_group_owner: Optional[bool] = Field(default=UNSET, alias="addGroupOwner")
    """Whether or not to add the IoT Greengrass user group as an owner of the volume. Default: false"""


class LambdaVolumeMountDict(TypedDict):
    source_path: str
    destination_path: str
    permission: NotRequired[PermissionLambdaVolumeMountOrStr]
    add_group_owner: NotRequired[bool]
