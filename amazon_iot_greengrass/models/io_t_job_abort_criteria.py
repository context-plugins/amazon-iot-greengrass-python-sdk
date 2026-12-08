from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.failure_type import FailureTypeOrStr


class IoTJobAbortCriteria(SdkBaseModel):
    failure_type: FailureTypeOrStr = Field(alias="failureType")
    """The type of job deployment failure that can cancel a job."""

    action: Literal["CANCEL"] = "CANCEL"
    """The action to perform when the criteria are met."""

    threshold_percentage: float = Field(alias="thresholdPercentage")
    """The minimum percentage of failureType failures that occur before the job can cancel. This parameter supports up
    to two digits after the decimal (for example, you can specify 10.9 or 10.99, but not 10.999)."""

    min_number_of_executed_things: int = Field(alias="minNumberOfExecutedThings")
    """The minimum number of things that receive the configuration before the job can cancel."""


class IoTJobAbortCriteriaDict(TypedDict):
    failure_type: FailureTypeOrStr
    action: Literal["CANCEL"]
    threshold_percentage: float
    min_number_of_executed_things: int
