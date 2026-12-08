from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.isolation_mode import IsolationModeOrStr
from .function_run_as_config import FunctionRunAsConfig, FunctionRunAsConfigDict


class FunctionDefaultExecutionConfig(SdkBaseModel):
    isolation_mode: Optional[IsolationModeOrStr] = Field(default=UNSET, alias="IsolationMode")
    run_as: Optional[FunctionRunAsConfig] = Field(default=UNSET, alias="RunAs")


class FunctionDefaultExecutionConfigDict(TypedDict):
    isolation_mode: NotRequired[IsolationModeOrStr]
    run_as: NotRequired[FunctionRunAsConfigDict]
