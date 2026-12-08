from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GreengrassServiceroleRequest(SdkBaseModel):
    role_arn: str = Field(alias="roleArn")
    """The Amazon Resource Name (ARN) of the service role to associate with IoT Greengrass for your Amazon Web Services
    account in this Amazon Web Services Region."""


class GreengrassServiceroleRequestDict(TypedDict):
    role_arn: str
