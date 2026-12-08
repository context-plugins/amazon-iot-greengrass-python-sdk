from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GreengrassGroupsCertificateauthoritiesConfigurationExpiryRequest(SdkBaseModel):
    certificate_expiry_in_milliseconds: Optional[str] = Field(default=UNSET, alias="CertificateExpiryInMilliseconds")
    """The amount of time remaining before the certificate expires, in milliseconds."""


class GreengrassGroupsCertificateauthoritiesConfigurationExpiryRequestDict(TypedDict):
    certificate_expiry_in_milliseconds: NotRequired[str]
