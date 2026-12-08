from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.deployment_type import DeploymentTypeOrStr
from .error_detail import ErrorDetail, ErrorDetailDict


class GetDeploymentStatusResponse(SdkBaseModel):
    deployment_status: Optional[str] = Field(default=UNSET, alias="DeploymentStatus")
    """The status of the deployment: ''InProgress'', ''Building'', ''Success'', or ''Failure''."""

    deployment_type: Optional[DeploymentTypeOrStr] = Field(default=UNSET, alias="DeploymentType")
    """The type of the deployment."""

    error_details: Optional[list[ErrorDetail]] = Field(default=UNSET, alias="ErrorDetails")
    """Error details"""

    error_message: Optional[str] = Field(default=UNSET, alias="ErrorMessage")
    """Error message"""

    updated_at: Optional[str] = Field(default=UNSET, alias="UpdatedAt")
    """The time, in milliseconds since the epoch, when the deployment status was updated."""


class GetDeploymentStatusResponseDict(TypedDict):
    deployment_status: NotRequired[str]
    deployment_type: NotRequired[DeploymentTypeOrStr]
    error_details: NotRequired[list[ErrorDetailDict]]
    error_message: NotRequired[str]
    updated_at: NotRequired[str]
