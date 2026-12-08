from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ResetDeploymentsResponse(SdkBaseModel):
    deployment_arn: Optional[str] = Field(default=UNSET, alias="DeploymentArn")
    """The ARN of the deployment."""

    deployment_id: Optional[str] = Field(default=UNSET, alias="DeploymentId")
    """The ID of the deployment."""


class ResetDeploymentsResponseDict(TypedDict):
    deployment_arn: NotRequired[str]
    deployment_id: NotRequired[str]
