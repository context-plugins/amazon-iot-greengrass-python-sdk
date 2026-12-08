from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ComponentVersionListItem(SdkBaseModel):
    component_name: Optional[str] = Field(default=UNSET, alias="componentName")
    """The name of the component."""

    component_version: Optional[str] = Field(default=UNSET, alias="componentVersion")
    """The version of the component."""

    arn: Optional[str] = UNSET
    """The ARN of the component version."""


class ComponentVersionListItemDict(TypedDict):
    component_name: NotRequired[str]
    component_version: NotRequired[str]
    arn: NotRequired[str]
