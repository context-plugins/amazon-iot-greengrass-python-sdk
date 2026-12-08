from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class UpdateAgentLogLevel(str, Enum):
    NONE = "NONE"
    TRACE = "TRACE"
    DEBUG = "DEBUG"
    VERBOSE = "VERBOSE"
    INFO = "INFO"
    WARN = "WARN"
    ERROR = "ERROR"
    FATAL = "FATAL"

    __str__ = str.__str__


UpdateAgentLogLevelOrStr: TypeAlias = Annotated[UpdateAgentLogLevel | str, open_enum_validator(UpdateAgentLogLevel)]
