from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .group_owner_setting import GroupOwnerSetting, GroupOwnerSettingDict


class LocalDeviceResourceData(SdkBaseModel):
    group_owner_setting: Optional[GroupOwnerSetting] = Field(default=UNSET, alias="GroupOwnerSetting")
    source_path: Optional[str] = Field(default=UNSET, alias="SourcePath")
    """The local absolute path of the device resource. The source path for a device resource can refer only to a
    character device or block device under ''/dev''."""


class LocalDeviceResourceDataDict(TypedDict):
    group_owner_setting: NotRequired[GroupOwnerSettingDict]
    source_path: NotRequired[str]
