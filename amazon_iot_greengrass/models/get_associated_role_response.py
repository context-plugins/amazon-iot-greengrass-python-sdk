from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetAssociatedRoleResponse(SdkBaseModel):
    associated_at: Optional[str] = Field(default=UNSET, alias="AssociatedAt")
    """The time when the role was associated with the group."""

    role_arn: Optional[str] = Field(default=UNSET, alias="RoleArn")
    """The ARN of the role that is associated with the group."""


class GetAssociatedRoleResponseDict(TypedDict):
    associated_at: NotRequired[str]
    role_arn: NotRequired[str]
