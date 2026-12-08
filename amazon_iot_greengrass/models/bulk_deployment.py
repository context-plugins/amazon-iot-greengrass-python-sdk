from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class BulkDeployment(SdkBaseModel):
    bulk_deployment_arn: Optional[str] = Field(default=UNSET, alias="BulkDeploymentArn")
    """The ARN of the bulk deployment."""

    bulk_deployment_id: Optional[str] = Field(default=UNSET, alias="BulkDeploymentId")
    """The ID of the bulk deployment."""

    created_at: Optional[str] = Field(default=UNSET, alias="CreatedAt")
    """The time, in ISO format, when the deployment was created."""


class BulkDeploymentDict(TypedDict):
    bulk_deployment_arn: NotRequired[str]
    bulk_deployment_id: NotRequired[str]
    created_at: NotRequired[str]
