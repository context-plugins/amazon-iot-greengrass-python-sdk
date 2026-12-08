from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class BulkDeploymentStatus(str, Enum):
    """The status of the bulk deployment."""

    INITIALIZING = "Initializing"
    RUNNING = "Running"
    COMPLETED = "Completed"
    STOPPING = "Stopping"
    STOPPED = "Stopped"
    FAILED = "Failed"

    __str__ = str.__str__


BulkDeploymentStatusOrStr: TypeAlias = Annotated[BulkDeploymentStatus | str, open_enum_validator(BulkDeploymentStatus)]
