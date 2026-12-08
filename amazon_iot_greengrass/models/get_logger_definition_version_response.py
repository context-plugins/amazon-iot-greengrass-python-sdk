from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .logger_definition_version import LoggerDefinitionVersion, LoggerDefinitionVersionDict


class GetLoggerDefinitionVersionResponse(SdkBaseModel):
    arn: Optional[str] = Field(default=UNSET, alias="Arn")
    """The ARN of the logger definition version."""

    creation_timestamp: Optional[str] = Field(default=UNSET, alias="CreationTimestamp")
    """The time, in milliseconds since the epoch, when the logger definition version was created."""

    definition: Optional[LoggerDefinitionVersion] = Field(default=UNSET, alias="Definition")
    id: Optional[str] = Field(default=UNSET, alias="Id")
    """The ID of the logger definition version."""

    version: Optional[str] = Field(default=UNSET, alias="Version")
    """The version of the logger definition version."""


class GetLoggerDefinitionVersionResponseDict(TypedDict):
    arn: NotRequired[str]
    creation_timestamp: NotRequired[str]
    definition: NotRequired[LoggerDefinitionVersionDict]
    id: NotRequired[str]
    version: NotRequired[str]
