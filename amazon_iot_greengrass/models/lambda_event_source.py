from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.type import TypeOrStr


class LambdaEventSource(SdkBaseModel):
    topic: str
    """The topic to which to subscribe to receive event messages."""

    type_: TypeOrStr = Field(alias="type")
    """The type of event source. Choose from the following options: PUB_SUB – Subscribe to local publish/subscribe
    messages. This event source type doesn't support MQTT wildcards (+ and #) in the event source topic. IOT_CORE –
    Subscribe to Amazon Web Services IoT Core MQTT messages. This event source type supports MQTT wildcards (+ and #) in
    the event source topic."""


class LambdaEventSourceDict(TypedDict):
    topic: str
    type_: TypeOrStr
