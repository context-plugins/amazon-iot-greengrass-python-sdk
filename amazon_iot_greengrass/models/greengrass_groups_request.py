from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .group_version import GroupVersion, GroupVersionDict


class GreengrassGroupsRequest(SdkBaseModel):
    initial_version: Optional[GroupVersion] = Field(default=UNSET, alias="InitialVersion")
    name: str = Field(alias="Name")
    """The name of the group."""

    tags: Optional[dict[str, str]] = UNSET
    """Tag(s) to add to the new resource."""


class GreengrassGroupsRequestDict(TypedDict):
    initial_version: NotRequired[GroupVersionDict]
    name: str
    tags: NotRequired[dict[str, str]]
