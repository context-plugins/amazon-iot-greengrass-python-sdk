from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .bulk_deployment_result import BulkDeploymentResult, BulkDeploymentResultDict


class ListBulkDeploymentDetailedReportsResponse(SdkBaseModel):
    deployments: Optional[list[BulkDeploymentResult]] = Field(default=UNSET, alias="Deployments")
    """A list of the individual group deployments in the bulk deployment operation."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token for the next set of results, or ''null'' if there are no additional results."""


class ListBulkDeploymentDetailedReportsResponseDict(TypedDict):
    deployments: NotRequired[list[BulkDeploymentResultDict]]
    next_token: NotRequired[str]
