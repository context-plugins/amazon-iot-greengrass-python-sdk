from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class IoTJobRateIncreaseCriteria(SdkBaseModel):
    number_of_notified_things: Optional[int] = Field(default=UNSET, alias="numberOfNotifiedThings")
    """The number of devices to receive the job notification before the rollout rate increases."""

    number_of_succeeded_things: Optional[int] = Field(default=UNSET, alias="numberOfSucceededThings")
    """The number of devices to successfully run the configuration job before the rollout rate increases."""


class IoTJobRateIncreaseCriteriaDict(TypedDict):
    number_of_notified_things: NotRequired[int]
    number_of_succeeded_things: NotRequired[int]
