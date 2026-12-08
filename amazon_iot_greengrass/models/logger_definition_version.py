from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .logger_model import LoggerModel, LoggerModelDict


class LoggerDefinitionVersion(SdkBaseModel):
    loggers: Optional[list[LoggerModel]] = Field(default=UNSET, alias="Loggers")
    """A list of loggers."""


class LoggerDefinitionVersionDict(TypedDict):
    loggers: NotRequired[list[LoggerModelDict]]
