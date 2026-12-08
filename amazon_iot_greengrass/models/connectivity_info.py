from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ConnectivityInfo(SdkBaseModel):
    id: Optional[str] = UNSET
    """An ID for the connectivity information."""

    host_address: Optional[str] = Field(default=UNSET, alias="hostAddress")
    """The IP address or DNS address where client devices can connect to an MQTT broker on the Greengrass core
    device."""

    port_number: Optional[int] = Field(default=UNSET, alias="portNumber")
    """The port where the MQTT broker operates on the core device. This port is typically 8883, which is the default
    port for the MQTT broker component that runs on core devices."""

    metadata: Optional[str] = UNSET
    """Additional metadata to provide to client devices that connect to this core device."""


class ConnectivityInfoDict(TypedDict):
    id: NotRequired[str]
    host_address: NotRequired[str]
    port_number: NotRequired[int]
    metadata: NotRequired[str]
