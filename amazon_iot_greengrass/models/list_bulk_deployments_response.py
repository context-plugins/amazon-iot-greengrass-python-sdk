from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .bulk_deployment import BulkDeployment, BulkDeploymentDict


class ListBulkDeploymentsResponse(SdkBaseModel):
    bulk_deployments: Optional[list[BulkDeployment]] = Field(default=UNSET, alias="BulkDeployments")
    """A list of bulk deployments."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token for the next set of results, or ''null'' if there are no additional results."""


class ListBulkDeploymentsResponseDict(TypedDict):
    bulk_deployments: NotRequired[list[BulkDeploymentDict]]
    next_token: NotRequired[str]
