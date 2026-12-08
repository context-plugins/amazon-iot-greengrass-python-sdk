from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.dependency_type import DependencyTypeOrStr


class ComponentDependencyRequirement(SdkBaseModel):
    version_requirement: Optional[str] = Field(default=UNSET, alias="versionRequirement")
    """The component version requirement for the component dependency. IoT Greengrass V2 uses semantic version
    constraints. For more information, see Semantic Versioning."""

    dependency_type: Optional[DependencyTypeOrStr] = Field(default=UNSET, alias="dependencyType")
    """The type of this dependency. Choose from the following options: SOFT – The component doesn't restart if the
    dependency changes state. HARD – The component restarts if the dependency changes state. Default: HARD"""


class ComponentDependencyRequirementDict(TypedDict):
    version_requirement: NotRequired[str]
    dependency_type: NotRequired[DependencyTypeOrStr]
