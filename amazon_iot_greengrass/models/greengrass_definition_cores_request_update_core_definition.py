from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GreengrassDefinitionCoresRequestUpdateCoreDefinition(SdkBaseModel):
    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the definition."""


class GreengrassDefinitionCoresRequestUpdateCoreDefinitionDict(TypedDict):
    name: NotRequired[str]
