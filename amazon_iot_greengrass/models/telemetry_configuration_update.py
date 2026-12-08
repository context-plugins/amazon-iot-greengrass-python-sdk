from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.telemetry import TelemetryOrStr


class TelemetryConfigurationUpdate(SdkBaseModel):
    telemetry: TelemetryOrStr = Field(alias="Telemetry")
    """Configure telemetry to be on or off."""


class TelemetryConfigurationUpdateDict(TypedDict):
    telemetry: TelemetryOrStr
