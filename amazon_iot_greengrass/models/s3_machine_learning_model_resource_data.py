from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .resource_download_owner_setting import ResourceDownloadOwnerSetting, ResourceDownloadOwnerSettingDict


class S3MachineLearningModelResourceData(SdkBaseModel):
    destination_path: Optional[str] = Field(default=UNSET, alias="DestinationPath")
    """The absolute local path of the resource inside the Lambda environment."""

    owner_setting: Optional[ResourceDownloadOwnerSetting] = Field(default=UNSET, alias="OwnerSetting")
    s3_uri: Optional[str] = Field(default=UNSET, alias="S3Uri")
    """The URI of the source model in an S3 bucket. The model package must be in tar.gz or .zip format."""


class S3MachineLearningModelResourceDataDict(TypedDict):
    destination_path: NotRequired[str]
    owner_setting: NotRequired[ResourceDownloadOwnerSettingDict]
    s3_uri: NotRequired[str]
