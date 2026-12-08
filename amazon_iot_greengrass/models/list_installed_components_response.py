from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .installed_component import InstalledComponent, InstalledComponentDict


class ListInstalledComponentsResponse(SdkBaseModel):
    installed_components: Optional[list[InstalledComponent]] = Field(default=UNSET, alias="installedComponents")
    """A list that summarizes each component on the core device. Greengrass nucleus v2.7.0 or later is required to get
    an accurate lastStatusChangeTimestamp response. This response can be inaccurate in earlier Greengrass nucleus
    versions. Greengrass nucleus v2.8.0 or later is required to get an accurate lastInstallationSource and
    lastReportedTimestamp response. This response can be inaccurate or null in earlier Greengrass nucleus versions."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token for the next set of results, or null if there are no additional results."""


class ListInstalledComponentsResponseDict(TypedDict):
    installed_components: NotRequired[list[InstalledComponentDict]]
    next_token: NotRequired[str]
