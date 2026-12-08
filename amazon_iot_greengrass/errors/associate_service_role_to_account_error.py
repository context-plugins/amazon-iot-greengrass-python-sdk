from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.internal_server_exception import InternalServerException
from ..models.validation_exception import ValidationException

AssociateServiceRoleToAccountErrorBody: TypeAlias = ValidationException | InternalServerException | RawError


@dataclass(frozen=True, slots=True)
class _AssociateServiceRoleToAccountError:
    def map(self, status_code: int, content: bytes) -> AssociateServiceRoleToAccountErrorBody:
        match status_code:
            case 400:
                return decode_json[ValidationException](content)
            case 500:
                return decode_json[InternalServerException](content)
            case _:
                return RawError(status_code, content)


associate_service_role_to_account_error_mapper: Final[
    ErrorMapper[AssociateServiceRoleToAccountErrorBody]
] = _AssociateServiceRoleToAccountError()
