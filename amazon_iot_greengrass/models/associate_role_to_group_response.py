from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AssociateRoleToGroupResponse(SdkBaseModel):
    associated_at: Optional[str] = Field(default=UNSET, alias="AssociatedAt")
    """The time, in milliseconds since the epoch, when the role ARN was associated with the group."""


class AssociateRoleToGroupResponseDict(TypedDict):
    associated_at: NotRequired[str]
