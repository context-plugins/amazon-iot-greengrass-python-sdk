from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.bad_request_exception import BadRequestException

StartBulkDeploymentErrorBody: TypeAlias = BadRequestException | RawError


@dataclass(frozen=True, slots=True)
class _StartBulkDeploymentError:
    def map(self, status_code: int, content: bytes) -> StartBulkDeploymentErrorBody:
        match status_code:
            case 400:
                return decode_json[BadRequestException](content)
            case _:
                return RawError(status_code, content)


start_bulk_deployment_error_mapper: Final[ErrorMapper[StartBulkDeploymentErrorBody]] = _StartBulkDeploymentError()
