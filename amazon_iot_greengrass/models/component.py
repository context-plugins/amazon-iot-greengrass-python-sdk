from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .component_latest_version import ComponentLatestVersion, ComponentLatestVersionDict


class Component(SdkBaseModel):
    arn: Optional[str] = UNSET
    """The ARN of the component version."""

    component_name: Optional[str] = Field(default=UNSET, alias="componentName")
    """The name of the component."""

    latest_version: Optional[ComponentLatestVersion] = Field(default=UNSET, alias="latestVersion")


class ComponentDict(TypedDict):
    arn: NotRequired[str]
    component_name: NotRequired[str]
    latest_version: NotRequired[ComponentLatestVersionDict]
