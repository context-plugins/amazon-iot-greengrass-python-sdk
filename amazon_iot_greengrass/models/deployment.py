from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.deployment_status import DeploymentStatusOrStr


class Deployment(SdkBaseModel):
    target_arn: Optional[str] = Field(default=UNSET, alias="targetArn")
    """The ARN of the target IoT thing or thing group. When creating a subdeployment, the targetARN can only be a thing
    group."""

    revision_id: Optional[str] = Field(default=UNSET, alias="revisionId")
    """The revision number of the deployment."""

    deployment_id: Optional[str] = Field(default=UNSET, alias="deploymentId")
    """The ID of the deployment."""

    deployment_name: Optional[str] = Field(default=UNSET, alias="deploymentName")
    """The name of the deployment."""

    creation_timestamp: Optional[RFC3339DateTime] = Field(default=UNSET, alias="creationTimestamp")
    """The time at which the deployment was created, expressed in ISO 8601 format."""

    deployment_status: Optional[DeploymentStatusOrStr] = Field(default=UNSET, alias="deploymentStatus")
    """The status of the deployment."""

    is_latest_for_target: Optional[bool] = Field(default=UNSET, alias="isLatestForTarget")
    """Whether or not the deployment is the latest revision for its target."""

    parent_target_arn: Optional[str] = Field(default=UNSET, alias="parentTargetArn")
    """The parent deployment's target ARN within a subdeployment."""


class DeploymentDict(TypedDict):
    target_arn: NotRequired[str]
    revision_id: NotRequired[str]
    deployment_id: NotRequired[str]
    deployment_name: NotRequired[str]
    creation_timestamp: NotRequired[RFC3339DateTime]
    deployment_status: NotRequired[DeploymentStatusOrStr]
    is_latest_for_target: NotRequired[bool]
    parent_target_arn: NotRequired[str]
