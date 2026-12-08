from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .subscription_definition_version import SubscriptionDefinitionVersion, SubscriptionDefinitionVersionDict


class GreengrassDefinitionSubscriptionsRequest(SdkBaseModel):
    initial_version: Optional[SubscriptionDefinitionVersion] = Field(default=UNSET, alias="InitialVersion")
    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the subscription definition."""

    tags: Optional[dict[str, str]] = UNSET
    """Tag(s) to add to the new resource."""


class GreengrassDefinitionSubscriptionsRequestDict(TypedDict):
    initial_version: NotRequired[SubscriptionDefinitionVersionDict]
    name: NotRequired[str]
    tags: NotRequired[dict[str, str]]
