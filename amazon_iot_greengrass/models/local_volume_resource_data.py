from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .group_owner_setting import GroupOwnerSetting, GroupOwnerSettingDict


class LocalVolumeResourceData(SdkBaseModel):
    destination_path: Optional[str] = Field(default=UNSET, alias="DestinationPath")
    """The absolute local path of the resource inside the Lambda environment."""

    group_owner_setting: Optional[GroupOwnerSetting] = Field(default=UNSET, alias="GroupOwnerSetting")
    source_path: Optional[str] = Field(default=UNSET, alias="SourcePath")
    """The local absolute path of the volume resource on the host. The source path for a volume resource type cannot
    start with ''/sys''."""


class LocalVolumeResourceDataDict(TypedDict):
    destination_path: NotRequired[str]
    group_owner_setting: NotRequired[GroupOwnerSettingDict]
    source_path: NotRequired[str]
