from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.configuration_sync_status import ConfigurationSyncStatusOrStr
from .enums.telemetry import TelemetryOrStr


class TelemetryConfiguration(SdkBaseModel):
    configuration_sync_status: Optional[ConfigurationSyncStatusOrStr] = Field(
        default=UNSET, alias="ConfigurationSyncStatus"
    )
    """Synchronization status of the device reported configuration with the desired configuration."""

    telemetry: TelemetryOrStr = Field(alias="Telemetry")
    """Configure telemetry to be on or off."""


class TelemetryConfigurationDict(TypedDict):
    configuration_sync_status: NotRequired[ConfigurationSyncStatusOrStr]
    telemetry: TelemetryOrStr
