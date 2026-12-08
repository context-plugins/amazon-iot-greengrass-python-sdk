from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.bad_request_exception import BadRequestException

UntagResource1ErrorBody: TypeAlias = BadRequestException | RawError


@dataclass(frozen=True, slots=True)
class _UntagResource1Error:
    def map(self, status_code: int, content: bytes) -> UntagResource1ErrorBody:
        match status_code:
            case 400:
                return decode_json[BadRequestException](content)
            case _:
                return RawError(status_code, content)


untag_resource1_error_mapper: Final[ErrorMapper[UntagResource1ErrorBody]] = _UntagResource1Error()
