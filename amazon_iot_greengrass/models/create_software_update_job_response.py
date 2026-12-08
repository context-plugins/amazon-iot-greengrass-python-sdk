from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateSoftwareUpdateJobResponse(SdkBaseModel):
    iot_job_arn: Optional[str] = Field(default=UNSET, alias="IotJobArn")
    """The IoT Job ARN corresponding to this update."""

    iot_job_id: Optional[str] = Field(default=UNSET, alias="IotJobId")
    """The IoT Job Id corresponding to this update."""

    platform_software_version: Optional[str] = Field(default=UNSET, alias="PlatformSoftwareVersion")
    """The software version installed on the device or devices after the update."""


class CreateSoftwareUpdateJobResponseDict(TypedDict):
    iot_job_arn: NotRequired[str]
    iot_job_id: NotRequired[str]
    platform_software_version: NotRequired[str]
