from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UpdateConnectivityInfoResponse(SdkBaseModel):
    version: Optional[str] = UNSET
    """The new version of the connectivity information for the core device."""

    message: Optional[str] = UNSET
    """A message about the connectivity information update request."""


class UpdateConnectivityInfoResponseDict(TypedDict):
    version: NotRequired[str]
    message: NotRequired[str]
