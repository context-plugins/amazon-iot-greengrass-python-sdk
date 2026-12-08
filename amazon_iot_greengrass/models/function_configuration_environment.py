from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .function_execution_config import FunctionExecutionConfig, FunctionExecutionConfigDict
from .resource_access_policy import ResourceAccessPolicy, ResourceAccessPolicyDict


class FunctionConfigurationEnvironment(SdkBaseModel):
    access_sysfs: Optional[bool] = Field(default=UNSET, alias="AccessSysfs")
    """If true, the Lambda function is allowed to access the host's /sys folder. Use this when the Lambda function needs
    to read device information from /sys. This setting applies only when you run the Lambda function in a Greengrass
    container."""

    execution: Optional[FunctionExecutionConfig] = Field(default=UNSET, alias="Execution")
    resource_access_policies: Optional[list[ResourceAccessPolicy]] = Field(
        default=UNSET, alias="ResourceAccessPolicies"
    )
    """A list of the resources, with their permissions, to which the Lambda function will be granted access. A Lambda
    function can have at most 10 resources. ResourceAccessPolicies apply only when you run the Lambda function in a
    Greengrass container."""

    variables: Optional[dict[str, str]] = Field(default=UNSET, alias="Variables")
    """Environment variables for the Lambda function's configuration."""


class FunctionConfigurationEnvironmentDict(TypedDict):
    access_sysfs: NotRequired[bool]
    execution: NotRequired[FunctionExecutionConfigDict]
    resource_access_policies: NotRequired[list[ResourceAccessPolicyDict]]
    variables: NotRequired[dict[str, str]]
