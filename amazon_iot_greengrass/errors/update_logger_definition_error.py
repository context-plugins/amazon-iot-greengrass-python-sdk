from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.bad_request_exception import BadRequestException

UpdateLoggerDefinitionErrorBody: TypeAlias = BadRequestException | RawError


@dataclass(frozen=True, slots=True)
class _UpdateLoggerDefinitionError:
    def map(self, status_code: int, content: bytes) -> UpdateLoggerDefinitionErrorBody:
        match status_code:
            case 400:
                return decode_json[BadRequestException](content)
            case _:
                return RawError(status_code, content)


update_logger_definition_error_mapper: Final[
    ErrorMapper[UpdateLoggerDefinitionErrorBody]
] = _UpdateLoggerDefinitionError()
