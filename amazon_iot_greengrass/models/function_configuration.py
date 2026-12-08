from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.encoding_type import EncodingTypeOrStr
from .function_configuration_environment import FunctionConfigurationEnvironment, FunctionConfigurationEnvironmentDict


class FunctionConfiguration(SdkBaseModel):
    encoding_type: Optional[EncodingTypeOrStr] = Field(default=UNSET, alias="EncodingType")
    """The expected encoding type of the input payload for the function. The default is ''json''."""

    environment: Optional[FunctionConfigurationEnvironment] = Field(default=UNSET, alias="Environment")
    exec_args: Optional[str] = Field(default=UNSET, alias="ExecArgs")
    """The execution arguments."""

    executable: Optional[str] = Field(default=UNSET, alias="Executable")
    """The name of the function executable."""

    memory_size: Optional[int] = Field(default=UNSET, alias="MemorySize")
    """The memory size, in KB, which the function requires. This setting is not applicable and should be cleared when
    you run the Lambda function without containerization."""

    pinned: Optional[bool] = Field(default=UNSET, alias="Pinned")
    """True if the function is pinned. Pinned means the function is long-lived and starts when the core starts."""

    timeout: Optional[int] = Field(default=UNSET, alias="Timeout")
    """The allowed function execution time, after which Lambda should terminate the function. This timeout still applies
    to pinned Lambda functions for each request."""

    function_runtime_override: Optional[str] = Field(default=UNSET, alias="FunctionRuntimeOverride")
    """The Lambda runtime supported by Greengrass which is to be used instead of the one specified in the Lambda
    function."""


class FunctionConfigurationDict(TypedDict):
    encoding_type: NotRequired[EncodingTypeOrStr]
    environment: NotRequired[FunctionConfigurationEnvironmentDict]
    exec_args: NotRequired[str]
    executable: NotRequired[str]
    memory_size: NotRequired[int]
    pinned: NotRequired[bool]
    timeout: NotRequired[int]
    function_runtime_override: NotRequired[str]
