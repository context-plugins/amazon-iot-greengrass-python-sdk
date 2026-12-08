from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .function_definition_version import FunctionDefinitionVersion, FunctionDefinitionVersionDict


class GetFunctionDefinitionVersionResponse(SdkBaseModel):
    arn: Optional[str] = Field(default=UNSET, alias="Arn")
    """The ARN of the function definition version."""

    creation_timestamp: Optional[str] = Field(default=UNSET, alias="CreationTimestamp")
    """The time, in milliseconds since the epoch, when the function definition version was created."""

    definition: Optional[FunctionDefinitionVersion] = Field(default=UNSET, alias="Definition")
    id: Optional[str] = Field(default=UNSET, alias="Id")
    """The ID of the function definition version."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token for the next set of results, or ''null'' if there are no additional results."""

    version: Optional[str] = Field(default=UNSET, alias="Version")
    """The version of the function definition version."""


class GetFunctionDefinitionVersionResponseDict(TypedDict):
    arn: NotRequired[str]
    creation_timestamp: NotRequired[str]
    definition: NotRequired[FunctionDefinitionVersionDict]
    id: NotRequired[str]
    next_token: NotRequired[str]
    version: NotRequired[str]
