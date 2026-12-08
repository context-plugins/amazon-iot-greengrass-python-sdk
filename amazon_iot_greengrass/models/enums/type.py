from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Type(str, Enum):
    """The type of event source. Choose from the following options: PUB_SUB – Subscribe to local publish/subscribe
    messages. This event source type doesn't support MQTT wildcards (+ and #) in the event source topic. IOT_CORE –
    Subscribe to Amazon Web Services IoT Core MQTT messages. This event source type supports MQTT wildcards (+ and #) in
    the event source topic."""

    PUB_SUB = "PUB_SUB"
    IOT_CORE = "IOT_CORE"

    __str__ = str.__str__


TypeOrStr: TypeAlias = Annotated[Type | str, open_enum_validator(Type)]
