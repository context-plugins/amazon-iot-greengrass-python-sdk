from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GreengrassGroupsDeploymentsResetRequest(SdkBaseModel):
    force: Optional[bool] = Field(default=UNSET, alias="Force")
    """If true, performs a best-effort only core reset."""


class GreengrassGroupsDeploymentsResetRequestDict(TypedDict):
    force: NotRequired[bool]
