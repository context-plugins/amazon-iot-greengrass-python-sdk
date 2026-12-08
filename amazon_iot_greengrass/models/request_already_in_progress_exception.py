from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class RequestAlreadyInProgressException(SdkBaseModel):
    message: str


class RequestAlreadyInProgressExceptionDict(TypedDict):
    message: str
