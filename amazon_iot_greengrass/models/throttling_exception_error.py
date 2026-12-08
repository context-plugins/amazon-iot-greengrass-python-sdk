from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ThrottlingExceptionError(SdkBaseModel):
    message: str
    quota_code: Optional[str] = Field(default=UNSET, alias="quotaCode")
    """The code for the quota in Service Quotas."""

    service_code: Optional[str] = Field(default=UNSET, alias="serviceCode")
    """The code for the service in Service Quotas."""

    retry_after_seconds: Optional[int] = Field(default=UNSET, alias="retryAfterSeconds")
    """The amount of time to wait before you retry the request."""


class ThrottlingExceptionErrorDict(TypedDict):
    message: str
    quota_code: NotRequired[str]
    service_code: NotRequired[str]
    retry_after_seconds: NotRequired[int]
