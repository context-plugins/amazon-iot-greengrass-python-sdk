from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.internal_server_exception import InternalServerException

DisassociateServiceRoleFromAccountErrorBody: TypeAlias = InternalServerException | RawError


@dataclass(frozen=True, slots=True)
class _DisassociateServiceRoleFromAccountError:
    def map(self, status_code: int, content: bytes) -> DisassociateServiceRoleFromAccountErrorBody:
        match status_code:
            case 500:
                return decode_json[InternalServerException](content)
            case _:
                return RawError(status_code, content)


disassociate_service_role_from_account_error_mapper: Final[
    ErrorMapper[DisassociateServiceRoleFromAccountErrorBody]
] = _DisassociateServiceRoleFromAccountError()
