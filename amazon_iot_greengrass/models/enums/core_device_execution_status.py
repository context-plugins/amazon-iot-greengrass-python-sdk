from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CoreDeviceExecutionStatus(str, Enum):
    """The status of the deployment job on the Greengrass core device. IN_PROGRESS – The deployment job is running.
    QUEUED – The deployment job is in the job queue and waiting to run. FAILED – The deployment failed. For more
    information, see the statusDetails field. COMPLETED – The deployment to an IoT thing was completed successfully.
    TIMED_OUT – The deployment didn't complete in the allotted time. CANCELED – The deployment was canceled by the user.
    REJECTED – The deployment was rejected. For more information, see the statusDetails field. SUCCEEDED – The
    deployment to an IoT thing group was complete"""

    IN_PROGRESS = "IN_PROGRESS"
    QUEUED = "QUEUED"
    FAILED = "FAILED"
    COMPLETED = "COMPLETED"
    TIMED_OUT = "TIMED_OUT"
    CANCELED = "CANCELED"
    REJECTED = "REJECTED"
    SUCCEEDED = "SUCCEEDED"

    __str__ = str.__str__


CoreDeviceExecutionStatusOrStr: TypeAlias = Annotated[
    CoreDeviceExecutionStatus | str, open_enum_validator(CoreDeviceExecutionStatus)
]
