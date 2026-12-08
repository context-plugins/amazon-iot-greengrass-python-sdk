from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .error_detail import ErrorDetail, ErrorDetailDict


class InternalServerErrorExceptionError(SdkBaseModel):
    error_details: Optional[list[ErrorDetail]] = Field(default=UNSET, alias="ErrorDetails")
    """Details about the error."""

    message: Optional[str] = Field(default=UNSET, alias="Message")
    """A message containing information about the error."""


class InternalServerErrorExceptionErrorDict(TypedDict):
    error_details: NotRequired[list[ErrorDetailDict]]
    message: NotRequired[str]
