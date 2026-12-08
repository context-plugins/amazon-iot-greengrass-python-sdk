from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UpdateGroupCertificateConfigurationResponse(SdkBaseModel):
    certificate_authority_expiry_in_milliseconds: Optional[str] = Field(
        default=UNSET, alias="CertificateAuthorityExpiryInMilliseconds"
    )
    """The amount of time remaining before the certificate authority expires, in milliseconds."""

    certificate_expiry_in_milliseconds: Optional[str] = Field(default=UNSET, alias="CertificateExpiryInMilliseconds")
    """The amount of time remaining before the certificate expires, in milliseconds."""

    group_id: Optional[str] = Field(default=UNSET, alias="GroupId")
    """The ID of the group certificate configuration."""


class UpdateGroupCertificateConfigurationResponseDict(TypedDict):
    certificate_authority_expiry_in_milliseconds: NotRequired[str]
    certificate_expiry_in_milliseconds: NotRequired[str]
    group_id: NotRequired[str]
