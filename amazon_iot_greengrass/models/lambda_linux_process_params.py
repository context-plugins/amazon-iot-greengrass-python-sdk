from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.isolation_mode_lambda_linux_process_params import IsolationModeLambdaLinuxProcessParamsOrStr
from .lambda_container_params import LambdaContainerParams, LambdaContainerParamsDict


class LambdaLinuxProcessParams(SdkBaseModel):
    isolation_mode: Optional[IsolationModeLambdaLinuxProcessParamsOrStr] = Field(default=UNSET, alias="isolationMode")
    """The isolation mode for the process that contains the Lambda function. The process can run in an isolated runtime
    environment inside the IoT Greengrass container, or as a regular process outside any container. Default:
    GreengrassContainer"""

    container_params: Optional[LambdaContainerParams] = Field(default=UNSET, alias="containerParams")


class LambdaLinuxProcessParamsDict(TypedDict):
    isolation_mode: NotRequired[IsolationModeLambdaLinuxProcessParamsOrStr]
    container_params: NotRequired[LambdaContainerParamsDict]
