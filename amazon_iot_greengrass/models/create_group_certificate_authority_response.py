from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateGroupCertificateAuthorityResponse(SdkBaseModel):
    group_certificate_authority_arn: Optional[str] = Field(default=UNSET, alias="GroupCertificateAuthorityArn")
    """The ARN of the group certificate authority."""


class CreateGroupCertificateAuthorityResponseDict(TypedDict):
    group_certificate_authority_arn: NotRequired[str]
