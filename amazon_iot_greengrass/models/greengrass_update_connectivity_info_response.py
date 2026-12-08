from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GreengrassUpdateConnectivityInfoResponse(SdkBaseModel):
    message: Optional[str] = Field(default=UNSET, alias="Message")
    """A message about the connectivity info update request."""

    version: Optional[str] = Field(default=UNSET, alias="Version")
    """The new version of the connectivity info."""


class GreengrassUpdateConnectivityInfoResponseDict(TypedDict):
    message: NotRequired[str]
    version: NotRequired[str]
