from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.software_to_update import SoftwareToUpdateOrStr
from .enums.update_agent_log_level import UpdateAgentLogLevelOrStr
from .enums.update_targets_architecture import UpdateTargetsArchitectureOrStr
from .enums.update_targets_operating_system import UpdateTargetsOperatingSystemOrStr


class GreengrassUpdatesRequest(SdkBaseModel):
    s3_url_signer_role: str = Field(alias="S3UrlSignerRole")
    software_to_update: SoftwareToUpdateOrStr = Field(alias="SoftwareToUpdate")
    update_agent_log_level: Optional[UpdateAgentLogLevelOrStr] = Field(default=UNSET, alias="UpdateAgentLogLevel")
    update_targets: list[str] = Field(alias="UpdateTargets")
    update_targets_architecture: UpdateTargetsArchitectureOrStr = Field(alias="UpdateTargetsArchitecture")
    update_targets_operating_system: UpdateTargetsOperatingSystemOrStr = Field(alias="UpdateTargetsOperatingSystem")


class GreengrassUpdatesRequestDict(TypedDict):
    s3_url_signer_role: str
    software_to_update: SoftwareToUpdateOrStr
    update_agent_log_level: NotRequired[UpdateAgentLogLevelOrStr]
    update_targets: list[str]
    update_targets_architecture: UpdateTargetsArchitectureOrStr
    update_targets_operating_system: UpdateTargetsOperatingSystemOrStr
