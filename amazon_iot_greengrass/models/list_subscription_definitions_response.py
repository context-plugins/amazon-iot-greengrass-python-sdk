from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .definition_information import DefinitionInformation, DefinitionInformationDict


class ListSubscriptionDefinitionsResponse(SdkBaseModel):
    definitions: Optional[list[DefinitionInformation]] = Field(default=UNSET, alias="Definitions")
    """Information about a definition."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token for the next set of results, or ''null'' if there are no additional results."""


class ListSubscriptionDefinitionsResponseDict(TypedDict):
    definitions: NotRequired[list[DefinitionInformationDict]]
    next_token: NotRequired[str]
