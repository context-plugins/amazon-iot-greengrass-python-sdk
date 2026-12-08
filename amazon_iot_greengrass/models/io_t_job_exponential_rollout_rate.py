from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .io_t_job_rate_increase_criteria import IoTJobRateIncreaseCriteria, IoTJobRateIncreaseCriteriaDict


class IoTJobExponentialRolloutRate(SdkBaseModel):
    base_rate_per_minute: int = Field(alias="baseRatePerMinute")
    """The minimum number of devices that receive a pending job notification, per minute, when the job starts. This
    parameter defines the initial rollout rate of the job."""

    increment_factor: float = Field(alias="incrementFactor")
    """The exponential factor to increase the rollout rate for the job. This parameter supports up to one digit after
    the decimal (for example, you can specify 1.5, but not 1.55)."""

    rate_increase_criteria: IoTJobRateIncreaseCriteria = Field(alias="rateIncreaseCriteria")


class IoTJobExponentialRolloutRateDict(TypedDict):
    base_rate_per_minute: int
    increment_factor: float
    rate_increase_criteria: IoTJobRateIncreaseCriteriaDict
