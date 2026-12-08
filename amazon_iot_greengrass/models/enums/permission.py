from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Permission(str, Enum):
    """The permissions that the Lambda function has to the resource. Can be one of ''rw'' (read/write) or ''ro''
    (read-only)."""

    RO = "ro"
    RW = "rw"

    __str__ = str.__str__


PermissionOrStr: TypeAlias = Annotated[Permission | str, open_enum_validator(Permission)]
