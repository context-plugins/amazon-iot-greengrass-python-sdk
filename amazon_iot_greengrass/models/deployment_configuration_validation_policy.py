from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DeploymentConfigurationValidationPolicy(SdkBaseModel):
    timeout_in_seconds: Optional[int] = Field(default=UNSET, alias="timeoutInSeconds")
    """The amount of time in seconds that a component can validate its configuration updates. If the validation time
    exceeds this timeout, then the deployment proceeds for the device. Default: 30"""


class DeploymentConfigurationValidationPolicyDict(TypedDict):
    timeout_in_seconds: NotRequired[int]
