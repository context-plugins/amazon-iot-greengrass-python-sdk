from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class Subscription(SdkBaseModel):
    id: str = Field(alias="Id")
    """A descriptive or arbitrary ID for the subscription. This value must be unique within the subscription definition
    version. Max length is 128 characters with pattern ''[a-zA-Z0-9:_-]+''."""

    source: str = Field(alias="Source")
    """The source of the subscription. Can be a thing ARN, a Lambda function ARN, a connector ARN, 'cloud' (which
    represents the AWS IoT cloud), or 'GGShadowService'."""

    subject: str = Field(alias="Subject")
    """The MQTT topic used to route the message."""

    target: str = Field(alias="Target")
    """Where the message is sent to. Can be a thing ARN, a Lambda function ARN, a connector ARN, 'cloud' (which
    represents the AWS IoT cloud), or 'GGShadowService'."""


class SubscriptionDict(TypedDict):
    id: str
    source: str
    subject: str
    target: str
