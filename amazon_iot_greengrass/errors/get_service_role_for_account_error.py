from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.internal_server_exception import InternalServerException

GetServiceRoleForAccountErrorBody: TypeAlias = InternalServerException | RawError


@dataclass(frozen=True, slots=True)
class _GetServiceRoleForAccountError:
    def map(self, status_code: int, content: bytes) -> GetServiceRoleForAccountErrorBody:
        match status_code:
            case 500:
                return decode_json[InternalServerException](content)
            case _:
                return RawError(status_code, content)


get_service_role_for_account_error_mapper: Final[
    ErrorMapper[GetServiceRoleForAccountErrorBody]
] = _GetServiceRoleForAccountError()
