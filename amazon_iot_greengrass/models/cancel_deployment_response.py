from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CancelDeploymentResponse(SdkBaseModel):
    message: Optional[str] = UNSET
    """A message that communicates if the cancel was successful."""


class CancelDeploymentResponseDict(TypedDict):
    message: NotRequired[str]
