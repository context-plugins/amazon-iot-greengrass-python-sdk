from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .io_t_job_abort_criteria import IoTJobAbortCriteria, IoTJobAbortCriteriaDict


class IoTJobAbortConfig(SdkBaseModel):
    criteria_list: list[IoTJobAbortCriteria] = Field(alias="criteriaList")
    """The list of criteria that define when and how to cancel the configuration deployment."""


class IoTJobAbortConfigDict(TypedDict):
    criteria_list: list[IoTJobAbortCriteriaDict]
