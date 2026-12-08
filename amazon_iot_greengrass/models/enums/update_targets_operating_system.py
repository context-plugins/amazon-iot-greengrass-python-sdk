from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class UpdateTargetsOperatingSystem(str, Enum):
    UBUNTU = "ubuntu"
    RASPBIAN = "raspbian"
    AMAZON_LINUX = "amazon_linux"
    OPENWRT = "openwrt"

    __str__ = str.__str__


UpdateTargetsOperatingSystemOrStr: TypeAlias = Annotated[
    UpdateTargetsOperatingSystem | str, open_enum_validator(UpdateTargetsOperatingSystem)
]
