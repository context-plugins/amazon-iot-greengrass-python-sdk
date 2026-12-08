from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GroupVersion(SdkBaseModel):
    connector_definition_version_arn: Optional[str] = Field(default=UNSET, alias="ConnectorDefinitionVersionArn")
    """The ARN of the connector definition version for this group."""

    core_definition_version_arn: Optional[str] = Field(default=UNSET, alias="CoreDefinitionVersionArn")
    """The ARN of the core definition version for this group."""

    device_definition_version_arn: Optional[str] = Field(default=UNSET, alias="DeviceDefinitionVersionArn")
    """The ARN of the device definition version for this group."""

    function_definition_version_arn: Optional[str] = Field(default=UNSET, alias="FunctionDefinitionVersionArn")
    """The ARN of the function definition version for this group."""

    logger_definition_version_arn: Optional[str] = Field(default=UNSET, alias="LoggerDefinitionVersionArn")
    """The ARN of the logger definition version for this group."""

    resource_definition_version_arn: Optional[str] = Field(default=UNSET, alias="ResourceDefinitionVersionArn")
    """The ARN of the resource definition version for this group."""

    subscription_definition_version_arn: Optional[str] = Field(default=UNSET, alias="SubscriptionDefinitionVersionArn")
    """The ARN of the subscription definition version for this group."""


class GroupVersionDict(TypedDict):
    connector_definition_version_arn: NotRequired[str]
    core_definition_version_arn: NotRequired[str]
    device_definition_version_arn: NotRequired[str]
    function_definition_version_arn: NotRequired[str]
    logger_definition_version_arn: NotRequired[str]
    resource_definition_version_arn: NotRequired[str]
    subscription_definition_version_arn: NotRequired[str]
