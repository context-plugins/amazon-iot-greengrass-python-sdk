from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetServiceRoleForAccountResponse(SdkBaseModel):
    associated_at: Optional[str] = Field(default=UNSET, alias="associatedAt")
    """The time when the service role was associated with IoT Greengrass for your Amazon Web Services account in this
    Amazon Web Services Region."""

    role_arn: Optional[str] = Field(default=UNSET, alias="roleArn")
    """The ARN of the service role that is associated with IoT Greengrass for your Amazon Web Services account in this
    Amazon Web Services Region."""


class GetServiceRoleForAccountResponseDict(TypedDict):
    associated_at: NotRequired[str]
    role_arn: NotRequired[str]
