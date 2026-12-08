from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.bad_request_exception import BadRequestException

ListGroupVersionsErrorBody: TypeAlias = BadRequestException | RawError


@dataclass(frozen=True, slots=True)
class _ListGroupVersionsError:
    def map(self, status_code: int, content: bytes) -> ListGroupVersionsErrorBody:
        match status_code:
            case 400:
                return decode_json[BadRequestException](content)
            case _:
                return RawError(status_code, content)


list_group_versions_error_mapper: Final[ErrorMapper[ListGroupVersionsErrorBody]] = _ListGroupVersionsError()
