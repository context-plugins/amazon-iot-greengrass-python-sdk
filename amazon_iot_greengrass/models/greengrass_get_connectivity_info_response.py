from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .greengrass_connectivity_info import GreengrassConnectivityInfo, GreengrassConnectivityInfoDict


class GreengrassGetConnectivityInfoResponse(SdkBaseModel):
    connectivity_info: Optional[list[GreengrassConnectivityInfo]] = Field(default=UNSET, alias="ConnectivityInfo")
    """Connectivity info list."""

    message: Optional[str] = Field(default=UNSET, alias="Message")
    """A message about the connectivity info request."""


class GreengrassGetConnectivityInfoResponseDict(TypedDict):
    connectivity_info: NotRequired[list[GreengrassConnectivityInfoDict]]
    message: NotRequired[str]
