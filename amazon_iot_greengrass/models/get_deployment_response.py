from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .component_deployment_specification import ComponentDeploymentSpecification, ComponentDeploymentSpecificationDict
from .deployment_io_t_job_configuration import DeploymentIoTJobConfiguration, DeploymentIoTJobConfigurationDict
from .deployment_policies import DeploymentPolicies, DeploymentPoliciesDict
from .enums.deployment_status import DeploymentStatusOrStr


class GetDeploymentResponse(SdkBaseModel):
    target_arn: Optional[str] = Field(default=UNSET, alias="targetArn")
    """The ARN of the target IoT thing or thing group."""

    revision_id: Optional[str] = Field(default=UNSET, alias="revisionId")
    """The revision number of the deployment."""

    deployment_id: Optional[str] = Field(default=UNSET, alias="deploymentId")
    """The ID of the deployment."""

    deployment_name: Optional[str] = Field(default=UNSET, alias="deploymentName")
    """The name of the deployment."""

    deployment_status: Optional[DeploymentStatusOrStr] = Field(default=UNSET, alias="deploymentStatus")
    """The status of the deployment."""

    iot_job_id: Optional[str] = Field(default=UNSET, alias="iotJobId")
    """The ID of the IoT job that applies the deployment to target devices."""

    iot_job_arn: Optional[str] = Field(default=UNSET, alias="iotJobArn")
    """The ARN of the IoT job that applies the deployment to target devices."""

    components: Optional[dict[str, ComponentDeploymentSpecification]] = UNSET
    """The components to deploy. This is a dictionary, where each key is the name of a component, and each key's value
    is the version and configuration to deploy for that component."""

    deployment_policies: Optional[DeploymentPolicies] = Field(default=UNSET, alias="deploymentPolicies")
    iot_job_configuration: Optional[DeploymentIoTJobConfiguration] = Field(default=UNSET, alias="iotJobConfiguration")
    creation_timestamp: Optional[RFC3339DateTime] = Field(default=UNSET, alias="creationTimestamp")
    """The time at which the deployment was created, expressed in ISO 8601 format."""

    is_latest_for_target: Optional[bool] = Field(default=UNSET, alias="isLatestForTarget")
    """Whether or not the deployment is the latest revision for its target."""

    parent_target_arn: Optional[str] = Field(default=UNSET, alias="parentTargetArn")
    """The parent deployment's target ARN within a subdeployment."""

    tags: Optional[dict[str, str]] = UNSET
    """A list of key-value pairs that contain metadata for the resource. For more information, see Tag your resources in
    the IoT Greengrass V2 Developer Guide."""


class GetDeploymentResponseDict(TypedDict):
    target_arn: NotRequired[str]
    revision_id: NotRequired[str]
    deployment_id: NotRequired[str]
    deployment_name: NotRequired[str]
    deployment_status: NotRequired[DeploymentStatusOrStr]
    iot_job_id: NotRequired[str]
    iot_job_arn: NotRequired[str]
    components: NotRequired[dict[str, ComponentDeploymentSpecificationDict]]
    deployment_policies: NotRequired[DeploymentPoliciesDict]
    iot_job_configuration: NotRequired[DeploymentIoTJobConfigurationDict]
    creation_timestamp: NotRequired[RFC3339DateTime]
    is_latest_for_target: NotRequired[bool]
    parent_target_arn: NotRequired[str]
    tags: NotRequired[dict[str, str]]
