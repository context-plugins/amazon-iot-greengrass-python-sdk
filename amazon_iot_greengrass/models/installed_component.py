from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.lifecycle_state import LifecycleStateOrStr


class InstalledComponent(SdkBaseModel):
    component_name: Optional[str] = Field(default=UNSET, alias="componentName")
    """The name of the component."""

    component_version: Optional[str] = Field(default=UNSET, alias="componentVersion")
    """The version of the component."""

    lifecycle_state: Optional[LifecycleStateOrStr] = Field(default=UNSET, alias="lifecycleState")
    """The lifecycle state of the component."""

    lifecycle_state_details: Optional[str] = Field(default=UNSET, alias="lifecycleStateDetails")
    """A detailed response about the lifecycle state of the component that explains the reason why a component has an
    error or is broken."""

    is_root: Optional[bool] = Field(default=UNSET, alias="isRoot")
    """Whether or not the component is a root component."""

    last_status_change_timestamp: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastStatusChangeTimestamp")
    """The status of how current the data is. This response is based off of component state changes. The status reflects
    component disruptions and deployments. If a component only sees a configuration update during a deployment, it might
    not undergo a state change and this status would not be updated."""

    last_reported_timestamp: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastReportedTimestamp")
    """The last time the Greengrass core device sent a message containing a component's state to the Amazon Web Services
    Cloud. A component does not need to see a state change for this field to update."""

    last_installation_source: Optional[str] = Field(default=UNSET, alias="lastInstallationSource")
    """The most recent deployment source that brought the component to the Greengrass core device. For a thing group
    deployment or thing deployment, the source will be the ID of the last deployment that contained the component. For
    local deployments it will be LOCAL. Any deployment will attempt to reinstall currently broken components on the
    device, which will update the last installation source."""

    lifecycle_status_codes: Optional[list[str]] = Field(default=UNSET, alias="lifecycleStatusCodes")
    """The status codes that indicate the reason for failure whenever the lifecycleState has an error or is in a broken
    state. Greengrass nucleus v2.8.0 or later is required to get an accurate lifecycleStatusCodes response. This
    response can be inaccurate in earlier Greengrass nucleus versions."""


class InstalledComponentDict(TypedDict):
    component_name: NotRequired[str]
    component_version: NotRequired[str]
    lifecycle_state: NotRequired[LifecycleStateOrStr]
    lifecycle_state_details: NotRequired[str]
    is_root: NotRequired[bool]
    last_status_change_timestamp: NotRequired[RFC3339DateTime]
    last_reported_timestamp: NotRequired[RFC3339DateTime]
    last_installation_source: NotRequired[str]
    lifecycle_status_codes: NotRequired[list[str]]
