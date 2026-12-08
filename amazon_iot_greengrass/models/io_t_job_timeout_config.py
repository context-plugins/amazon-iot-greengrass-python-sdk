from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class IoTJobTimeoutConfig(SdkBaseModel):
    in_progress_timeout_in_minutes: Optional[int] = Field(default=UNSET, alias="inProgressTimeoutInMinutes")
    """The amount of time, in minutes, that devices have to complete the job. The timer starts when the job status is
    set to IN_PROGRESS. If the job status doesn't change to a terminal state before the time expires, then the job
    status is set to TIMED_OUT. The timeout interval must be between 1 minute and 7 days (10080 minutes)."""


class IoTJobTimeoutConfigDict(TypedDict):
    in_progress_timeout_in_minutes: NotRequired[int]
