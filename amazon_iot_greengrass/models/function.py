from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .function_configuration import FunctionConfiguration, FunctionConfigurationDict


class Function(SdkBaseModel):
    function_arn: Optional[str] = Field(default=UNSET, alias="FunctionArn")
    """The ARN of the Lambda function."""

    function_configuration: Optional[FunctionConfiguration] = Field(default=UNSET, alias="FunctionConfiguration")
    id: str = Field(alias="Id")
    """A descriptive or arbitrary ID for the function. This value must be unique within the function definition version.
    Max length is 128 characters with pattern ''[a-zA-Z0-9:_-]+''."""


class FunctionDict(TypedDict):
    function_arn: NotRequired[str]
    function_configuration: NotRequired[FunctionConfigurationDict]
    id: str
