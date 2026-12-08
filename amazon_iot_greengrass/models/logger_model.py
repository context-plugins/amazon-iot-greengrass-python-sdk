from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.component_logger import ComponentLoggerOrStr
from .enums.level import LevelOrStr
from .enums.type_logger import TypeLoggerOrStr


class LoggerModel(SdkBaseModel):
    component: ComponentLoggerOrStr = Field(alias="Component")
    """The component that will be subject to logging."""

    id: str = Field(alias="Id")
    """A descriptive or arbitrary ID for the logger. This value must be unique within the logger definition version. Max
    length is 128 characters with pattern ''[a-zA-Z0-9:_-]+''."""

    level: LevelOrStr = Field(alias="Level")
    """The level of the logs."""

    space: Optional[int] = Field(default=UNSET, alias="Space")
    """The amount of file space, in KB, to use if the local file system is used for logging purposes."""

    type_: TypeLoggerOrStr = Field(alias="Type")
    """The type of log output which will be used."""


class LoggerModelDict(TypedDict):
    component: ComponentLoggerOrStr
    id: str
    level: LevelOrStr
    space: NotRequired[int]
    type_: TypeLoggerOrStr
