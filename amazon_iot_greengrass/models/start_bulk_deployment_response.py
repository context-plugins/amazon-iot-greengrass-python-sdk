from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class StartBulkDeploymentResponse(SdkBaseModel):
    bulk_deployment_arn: Optional[str] = Field(default=UNSET, alias="BulkDeploymentArn")
    """The ARN of the bulk deployment."""

    bulk_deployment_id: Optional[str] = Field(default=UNSET, alias="BulkDeploymentId")
    """The ID of the bulk deployment."""


class StartBulkDeploymentResponseDict(TypedDict):
    bulk_deployment_arn: NotRequired[str]
    bulk_deployment_id: NotRequired[str]
