from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .subscription import Subscription, SubscriptionDict


class SubscriptionDefinitionVersion(SdkBaseModel):
    subscriptions: Optional[list[Subscription]] = Field(default=UNSET, alias="Subscriptions")
    """A list of subscriptions."""


class SubscriptionDefinitionVersionDict(TypedDict):
    subscriptions: NotRequired[list[SubscriptionDict]]
