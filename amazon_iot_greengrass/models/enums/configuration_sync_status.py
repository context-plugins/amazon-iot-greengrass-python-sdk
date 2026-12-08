from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ConfigurationSyncStatus(str, Enum):
    """Synchronization status of the device reported configuration with the desired configuration."""

    IN_SYNC = "InSync"
    OUT_OF_SYNC = "OutOfSync"

    __str__ = str.__str__


ConfigurationSyncStatusOrStr: TypeAlias = Annotated[
    ConfigurationSyncStatus | str, open_enum_validator(ConfigurationSyncStatus)
]
