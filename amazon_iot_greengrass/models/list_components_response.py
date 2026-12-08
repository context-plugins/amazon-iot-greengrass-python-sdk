from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .component import Component, ComponentDict


class ListComponentsResponse(SdkBaseModel):
    components: Optional[list[Component]] = UNSET
    """A list that summarizes each component."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token for the next set of results, or null if there are no additional results."""


class ListComponentsResponseDict(TypedDict):
    components: NotRequired[list[ComponentDict]]
    next_token: NotRequired[str]
