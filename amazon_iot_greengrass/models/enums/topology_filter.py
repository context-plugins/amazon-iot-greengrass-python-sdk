from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TopologyFilter(str, Enum):
    ALL = "ALL"
    ROOT = "ROOT"

    __str__ = str.__str__


TopologyFilterOrStr: TypeAlias = Annotated[TopologyFilter | str, open_enum_validator(TopologyFilter)]
