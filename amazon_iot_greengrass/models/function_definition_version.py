from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .function import Function, FunctionDict
from .function_default_config import FunctionDefaultConfig, FunctionDefaultConfigDict


class FunctionDefinitionVersion(SdkBaseModel):
    default_config: Optional[FunctionDefaultConfig] = Field(default=UNSET, alias="DefaultConfig")
    functions: Optional[list[Function]] = Field(default=UNSET, alias="Functions")
    """A list of Lambda functions in this function definition version."""


class FunctionDefinitionVersionDict(TypedDict):
    default_config: NotRequired[FunctionDefaultConfigDict]
    functions: NotRequired[list[FunctionDict]]
