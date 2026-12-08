from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .effective_deployment import EffectiveDeployment, EffectiveDeploymentDict


class ListEffectiveDeploymentsResponse(SdkBaseModel):
    effective_deployments: Optional[list[EffectiveDeployment]] = Field(default=UNSET, alias="effectiveDeployments")
    """A list that summarizes each deployment on the core device."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The token for the next set of results, or null if there are no additional results."""


class ListEffectiveDeploymentsResponseDict(TypedDict):
    effective_deployments: NotRequired[list[EffectiveDeploymentDict]]
    next_token: NotRequired[str]
