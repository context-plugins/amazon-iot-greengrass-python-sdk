from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class HistoryFilter(str, Enum):
    ALL = "ALL"
    LATEST_ONLY = "LATEST_ONLY"

    __str__ = str.__str__


HistoryFilterOrStr: TypeAlias = Annotated[HistoryFilter | str, open_enum_validator(HistoryFilter)]
