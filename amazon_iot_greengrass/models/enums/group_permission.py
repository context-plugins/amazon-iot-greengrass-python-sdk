from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class GroupPermission(str, Enum):
    """The permissions that the group owner has to the resource. Valid values are ''rw'' (read/write) or ''ro''
    (read-only)."""

    RO = "ro"
    RW = "rw"

    __str__ = str.__str__


GroupPermissionOrStr: TypeAlias = Annotated[GroupPermission | str, open_enum_validator(GroupPermission)]
