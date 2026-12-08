from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.bad_request_exception import BadRequestException

CreateSubscriptionDefinitionErrorBody: TypeAlias = BadRequestException | RawError


@dataclass(frozen=True, slots=True)
class _CreateSubscriptionDefinitionError:
    def map(self, status_code: int, content: bytes) -> CreateSubscriptionDefinitionErrorBody:
        match status_code:
            case 400:
                return decode_json[BadRequestException](content)
            case _:
                return RawError(status_code, content)


create_subscription_definition_error_mapper: Final[
    ErrorMapper[CreateSubscriptionDefinitionErrorBody]
] = _CreateSubscriptionDefinitionError()
