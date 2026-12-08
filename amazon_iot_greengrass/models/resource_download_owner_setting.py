from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.group_permission import GroupPermissionOrStr


class ResourceDownloadOwnerSetting(SdkBaseModel):
    group_owner: str = Field(alias="GroupOwner")
    """The group owner of the resource. This is the name of an existing Linux OS group on the system or a GID. The
    group's permissions are added to the Lambda process."""

    group_permission: GroupPermissionOrStr = Field(alias="GroupPermission")
    """The permissions that the group owner has to the resource. Valid values are ''rw'' (read/write) or ''ro''
    (read-only)."""


class ResourceDownloadOwnerSettingDict(TypedDict):
    group_owner: str
    group_permission: GroupPermissionOrStr
