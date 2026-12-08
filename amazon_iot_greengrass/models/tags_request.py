from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class TagsRequest(SdkBaseModel):
    tags: dict[str, str]
    """A list of key-value pairs that contain metadata for the resource. For more information, see Tag your resources in
    the IoT Greengrass V2 Developer Guide."""


class TagsRequestDict(TypedDict):
    tags: dict[str, str]
