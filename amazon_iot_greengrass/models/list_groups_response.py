from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .group_information import GroupInformation, GroupInformationDict


class ListGroupsResponse(SdkBaseModel):
    groups: Optional[list[GroupInformation]] = Field(default=UNSET, alias="Groups")
    """Information about a group."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token for the next set of results, or ''null'' if there are no additional results."""


class ListGroupsResponseDict(TypedDict):
    groups: NotRequired[list[GroupInformationDict]]
    next_token: NotRequired[str]
