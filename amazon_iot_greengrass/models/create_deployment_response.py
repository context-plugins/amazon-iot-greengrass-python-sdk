from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateDeploymentResponse(SdkBaseModel):
    deployment_id: Optional[str] = Field(default=UNSET, alias="deploymentId")
    """The ID of the deployment."""

    iot_job_id: Optional[str] = Field(default=UNSET, alias="iotJobId")
    """The ID of the IoT job that applies the deployment to target devices."""

    iot_job_arn: Optional[str] = Field(default=UNSET, alias="iotJobArn")
    """The ARN of the IoT job that applies the deployment to target devices."""


class CreateDeploymentResponseDict(TypedDict):
    deployment_id: NotRequired[str]
    iot_job_id: NotRequired[str]
    iot_job_arn: NotRequired[str]
