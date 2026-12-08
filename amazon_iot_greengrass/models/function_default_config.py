from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .function_default_execution_config import FunctionDefaultExecutionConfig, FunctionDefaultExecutionConfigDict


class FunctionDefaultConfig(SdkBaseModel):
    execution: Optional[FunctionDefaultExecutionConfig] = Field(default=UNSET, alias="Execution")


class FunctionDefaultConfigDict(TypedDict):
    execution: NotRequired[FunctionDefaultExecutionConfigDict]
