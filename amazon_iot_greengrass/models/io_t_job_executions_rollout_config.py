from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .io_t_job_exponential_rollout_rate import IoTJobExponentialRolloutRate, IoTJobExponentialRolloutRateDict


class IoTJobExecutionsRolloutConfig(SdkBaseModel):
    exponential_rate: Optional[IoTJobExponentialRolloutRate] = Field(default=UNSET, alias="exponentialRate")
    maximum_per_minute: Optional[int] = Field(default=UNSET, alias="maximumPerMinute")
    """The maximum number of devices that receive a pending job notification, per minute."""


class IoTJobExecutionsRolloutConfigDict(TypedDict):
    exponential_rate: NotRequired[IoTJobExponentialRolloutRateDict]
    maximum_per_minute: NotRequired[int]
