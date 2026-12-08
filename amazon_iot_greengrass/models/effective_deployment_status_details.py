from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class EffectiveDeploymentStatusDetails(SdkBaseModel):
    error_stack: Optional[list[str]] = Field(default=UNSET, alias="errorStack")
    """Contains an ordered list of short error codes that range from the most generic error to the most specific one.
    The error codes describe the reason for failure whenever the coreDeviceExecutionStatus is in a failed state. The
    response will be an empty list if there is no error."""

    error_types: Optional[list[str]] = Field(default=UNSET, alias="errorTypes")
    """Contains tags which describe the error. You can use the error types to classify errors to assist with remediating
    the failure. The response will be an empty list if there is no error."""


class EffectiveDeploymentStatusDetailsDict(TypedDict):
    error_stack: NotRequired[list[str]]
    error_types: NotRequired[list[str]]
