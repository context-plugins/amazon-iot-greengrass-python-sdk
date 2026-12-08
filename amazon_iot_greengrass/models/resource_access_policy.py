from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.permission import PermissionOrStr


class ResourceAccessPolicy(SdkBaseModel):
    permission: Optional[PermissionOrStr] = Field(default=UNSET, alias="Permission")
    """The permissions that the Lambda function has to the resource. Can be one of ''rw'' (read/write) or ''ro''
    (read-only)."""

    resource_id: str = Field(alias="ResourceId")
    """The ID of the resource. (This ID is assigned to the resource when you create the resource definiton.)"""


class ResourceAccessPolicyDict(TypedDict):
    permission: NotRequired[PermissionOrStr]
    resource_id: str
