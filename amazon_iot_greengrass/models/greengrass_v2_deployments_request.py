from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .component_deployment_specification import ComponentDeploymentSpecification, ComponentDeploymentSpecificationDict
from .deployment_io_t_job_configuration import DeploymentIoTJobConfiguration, DeploymentIoTJobConfigurationDict
from .deployment_policies import DeploymentPolicies, DeploymentPoliciesDict


class GreengrassV2DeploymentsRequest(SdkBaseModel):
    target_arn: str = Field(alias="targetArn")
    """The ARN of the target IoT thing or thing group. When creating a subdeployment, the targetARN can only be a thing
    group."""

    deployment_name: Optional[str] = Field(default=UNSET, alias="deploymentName")
    """The name of the deployment."""

    components: Optional[dict[str, ComponentDeploymentSpecification]] = UNSET
    """The components to deploy. This is a dictionary, where each key is the name of a component, and each key's value
    is the version and configuration to deploy for that component."""

    iot_job_configuration: Optional[DeploymentIoTJobConfiguration] = Field(default=UNSET, alias="iotJobConfiguration")
    deployment_policies: Optional[DeploymentPolicies] = Field(default=UNSET, alias="deploymentPolicies")
    parent_target_arn: Optional[str] = Field(default=UNSET, alias="parentTargetArn")
    """The parent deployment's target ARN within a subdeployment."""

    tags: Optional[dict[str, str]] = UNSET
    """A list of key-value pairs that contain metadata for the resource. For more information, see Tag your resources in
    the IoT Greengrass V2 Developer Guide."""

    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """A unique, case-sensitive identifier that you can provide to ensure that the request is idempotent. Idempotency
    means that the request is successfully processed only once, even if you send the request multiple times. When a
    request succeeds, and you specify the same client token for subsequent successful requests, the IoT Greengrass V2
    service returns the successful response that it caches from the previous request. IoT Greengrass V2 caches
    successful responses for idempotent requests for up to 8 hours."""


class GreengrassV2DeploymentsRequestDict(TypedDict):
    target_arn: str
    deployment_name: NotRequired[str]
    components: NotRequired[dict[str, ComponentDeploymentSpecificationDict]]
    iot_job_configuration: NotRequired[DeploymentIoTJobConfigurationDict]
    deployment_policies: NotRequired[DeploymentPoliciesDict]
    parent_target_arn: NotRequired[str]
    tags: NotRequired[dict[str, str]]
    client_token: NotRequired[str]
