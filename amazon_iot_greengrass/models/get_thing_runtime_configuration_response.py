from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .runtime_configuration import RuntimeConfiguration, RuntimeConfigurationDict


class GetThingRuntimeConfigurationResponse(SdkBaseModel):
    runtime_configuration: Optional[RuntimeConfiguration] = Field(default=UNSET, alias="RuntimeConfiguration")


class GetThingRuntimeConfigurationResponseDict(TypedDict):
    runtime_configuration: NotRequired[RuntimeConfigurationDict]
