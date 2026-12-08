from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.action import ActionOrStr


class DeploymentComponentUpdatePolicy(SdkBaseModel):
    timeout_in_seconds: Optional[int] = Field(default=UNSET, alias="timeoutInSeconds")
    """The amount of time in seconds that each component on a device has to report that it's safe to update. If the
    component waits for longer than this timeout, then the deployment proceeds on the device. Default: 60"""

    action: Optional[ActionOrStr] = UNSET
    """Whether or not to notify components and wait for components to become safe to update. Choose from the following
    options: NOTIFY_COMPONENTS – The deployment notifies each component before it stops and updates that component.
    Components can use the SubscribeToComponentUpdates IPC operation to receive these notifications. Then, components
    can respond with the DeferComponentUpdate IPC operation. For more information, see Create deployments in the IoT
    Greengrass V2 Developer Guide. SKIP_NOTIFY_COMPONENTS – The deployment doesn't notify components or wait for them to
    be safe to update. Default: NOTI"""


class DeploymentComponentUpdatePolicyDict(TypedDict):
    timeout_in_seconds: NotRequired[int]
    action: NotRequired[ActionOrStr]
