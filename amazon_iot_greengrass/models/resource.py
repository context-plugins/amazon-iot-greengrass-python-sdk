from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .resource_data_container import ResourceDataContainer, ResourceDataContainerDict


class Resource(SdkBaseModel):
    id: str = Field(alias="Id")
    """The resource ID, used to refer to a resource in the Lambda function configuration. Max length is 128 characters
    with pattern ''[a-zA-Z0-9:_-]+''. This must be unique within a Greengrass group."""

    name: str = Field(alias="Name")
    """The descriptive resource name, which is displayed on the AWS IoT Greengrass console. Max length 128 characters
    with pattern ''[a-zA-Z0-9:_-]+''. This must be unique within a Greengrass group."""

    resource_data_container: ResourceDataContainer = Field(alias="ResourceDataContainer")


class ResourceDict(TypedDict):
    id: str
    name: str
    resource_data_container: ResourceDataContainerDict
