from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .deployment import Deployment, DeploymentDict


class ListDeploymentsResponse(SdkBaseModel):
    deployments: Optional[list[Deployment]] = UNSET
    """A list that summarizes each deployment."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token for the next set of results, or null if there are no additional results."""


class ListDeploymentsResponseDict(TypedDict):
    deployments: NotRequired[list[DeploymentDict]]
    next_token: NotRequired[str]
