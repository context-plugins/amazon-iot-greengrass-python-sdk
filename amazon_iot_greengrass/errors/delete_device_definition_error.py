from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.bad_request_exception import BadRequestException

DeleteDeviceDefinitionErrorBody: TypeAlias = BadRequestException | RawError


@dataclass(frozen=True, slots=True)
class _DeleteDeviceDefinitionError:
    def map(self, status_code: int, content: bytes) -> DeleteDeviceDefinitionErrorBody:
        match status_code:
            case 400:
                return decode_json[BadRequestException](content)
            case _:
                return RawError(status_code, content)


delete_device_definition_error_mapper: Final[
    ErrorMapper[DeleteDeviceDefinitionErrorBody]
] = _DeleteDeviceDefinitionError()
