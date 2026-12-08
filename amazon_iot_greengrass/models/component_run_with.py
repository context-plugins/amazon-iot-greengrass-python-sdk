from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .system_resource_limits import SystemResourceLimits, SystemResourceLimitsDict


class ComponentRunWith(SdkBaseModel):
    posix_user: Optional[str] = Field(default=UNSET, alias="posixUser")
    """The POSIX system user and, optionally, group to use to run this component on Linux core devices. The user, and
    group if specified, must exist on each Linux core device. Specify the user and group separated by a colon (:) in the
    following format: user:group. The group is optional. If you don't specify a group, the IoT Greengrass Core software
    uses the primary user for the group. If you omit this parameter, the IoT Greengrass Core software uses the default
    system user and group that you configure on the Greengrass nucleus component. For more information, see Configure
    the user and group that run"""

    system_resource_limits: Optional[SystemResourceLimits] = Field(default=UNSET, alias="systemResourceLimits")
    windows_user: Optional[str] = Field(default=UNSET, alias="windowsUser")
    """The Windows user to use to run this component on Windows core devices. The user must exist on each Windows core
    device, and its name and password must be in the LocalSystem account's Credentials Manager instance. If you omit
    this parameter, the IoT Greengrass Core software uses the default Windows user that you configure on the Greengrass
    nucleus component. For more information, see Configure the user and group that run components."""


class ComponentRunWithDict(TypedDict):
    posix_user: NotRequired[str]
    system_resource_limits: NotRequired[SystemResourceLimitsDict]
    windows_user: NotRequired[str]
