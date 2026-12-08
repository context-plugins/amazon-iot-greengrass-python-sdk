from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ErrorDetail(SdkBaseModel):
    detailed_error_code: Optional[str] = Field(default=UNSET, alias="DetailedErrorCode")
    """A detailed error code."""

    detailed_error_message: Optional[str] = Field(default=UNSET, alias="DetailedErrorMessage")
    """A detailed error message."""


class ErrorDetailDict(TypedDict):
    detailed_error_code: NotRequired[str]
    detailed_error_message: NotRequired[str]
