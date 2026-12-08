from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Connector(SdkBaseModel):
    connector_arn: str = Field(alias="ConnectorArn")
    """The ARN of the connector."""

    id: str = Field(alias="Id")
    """A descriptive or arbitrary ID for the connector. This value must be unique within the connector definition
    version. Max length is 128 characters with pattern [a-zA-Z0-9:_-]+."""

    parameters: Optional[dict[str, str]] = Field(default=UNSET, alias="Parameters")
    """The parameters or configuration that the connector uses."""


class ConnectorDict(TypedDict):
    connector_arn: str
    id: str
    parameters: NotRequired[dict[str, str]]
