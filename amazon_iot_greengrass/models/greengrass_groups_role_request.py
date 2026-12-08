from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GreengrassGroupsRoleRequest(SdkBaseModel):
    role_arn: str = Field(alias="RoleArn")
    """The ARN of the role you wish to associate with this group. The existence of the role is not validated."""


class GreengrassGroupsRoleRequestDict(TypedDict):
    role_arn: str
