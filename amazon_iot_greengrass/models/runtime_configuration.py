from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .telemetry_configuration import TelemetryConfiguration, TelemetryConfigurationDict


class RuntimeConfiguration(SdkBaseModel):
    telemetry_configuration: Optional[TelemetryConfiguration] = Field(default=UNSET, alias="TelemetryConfiguration")


class RuntimeConfigurationDict(TypedDict):
    telemetry_configuration: NotRequired[TelemetryConfigurationDict]
