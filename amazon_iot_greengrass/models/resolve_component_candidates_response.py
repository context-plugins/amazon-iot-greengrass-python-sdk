from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .resolved_component_version import ResolvedComponentVersion, ResolvedComponentVersionDict


class ResolveComponentCandidatesResponse(SdkBaseModel):
    resolved_component_versions: Optional[list[ResolvedComponentVersion]] = Field(
        default=UNSET, alias="resolvedComponentVersions"
    )
    """A list of components that meet the requirements that you specify in the request. This list includes each
    component's recipe that you can use to install the component."""


class ResolveComponentCandidatesResponseDict(TypedDict):
    resolved_component_versions: NotRequired[list[ResolvedComponentVersionDict]]
