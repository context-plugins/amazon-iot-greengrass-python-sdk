from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GroupOwnerSetting(SdkBaseModel):
    auto_add_group_owner: Optional[bool] = Field(default=UNSET, alias="AutoAddGroupOwner")
    """If true, AWS IoT Greengrass automatically adds the specified Linux OS group owner of the resource to the Lambda
    process privileges. Thus the Lambda process will have the file access permissions of the added Linux group."""

    group_owner: Optional[str] = Field(default=UNSET, alias="GroupOwner")
    """The name of the Linux OS group whose privileges will be added to the Lambda process. This field is optional."""


class GroupOwnerSettingDict(TypedDict):
    auto_add_group_owner: NotRequired[bool]
    group_owner: NotRequired[str]
