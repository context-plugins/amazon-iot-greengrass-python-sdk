from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .component_dependency_requirement import ComponentDependencyRequirement, ComponentDependencyRequirementDict
from .component_platform import ComponentPlatform, ComponentPlatformDict
from .lambda_execution_parameters import LambdaExecutionParameters, LambdaExecutionParametersDict


class LambdaFunctionRecipeSource(SdkBaseModel):
    lambda_arn: str = Field(alias="lambdaArn")
    """The ARN of the Lambda function. The ARN must include the version of the function to import. You can't use version
    aliases like $LATEST."""

    component_name: Optional[str] = Field(default=UNSET, alias="componentName")
    """The name of the component. Defaults to the name of the Lambda function."""

    component_version: Optional[str] = Field(default=UNSET, alias="componentVersion")
    """The version of the component. Defaults to the version of the Lambda function as a semantic version. For example,
    if your function version is 3, the component version becomes 3.0.0."""

    component_platforms: Optional[list[ComponentPlatform]] = Field(default=UNSET, alias="componentPlatforms")
    """The platforms that the component version supports."""

    component_dependencies: Optional[dict[str, ComponentDependencyRequirement]] = Field(
        default=UNSET, alias="componentDependencies"
    )
    """The component versions on which this Lambda function component depends."""

    component_lambda_parameters: Optional[LambdaExecutionParameters] = Field(
        default=UNSET, alias="componentLambdaParameters"
    )


class LambdaFunctionRecipeSourceDict(TypedDict):
    lambda_arn: str
    component_name: NotRequired[str]
    component_version: NotRequired[str]
    component_platforms: NotRequired[list[ComponentPlatformDict]]
    component_dependencies: NotRequired[dict[str, ComponentDependencyRequirementDict]]
    component_lambda_parameters: NotRequired[LambdaExecutionParametersDict]
