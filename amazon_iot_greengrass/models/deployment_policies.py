from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .deployment_component_update_policy import DeploymentComponentUpdatePolicy, DeploymentComponentUpdatePolicyDict
from .deployment_configuration_validation_policy import (
    DeploymentConfigurationValidationPolicy,
    DeploymentConfigurationValidationPolicyDict,
)
from .enums.failure_handling_policy import FailureHandlingPolicyOrStr


class DeploymentPolicies(SdkBaseModel):
    failure_handling_policy: Optional[FailureHandlingPolicyOrStr] = Field(default=UNSET, alias="failureHandlingPolicy")
    """The failure handling policy for the configuration deployment. This policy defines what to do if the deployment
    fails. Default: ROLLBACK"""

    component_update_policy: Optional[DeploymentComponentUpdatePolicy] = Field(
        default=UNSET, alias="componentUpdatePolicy"
    )
    configuration_validation_policy: Optional[DeploymentConfigurationValidationPolicy] = Field(
        default=UNSET, alias="configurationValidationPolicy"
    )


class DeploymentPoliciesDict(TypedDict):
    failure_handling_policy: NotRequired[FailureHandlingPolicyOrStr]
    component_update_policy: NotRequired[DeploymentComponentUpdatePolicyDict]
    configuration_validation_policy: NotRequired[DeploymentConfigurationValidationPolicyDict]
