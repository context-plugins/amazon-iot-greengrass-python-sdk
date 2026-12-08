from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .connectivity_info import ConnectivityInfo, ConnectivityInfoDict


class GetConnectivityInfoResponse(SdkBaseModel):
    connectivity_info: Optional[list[ConnectivityInfo]] = Field(default=UNSET, alias="connectivityInfo")
    """The connectivity information for the core device."""

    message: Optional[str] = UNSET
    """A message about the connectivity information request."""


class GetConnectivityInfoResponseDict(TypedDict):
    connectivity_info: NotRequired[list[ConnectivityInfoDict]]
    message: NotRequired[str]
