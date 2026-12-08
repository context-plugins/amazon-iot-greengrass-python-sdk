from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.bad_request_exception import BadRequestException

ListSubscriptionDefinitionVersionsErrorBody: TypeAlias = BadRequestException | RawError


@dataclass(frozen=True, slots=True)
class _ListSubscriptionDefinitionVersionsError:
    def map(self, status_code: int, content: bytes) -> ListSubscriptionDefinitionVersionsErrorBody:
        match status_code:
            case 400:
                return decode_json[BadRequestException](content)
            case _:
                return RawError(status_code, content)


list_subscription_definition_versions_error_mapper: Final[
    ErrorMapper[ListSubscriptionDefinitionVersionsErrorBody]
] = _ListSubscriptionDefinitionVersionsError()
