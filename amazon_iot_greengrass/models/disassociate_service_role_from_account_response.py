from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DisassociateServiceRoleFromAccountResponse(SdkBaseModel):
    disassociated_at: Optional[str] = Field(default=UNSET, alias="disassociatedAt")
    """The time when the service role was disassociated from IoT Greengrass for your Amazon Web Services account in this
    Amazon Web Services Region."""


class DisassociateServiceRoleFromAccountResponseDict(TypedDict):
    disassociated_at: NotRequired[str]
