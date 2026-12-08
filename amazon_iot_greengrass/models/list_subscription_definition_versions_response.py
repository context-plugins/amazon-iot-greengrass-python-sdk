from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .version_information import VersionInformation, VersionInformationDict


class ListSubscriptionDefinitionVersionsResponse(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token for the next set of results, or ''null'' if there are no additional results."""

    versions: Optional[list[VersionInformation]] = Field(default=UNSET, alias="Versions")
    """Information about a version."""


class ListSubscriptionDefinitionVersionsResponseDict(TypedDict):
    next_token: NotRequired[str]
    versions: NotRequired[list[VersionInformationDict]]
