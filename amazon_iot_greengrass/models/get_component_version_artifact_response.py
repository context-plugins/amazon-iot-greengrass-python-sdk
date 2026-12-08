from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetComponentVersionArtifactResponse(SdkBaseModel):
    pre_signed_url: str = Field(alias="preSignedUrl")
    """The URL of the artifact."""


class GetComponentVersionArtifactResponseDict(TypedDict):
    pre_signed_url: str
