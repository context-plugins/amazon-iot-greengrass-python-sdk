from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GreengrassConnectivityInfo(SdkBaseModel):
    host_address: Optional[str] = Field(default=UNSET, alias="HostAddress")
    """The endpoint for the Greengrass core. Can be an IP address or DNS."""

    id: Optional[str] = Field(default=UNSET, alias="Id")
    """The ID of the connectivity information."""

    metadata: Optional[str] = Field(default=UNSET, alias="Metadata")
    """Metadata for this endpoint."""

    port_number: Optional[int] = Field(default=UNSET, alias="PortNumber")
    """The port of the Greengrass core. Usually 8883."""


class GreengrassConnectivityInfoDict(TypedDict):
    host_address: NotRequired[str]
    id: NotRequired[str]
    metadata: NotRequired[str]
    port_number: NotRequired[int]
