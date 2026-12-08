from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SecretsManagerSecretResourceData(SdkBaseModel):
    arn: Optional[str] = Field(default=UNSET, alias="ARN")
    """The ARN of the Secrets Manager secret to make available on the core. The value of the secret's latest version
    (represented by the ''AWSCURRENT'' staging label) is included by default."""

    additional_staging_labels_to_download: Optional[list[str]] = Field(
        default=UNSET, alias="AdditionalStagingLabelsToDownload"
    )
    """Optional. The staging labels whose values you want to make available on the core, in addition to
    ''AWSCURRENT''."""


class SecretsManagerSecretResourceDataDict(TypedDict):
    arn: NotRequired[str]
    additional_staging_labels_to_download: NotRequired[list[str]]
