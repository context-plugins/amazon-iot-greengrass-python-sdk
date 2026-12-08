from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .connector_definition_version import ConnectorDefinitionVersion, ConnectorDefinitionVersionDict


class GreengrassDefinitionConnectorsRequest(SdkBaseModel):
    initial_version: Optional[ConnectorDefinitionVersion] = Field(default=UNSET, alias="InitialVersion")
    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the connector definition."""

    tags: Optional[dict[str, str]] = UNSET
    """Tag(s) to add to the new resource."""


class GreengrassDefinitionConnectorsRequestDict(TypedDict):
    initial_version: NotRequired[ConnectorDefinitionVersionDict]
    name: NotRequired[str]
    tags: NotRequired[dict[str, str]]
