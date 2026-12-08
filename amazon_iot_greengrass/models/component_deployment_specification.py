from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .component_configuration_update import ComponentConfigurationUpdate, ComponentConfigurationUpdateDict
from .component_run_with import ComponentRunWith, ComponentRunWithDict


class ComponentDeploymentSpecification(SdkBaseModel):
    component_version: str = Field(alias="componentVersion")
    """The version of the component."""

    configuration_update: Optional[ComponentConfigurationUpdate] = Field(default=UNSET, alias="configurationUpdate")
    run_with: Optional[ComponentRunWith] = Field(default=UNSET, alias="runWith")


class ComponentDeploymentSpecificationDict(TypedDict):
    component_version: str
    configuration_update: NotRequired[ComponentConfigurationUpdateDict]
    run_with: NotRequired[ComponentRunWithDict]
