from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .resource_download_owner_setting import ResourceDownloadOwnerSetting, ResourceDownloadOwnerSettingDict


class SageMakerMachineLearningModelResourceData(SdkBaseModel):
    destination_path: Optional[str] = Field(default=UNSET, alias="DestinationPath")
    """The absolute local path of the resource inside the Lambda environment."""

    owner_setting: Optional[ResourceDownloadOwnerSetting] = Field(default=UNSET, alias="OwnerSetting")
    sage_maker_job_arn: Optional[str] = Field(default=UNSET, alias="SageMakerJobArn")
    """The ARN of the Amazon SageMaker training job that represents the source model."""


class SageMakerMachineLearningModelResourceDataDict(TypedDict):
    destination_path: NotRequired[str]
    owner_setting: NotRequired[ResourceDownloadOwnerSettingDict]
    sage_maker_job_arn: NotRequired[str]
