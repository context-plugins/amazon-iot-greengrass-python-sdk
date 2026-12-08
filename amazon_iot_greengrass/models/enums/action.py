from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Action(str, Enum):
    """Whether or not to notify components and wait for components to become safe to update. Choose from the following
    options: NOTIFY_COMPONENTS – The deployment notifies each component before it stops and updates that component.
    Components can use the SubscribeToComponentUpdates IPC operation to receive these notifications. Then, components
    can respond with the DeferComponentUpdate IPC operation. For more information, see Create deployments in the IoT
    Greengrass V2 Developer Guide. SKIP_NOTIFY_COMPONENTS – The deployment doesn't notify components or wait for them to
    be safe to update. Default: NOTI"""

    NOTIFY_COMPONENTS = "NOTIFY_COMPONENTS"
    SKIP_NOTIFY_COMPONENTS = "SKIP_NOTIFY_COMPONENTS"

    __str__ = str.__str__


ActionOrStr: TypeAlias = Annotated[Action | str, open_enum_validator(Action)]
