from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class FunctionRunAsConfig(SdkBaseModel):
    gid: Optional[int] = Field(default=UNSET, alias="Gid")
    """The group ID whose permissions are used to run a Lambda function."""

    uid: Optional[int] = Field(default=UNSET, alias="Uid")
    """The user ID whose permissions are used to run a Lambda function."""


class FunctionRunAsConfigDict(TypedDict):
    gid: NotRequired[int]
    uid: NotRequired[int]
