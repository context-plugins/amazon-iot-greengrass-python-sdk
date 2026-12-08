from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SoftwareToUpdate(str, Enum):
    CORE = "core"
    OTA_AGENT = "ota_agent"

    __str__ = str.__str__


SoftwareToUpdateOrStr: TypeAlias = Annotated[SoftwareToUpdate | str, open_enum_validator(SoftwareToUpdate)]
