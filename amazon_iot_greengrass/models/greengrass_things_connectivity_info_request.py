from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .connectivity_info import ConnectivityInfo, ConnectivityInfoDict


class GreengrassThingsConnectivityInfoRequest(SdkBaseModel):
    connectivity_info: list[ConnectivityInfo] = Field(alias="connectivityInfo")
    """The connectivity information for the core device."""


class GreengrassThingsConnectivityInfoRequestDict(TypedDict):
    connectivity_info: list[ConnectivityInfoDict]
