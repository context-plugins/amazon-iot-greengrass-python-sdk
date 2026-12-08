from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .component_candidate import ComponentCandidate, ComponentCandidateDict
from .component_platform import ComponentPlatform, ComponentPlatformDict


class GreengrassV2ResolveComponentCandidatesRequest(SdkBaseModel):
    platform: Optional[ComponentPlatform] = UNSET
    component_candidates: Optional[list[ComponentCandidate]] = Field(default=UNSET, alias="componentCandidates")
    """The list of components to resolve."""


class GreengrassV2ResolveComponentCandidatesRequestDict(TypedDict):
    platform: NotRequired[ComponentPlatformDict]
    component_candidates: NotRequired[list[ComponentCandidateDict]]
