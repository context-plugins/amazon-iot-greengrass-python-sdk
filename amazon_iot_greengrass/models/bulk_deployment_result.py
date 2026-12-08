from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.deployment_type import DeploymentTypeOrStr
from .error_detail import ErrorDetail, ErrorDetailDict


class BulkDeploymentResult(SdkBaseModel):
    created_at: Optional[str] = Field(default=UNSET, alias="CreatedAt")
    """The time, in ISO format, when the deployment was created."""

    deployment_arn: Optional[str] = Field(default=UNSET, alias="DeploymentArn")
    """The ARN of the group deployment."""

    deployment_id: Optional[str] = Field(default=UNSET, alias="DeploymentId")
    """The ID of the group deployment."""

    deployment_status: Optional[str] = Field(default=UNSET, alias="DeploymentStatus")
    """The current status of the group deployment: ''InProgress'', ''Building'', ''Success'', or ''Failure''."""

    deployment_type: Optional[DeploymentTypeOrStr] = Field(default=UNSET, alias="DeploymentType")
    """The type of the deployment."""

    error_details: Optional[list[ErrorDetail]] = Field(default=UNSET, alias="ErrorDetails")
    """Details about the error."""

    error_message: Optional[str] = Field(default=UNSET, alias="ErrorMessage")
    """The error message for a failed deployment"""

    group_arn: Optional[str] = Field(default=UNSET, alias="GroupArn")
    """The ARN of the Greengrass group."""


class BulkDeploymentResultDict(TypedDict):
    created_at: NotRequired[str]
    deployment_arn: NotRequired[str]
    deployment_id: NotRequired[str]
    deployment_status: NotRequired[str]
    deployment_type: NotRequired[DeploymentTypeOrStr]
    error_details: NotRequired[list[ErrorDetailDict]]
    error_message: NotRequired[str]
    group_arn: NotRequired[str]
