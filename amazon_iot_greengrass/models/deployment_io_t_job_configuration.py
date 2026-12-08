from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .io_t_job_abort_config import IoTJobAbortConfig, IoTJobAbortConfigDict
from .io_t_job_executions_rollout_config import IoTJobExecutionsRolloutConfig, IoTJobExecutionsRolloutConfigDict
from .io_t_job_timeout_config import IoTJobTimeoutConfig, IoTJobTimeoutConfigDict


class DeploymentIoTJobConfiguration(SdkBaseModel):
    job_executions_rollout_config: Optional[IoTJobExecutionsRolloutConfig] = Field(
        default=UNSET, alias="jobExecutionsRolloutConfig"
    )
    abort_config: Optional[IoTJobAbortConfig] = Field(default=UNSET, alias="abortConfig")
    timeout_config: Optional[IoTJobTimeoutConfig] = Field(default=UNSET, alias="timeoutConfig")


class DeploymentIoTJobConfigurationDict(TypedDict):
    job_executions_rollout_config: NotRequired[IoTJobExecutionsRolloutConfigDict]
    abort_config: NotRequired[IoTJobAbortConfigDict]
    timeout_config: NotRequired[IoTJobTimeoutConfigDict]
