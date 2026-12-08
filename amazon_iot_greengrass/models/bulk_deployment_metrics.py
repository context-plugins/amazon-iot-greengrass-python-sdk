from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class BulkDeploymentMetrics(SdkBaseModel):
    invalid_input_records: Optional[int] = Field(default=UNSET, alias="InvalidInputRecords")
    """The total number of records that returned a non-retryable error. For example, this can occur if a group record
    from the input file uses an invalid format or specifies a nonexistent group version, or if the execution role
    doesn't grant permission to deploy a group or group version."""

    records_processed: Optional[int] = Field(default=UNSET, alias="RecordsProcessed")
    """The total number of group records from the input file that have been processed so far, or attempted."""

    retry_attempts: Optional[int] = Field(default=UNSET, alias="RetryAttempts")
    """The total number of deployment attempts that returned a retryable error. For example, a retry is triggered if the
    attempt to deploy a group returns a throttling error. ''StartBulkDeployment'' retries a group deployment up to five
    times."""


class BulkDeploymentMetricsDict(TypedDict):
    invalid_input_records: NotRequired[int]
    records_processed: NotRequired[int]
    retry_attempts: NotRequired[int]
