from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .effective_deployment_status_details import EffectiveDeploymentStatusDetails, EffectiveDeploymentStatusDetailsDict
from .enums.core_device_execution_status import CoreDeviceExecutionStatusOrStr


class EffectiveDeployment(SdkBaseModel):
    deployment_id: str = Field(alias="deploymentId")
    """The ID of the deployment."""

    deployment_name: str = Field(alias="deploymentName")
    """The name of the deployment."""

    iot_job_id: Optional[str] = Field(default=UNSET, alias="iotJobId")
    """The ID of the IoT job that applies the deployment to target devices."""

    iot_job_arn: Optional[str] = Field(default=UNSET, alias="iotJobArn")
    """The ARN of the IoT job that applies the deployment to target devices."""

    description: Optional[str] = UNSET
    """The description of the deployment job."""

    target_arn: str = Field(alias="targetArn")
    """The ARN of the target IoT thing or thing group."""

    core_device_execution_status: CoreDeviceExecutionStatusOrStr = Field(alias="coreDeviceExecutionStatus")
    """The status of the deployment job on the Greengrass core device. IN_PROGRESS – The deployment job is running.
    QUEUED – The deployment job is in the job queue and waiting to run. FAILED – The deployment failed. For more
    information, see the statusDetails field. COMPLETED – The deployment to an IoT thing was completed successfully.
    TIMED_OUT – The deployment didn't complete in the allotted time. CANCELED – The deployment was canceled by the user.
    REJECTED – The deployment was rejected. For more information, see the statusDetails field. SUCCEEDED – The
    deployment to an IoT thing group was complete"""

    reason: Optional[str] = UNSET
    """The reason code for the update, if the job was updated."""

    creation_timestamp: RFC3339DateTime = Field(alias="creationTimestamp")
    """The time at which the deployment was created, expressed in ISO 8601 format."""

    modified_timestamp: RFC3339DateTime = Field(alias="modifiedTimestamp")
    """The time at which the deployment job was last modified, expressed in ISO 8601 format."""

    status_details: Optional[EffectiveDeploymentStatusDetails] = Field(default=UNSET, alias="statusDetails")


class EffectiveDeploymentDict(TypedDict):
    deployment_id: str
    deployment_name: str
    iot_job_id: NotRequired[str]
    iot_job_arn: NotRequired[str]
    description: NotRequired[str]
    target_arn: str
    core_device_execution_status: CoreDeviceExecutionStatusOrStr
    reason: NotRequired[str]
    creation_timestamp: RFC3339DateTime
    modified_timestamp: RFC3339DateTime
    status_details: NotRequired[EffectiveDeploymentStatusDetailsDict]
