from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ComponentPlatform(SdkBaseModel):
    name: Optional[str] = UNSET
    """The friendly name of the platform. This name helps you identify the platform. If you omit this parameter, IoT
    Greengrass creates a friendly name from the os and architecture of the platform."""

    attributes: Optional[dict[str, str]] = UNSET
    """A dictionary of attributes for the platform. The IoT Greengrass Core software defines the os and architecture by
    default. You can specify additional platform attributes for a core device when you deploy the Greengrass nucleus
    component. For more information, see the Greengrass nucleus component in the IoT Greengrass V2 Developer Guide."""


class ComponentPlatformDict(TypedDict):
    name: NotRequired[str]
    attributes: NotRequired[dict[str, str]]
