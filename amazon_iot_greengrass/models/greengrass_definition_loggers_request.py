from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .logger_definition_version import LoggerDefinitionVersion, LoggerDefinitionVersionDict


class GreengrassDefinitionLoggersRequest(SdkBaseModel):
    initial_version: Optional[LoggerDefinitionVersion] = Field(default=UNSET, alias="InitialVersion")
    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the logger definition."""

    tags: Optional[dict[str, str]] = UNSET
    """Tag(s) to add to the new resource."""


class GreengrassDefinitionLoggersRequestDict(TypedDict):
    initial_version: NotRequired[LoggerDefinitionVersionDict]
    name: NotRequired[str]
    tags: NotRequired[dict[str, str]]
