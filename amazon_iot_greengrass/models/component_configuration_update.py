from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ComponentConfigurationUpdate(SdkBaseModel):
    merge: Optional[str] = UNSET
    """A serialized JSON string that contains the configuration object to merge to target devices. The core device
    merges this configuration with the component's existing configuration. If this is the first time a component deploys
    on a device, the core device merges this configuration with the component's default configuration. This means that
    the core device keeps it's existing configuration for keys and values that you don't specify in this object. For
    more information, see Merge configuration updates in the IoT Greengrass V2 Developer Guide."""

    reset: Optional[list[str]] = UNSET
    """The list of configuration nodes to reset to default values on target devices. Use JSON pointers to specify each
    node to reset. JSON pointers start with a forward slash (/) and use forward slashes to separate the key for each
    level in the object. For more information, see the JSON pointer specification and Reset configuration updates in the
    IoT Greengrass V2 Developer Guide."""


class ComponentConfigurationUpdateDict(TypedDict):
    merge: NotRequired[str]
    reset: NotRequired[list[str]]
