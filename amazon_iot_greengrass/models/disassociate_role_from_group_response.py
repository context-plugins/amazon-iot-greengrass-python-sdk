from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DisassociateRoleFromGroupResponse(SdkBaseModel):
    disassociated_at: Optional[str] = Field(default=UNSET, alias="DisassociatedAt")
    """The time, in milliseconds since the epoch, when the role was disassociated from the group."""


class DisassociateRoleFromGroupResponseDict(TypedDict):
    disassociated_at: NotRequired[str]
