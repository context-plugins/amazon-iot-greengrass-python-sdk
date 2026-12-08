from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetGroupCertificateAuthorityResponse(SdkBaseModel):
    group_certificate_authority_arn: Optional[str] = Field(default=UNSET, alias="GroupCertificateAuthorityArn")
    """The ARN of the certificate authority for the group."""

    group_certificate_authority_id: Optional[str] = Field(default=UNSET, alias="GroupCertificateAuthorityId")
    """The ID of the certificate authority for the group."""

    pem_encoded_certificate: Optional[str] = Field(default=UNSET, alias="PemEncodedCertificate")
    """The PEM encoded certificate for the group."""


class GetGroupCertificateAuthorityResponseDict(TypedDict):
    group_certificate_authority_arn: NotRequired[str]
    group_certificate_authority_id: NotRequired[str]
    pem_encoded_certificate: NotRequired[str]
