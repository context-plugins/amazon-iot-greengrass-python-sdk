from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .local_device_resource_data import LocalDeviceResourceData, LocalDeviceResourceDataDict
from .local_volume_resource_data import LocalVolumeResourceData, LocalVolumeResourceDataDict
from .s3_machine_learning_model_resource_data import (
    S3MachineLearningModelResourceData,
    S3MachineLearningModelResourceDataDict,
)
from .sage_maker_machine_learning_model_resource_data import (
    SageMakerMachineLearningModelResourceData,
    SageMakerMachineLearningModelResourceDataDict,
)
from .secrets_manager_secret_resource_data import SecretsManagerSecretResourceData, SecretsManagerSecretResourceDataDict


class ResourceDataContainer(SdkBaseModel):
    local_device_resource_data: Optional[LocalDeviceResourceData] = Field(
        default=UNSET, alias="LocalDeviceResourceData"
    )
    local_volume_resource_data: Optional[LocalVolumeResourceData] = Field(
        default=UNSET, alias="LocalVolumeResourceData"
    )
    s3_machine_learning_model_resource_data: Optional[S3MachineLearningModelResourceData] = Field(
        default=UNSET, alias="S3MachineLearningModelResourceData"
    )
    sage_maker_machine_learning_model_resource_data: Optional[SageMakerMachineLearningModelResourceData] = Field(
        default=UNSET, alias="SageMakerMachineLearningModelResourceData"
    )
    secrets_manager_secret_resource_data: Optional[SecretsManagerSecretResourceData] = Field(
        default=UNSET, alias="SecretsManagerSecretResourceData"
    )


class ResourceDataContainerDict(TypedDict):
    local_device_resource_data: NotRequired[LocalDeviceResourceDataDict]
    local_volume_resource_data: NotRequired[LocalVolumeResourceDataDict]
    s3_machine_learning_model_resource_data: NotRequired[S3MachineLearningModelResourceDataDict]
    sage_maker_machine_learning_model_resource_data: NotRequired[SageMakerMachineLearningModelResourceDataDict]
    secrets_manager_secret_resource_data: NotRequired[SecretsManagerSecretResourceDataDict]
