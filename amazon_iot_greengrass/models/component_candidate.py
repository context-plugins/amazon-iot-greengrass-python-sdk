from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ComponentCandidate(SdkBaseModel):
    component_name: Optional[str] = Field(default=UNSET, alias="componentName")
    """The name of the component."""

    component_version: Optional[str] = Field(default=UNSET, alias="componentVersion")
    """The version of the component."""

    version_requirements: Optional[dict[str, str]] = Field(default=UNSET, alias="versionRequirements")
    """The version requirements for the component's dependencies. Greengrass core devices get the version requirements
    from component recipes. IoT Greengrass V2 uses semantic version constraints. For more information, see Semantic
    Versioning."""


class ComponentCandidateDict(TypedDict):
    component_name: NotRequired[str]
    component_version: NotRequired[str]
    version_requirements: NotRequired[dict[str, str]]
