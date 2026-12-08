from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .bulk_deployment_metrics import BulkDeploymentMetrics, BulkDeploymentMetricsDict
from .enums.bulk_deployment_status import BulkDeploymentStatusOrStr
from .error_detail import ErrorDetail, ErrorDetailDict


class GetBulkDeploymentStatusResponse(SdkBaseModel):
    bulk_deployment_metrics: Optional[BulkDeploymentMetrics] = Field(default=UNSET, alias="BulkDeploymentMetrics")
    bulk_deployment_status: Optional[BulkDeploymentStatusOrStr] = Field(default=UNSET, alias="BulkDeploymentStatus")
    """The status of the bulk deployment."""

    created_at: Optional[str] = Field(default=UNSET, alias="CreatedAt")
    """The time, in ISO format, when the deployment was created."""

    error_details: Optional[list[ErrorDetail]] = Field(default=UNSET, alias="ErrorDetails")
    """Error details"""

    error_message: Optional[str] = Field(default=UNSET, alias="ErrorMessage")
    """Error message"""

    tags: Optional[dict[str, str]] = UNSET
    """Tag(s) attached to the resource arn."""


class GetBulkDeploymentStatusResponseDict(TypedDict):
    bulk_deployment_metrics: NotRequired[BulkDeploymentMetricsDict]
    bulk_deployment_status: NotRequired[BulkDeploymentStatusOrStr]
    created_at: NotRequired[str]
    error_details: NotRequired[list[ErrorDetailDict]]
    error_message: NotRequired[str]
    tags: NotRequired[dict[str, str]]
