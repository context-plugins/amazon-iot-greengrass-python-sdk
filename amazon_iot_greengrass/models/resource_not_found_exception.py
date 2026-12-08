from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ResourceNotFoundException(SdkBaseModel):
    message: str
    resource_id: str = Field(alias="resourceId")
    """The ID of the resource that isn't found."""

    resource_type: str = Field(alias="resourceType")
    """The type of the resource that isn't found."""


class ResourceNotFoundExceptionDict(TypedDict):
    message: str
    resource_id: str
    resource_type: str
