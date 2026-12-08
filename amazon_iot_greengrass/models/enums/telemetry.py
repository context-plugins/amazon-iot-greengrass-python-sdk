from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Telemetry(str, Enum):
    """Configure telemetry to be on or off."""

    ON = "On"
    OFF = "Off"

    __str__ = str.__str__


TelemetryOrStr: TypeAlias = Annotated[Telemetry | str, open_enum_validator(Telemetry)]
