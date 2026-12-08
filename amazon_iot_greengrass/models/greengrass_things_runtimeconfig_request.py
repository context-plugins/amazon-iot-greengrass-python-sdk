from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .telemetry_configuration_update import TelemetryConfigurationUpdate, TelemetryConfigurationUpdateDict


class GreengrassThingsRuntimeconfigRequest(SdkBaseModel):
    telemetry_configuration: Optional[TelemetryConfigurationUpdate] = Field(
        default=UNSET, alias="TelemetryConfiguration"
    )


class GreengrassThingsRuntimeconfigRequestDict(TypedDict):
    telemetry_configuration: NotRequired[TelemetryConfigurationUpdateDict]
