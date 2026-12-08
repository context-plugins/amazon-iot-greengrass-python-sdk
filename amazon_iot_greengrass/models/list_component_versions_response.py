from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .component_version_list_item import ComponentVersionListItem, ComponentVersionListItemDict


class ListComponentVersionsResponse(SdkBaseModel):
    component_versions: Optional[list[ComponentVersionListItem]] = Field(default=UNSET, alias="componentVersions")
    """A list of versions that exist for the component."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token for the next set of results, or null if there are no additional results."""


class ListComponentVersionsResponseDict(TypedDict):
    component_versions: NotRequired[list[ComponentVersionListItemDict]]
    next_token: NotRequired[str]
