from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .group_certificate_authority_properties import (
    GroupCertificateAuthorityProperties,
    GroupCertificateAuthorityPropertiesDict,
)


class ListGroupCertificateAuthoritiesResponse(SdkBaseModel):
    group_certificate_authorities: Optional[list[GroupCertificateAuthorityProperties]] = Field(
        default=UNSET, alias="GroupCertificateAuthorities"
    )
    """A list of certificate authorities associated with the group."""


class ListGroupCertificateAuthoritiesResponseDict(TypedDict):
    group_certificate_authorities: NotRequired[list[GroupCertificateAuthorityPropertiesDict]]
