from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .greengrass_connectivity_info import GreengrassConnectivityInfo, GreengrassConnectivityInfoDict


class GreengrassThingsConnectivityInfoRequestUpdateConnectivityInfo(SdkBaseModel):
    connectivity_info: Optional[list[GreengrassConnectivityInfo]] = Field(default=UNSET, alias="ConnectivityInfo")
    """A list of connectivity info."""


class GreengrassThingsConnectivityInfoRequestUpdateConnectivityInfoDict(TypedDict):
    connectivity_info: NotRequired[list[GreengrassConnectivityInfoDict]]
