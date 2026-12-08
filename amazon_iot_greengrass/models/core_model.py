from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CoreModel(SdkBaseModel):
    certificate_arn: str = Field(alias="CertificateArn")
    """The ARN of the certificate associated with the core."""

    id: str = Field(alias="Id")
    """A descriptive or arbitrary ID for the core. This value must be unique within the core definition version. Max
    length is 128 characters with pattern ''[a-zA-Z0-9:_-]+''."""

    sync_shadow: Optional[bool] = Field(default=UNSET, alias="SyncShadow")
    """If true, the core's local shadow is automatically synced with the cloud."""

    thing_arn: str = Field(alias="ThingArn")
    """The ARN of the thing which is the core."""


class CoreModelDict(TypedDict):
    certificate_arn: str
    id: str
    sync_shadow: NotRequired[bool]
    thing_arn: str
