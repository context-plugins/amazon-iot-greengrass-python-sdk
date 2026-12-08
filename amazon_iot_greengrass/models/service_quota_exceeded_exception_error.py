from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ServiceQuotaExceededExceptionError(SdkBaseModel):
    message: str
    resource_id: Optional[str] = Field(default=UNSET, alias="resourceId")
    """The ID of the resource that exceeds the service quota."""

    resource_type: Optional[str] = Field(default=UNSET, alias="resourceType")
    """The type of the resource that exceeds the service quota."""

    quota_code: str = Field(alias="quotaCode")
    """The code for the quota in Service Quotas."""

    service_code: str = Field(alias="serviceCode")
    """The code for the service in Service Quotas."""


class ServiceQuotaExceededExceptionErrorDict(TypedDict):
    message: str
    resource_id: NotRequired[str]
    resource_type: NotRequired[str]
    quota_code: str
    service_code: str
