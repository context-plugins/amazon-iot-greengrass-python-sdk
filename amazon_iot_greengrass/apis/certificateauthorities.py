from __future__ import annotations

from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_json_decoder,
    json_body,
    json_decoder,
    param,
    unwrap,
)
from ..errors.create_group_certificate_authority_error import (
    CreateGroupCertificateAuthorityErrorBody,
    create_group_certificate_authority_error_mapper,
)
from ..errors.get_group_certificate_authority_error import (
    GetGroupCertificateAuthorityErrorBody,
    get_group_certificate_authority_error_mapper,
)
from ..errors.get_group_certificate_configuration_error import (
    GetGroupCertificateConfigurationErrorBody,
    get_group_certificate_configuration_error_mapper,
)
from ..errors.list_group_certificate_authorities_error import (
    ListGroupCertificateAuthoritiesErrorBody,
    list_group_certificate_authorities_error_mapper,
)
from ..errors.update_group_certificate_configuration_error import (
    UpdateGroupCertificateConfigurationErrorBody,
    update_group_certificate_configuration_error_mapper,
)
from ..models.create_group_certificate_authority_response import CreateGroupCertificateAuthorityResponse
from ..models.get_group_certificate_authority_response import GetGroupCertificateAuthorityResponse
from ..models.get_group_certificate_configuration_response import GetGroupCertificateConfigurationResponse
from ..models.greengrass_groups_certificateauthorities_configuration_expiry_request import (
    GreengrassGroupsCertificateauthoritiesConfigurationExpiryRequest,
    GreengrassGroupsCertificateauthoritiesConfigurationExpiryRequestDict,
)
from ..models.list_group_certificate_authorities_response import ListGroupCertificateAuthoritiesResponse
from ..models.update_group_certificate_configuration_response import UpdateGroupCertificateConfigurationResponse
from ..server.server import Server


class Certificateauthorities:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = CertificateauthoritiesWithRawResponse(client, server, auth)

    def create_group_certificate_authority(
        self,
        group_id: str,
        *,
        x_amzn_client_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateGroupCertificateAuthorityResponse:
        """Creates a CA for the group. If a CA already exists, it will rotate the existing CA.

        Args:
            group_id: The ID of the Greengrass group.
            x_amzn_client_token: A client token used to correlate requests and responses.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(
            self._with_raw_response.create_group_certificate_authority(
                group_id, x_amzn_client_token=x_amzn_client_token, request_options=request_options
            ),
        )

    def get_group_certificate_authority(
        self, certificate_authority_id: str, group_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetGroupCertificateAuthorityResponse:
        """Retreives the CA associated with a group. Returns the public key of the CA.

        Args:
            certificate_authority_id: The ID of the certificate authority.
            group_id: The ID of the Greengrass group.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(
            self._with_raw_response.get_group_certificate_authority(
                certificate_authority_id, group_id, request_options=request_options
            ),
        )

    def get_group_certificate_configuration(
        self, group_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetGroupCertificateConfigurationResponse:
        """Retrieves the current configuration for the CA used by the group.

        Args:
            group_id: The ID of the Greengrass group.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(
            self._with_raw_response.get_group_certificate_configuration(group_id, request_options=request_options)
        )

    def list_group_certificate_authorities(
        self, group_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ListGroupCertificateAuthoritiesResponse:
        """Retrieves the current CAs for a group.

        Args:
            group_id: The ID of the Greengrass group.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(
            self._with_raw_response.list_group_certificate_authorities(group_id, request_options=request_options)
        )

    def update_group_certificate_configuration(
        self,
        group_id: str,
        *,
        body: (
            GreengrassGroupsCertificateauthoritiesConfigurationExpiryRequest
            | GreengrassGroupsCertificateauthoritiesConfigurationExpiryRequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateGroupCertificateConfigurationResponse:
        """Updates the Certificate expiry time for a group.

        Args:
            group_id: The ID of the Greengrass group.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(
            self._with_raw_response.update_group_certificate_configuration(
                group_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> CertificateauthoritiesWithRawResponse:
        return self._with_raw_response


class AsyncCertificateauthorities:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncCertificateauthoritiesWithRawResponse(client, server, auth)

    async def create_group_certificate_authority(
        self,
        group_id: str,
        *,
        x_amzn_client_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateGroupCertificateAuthorityResponse:
        """Creates a CA for the group. If a CA already exists, it will rotate the existing CA.

        Args:
            group_id: The ID of the Greengrass group.
            x_amzn_client_token: A client token used to correlate requests and responses.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(
            await self._with_raw_response.create_group_certificate_authority(
                group_id, x_amzn_client_token=x_amzn_client_token, request_options=request_options
            ),
        )

    async def get_group_certificate_authority(
        self, certificate_authority_id: str, group_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetGroupCertificateAuthorityResponse:
        """Retreives the CA associated with a group. Returns the public key of the CA.

        Args:
            certificate_authority_id: The ID of the certificate authority.
            group_id: The ID of the Greengrass group.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_group_certificate_authority(
                certificate_authority_id, group_id, request_options=request_options
            ),
        )

    async def get_group_certificate_configuration(
        self, group_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetGroupCertificateConfigurationResponse:
        """Retrieves the current configuration for the CA used by the group.

        Args:
            group_id: The ID of the Greengrass group.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_group_certificate_configuration(group_id, request_options=request_options)
        )

    async def list_group_certificate_authorities(
        self, group_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ListGroupCertificateAuthoritiesResponse:
        """Retrieves the current CAs for a group.

        Args:
            group_id: The ID of the Greengrass group.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_group_certificate_authorities(group_id, request_options=request_options)
        )

    async def update_group_certificate_configuration(
        self,
        group_id: str,
        *,
        body: (
            GreengrassGroupsCertificateauthoritiesConfigurationExpiryRequest
            | GreengrassGroupsCertificateauthoritiesConfigurationExpiryRequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateGroupCertificateConfigurationResponse:
        """Updates the Certificate expiry time for a group.

        Args:
            group_id: The ID of the Greengrass group.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(
            await self._with_raw_response.update_group_certificate_configuration(
                group_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncCertificateauthoritiesWithRawResponse:
        return self._with_raw_response


class CertificateauthoritiesWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_group_certificate_authority(
        self,
        group_id: str,
        *,
        x_amzn_client_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateGroupCertificateAuthorityResponse, CreateGroupCertificateAuthorityErrorBody]:
        """Creates a CA for the group. If a CA already exists, it will rotate the existing CA.

        Args:
            group_id: The ID of the Greengrass group.
            x_amzn_client_token: A client token used to correlate requests and responses.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/greengrass/groups/{GroupId}/certificateauthorities"),
            path_params=[param[str]("GroupId", group_id)],
            headers=[
                param[str | None]("X-Amzn-Client-Token", x_amzn_client_token),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateGroupCertificateAuthorityResponse],
            error_mapper=create_group_certificate_authority_error_mapper,
            request_options=request_options,
        )

    def get_group_certificate_authority(
        self, certificate_authority_id: str, group_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetGroupCertificateAuthorityResponse, GetGroupCertificateAuthorityErrorBody]:
        """Retreives the CA associated with a group. Returns the public key of the CA.

        Args:
            certificate_authority_id: The ID of the certificate authority.
            group_id: The ID of the Greengrass group.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/greengrass/groups/{GroupId}/certificateauthorities/{CertificateAuthorityId}"
            ),
            path_params=[
                param[str]("CertificateAuthorityId", certificate_authority_id),
                param[str]("GroupId", group_id),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetGroupCertificateAuthorityResponse],
            error_mapper=get_group_certificate_authority_error_mapper,
            request_options=request_options,
        )

    def get_group_certificate_configuration(
        self, group_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetGroupCertificateConfigurationResponse, GetGroupCertificateConfigurationErrorBody]:
        """Retrieves the current configuration for the CA used by the group.

        Args:
            group_id: The ID of the Greengrass group.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/greengrass/groups/{GroupId}/certificateauthorities/configuration/expiry"
            ),
            path_params=[param[str]("GroupId", group_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetGroupCertificateConfigurationResponse],
            error_mapper=get_group_certificate_configuration_error_mapper,
            request_options=request_options,
        )

    def list_group_certificate_authorities(
        self, group_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ListGroupCertificateAuthoritiesResponse, ListGroupCertificateAuthoritiesErrorBody]:
        """Retrieves the current CAs for a group.

        Args:
            group_id: The ID of the Greengrass group.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/greengrass/groups/{GroupId}/certificateauthorities"),
            path_params=[param[str]("GroupId", group_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListGroupCertificateAuthoritiesResponse],
            error_mapper=list_group_certificate_authorities_error_mapper,
            request_options=request_options,
        )

    def update_group_certificate_configuration(
        self,
        group_id: str,
        *,
        body: (
            GreengrassGroupsCertificateauthoritiesConfigurationExpiryRequest
            | GreengrassGroupsCertificateauthoritiesConfigurationExpiryRequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateGroupCertificateConfigurationResponse, UpdateGroupCertificateConfigurationErrorBody]:
        """Updates the Certificate expiry time for a group.

        Args:
            group_id: The ID of the Greengrass group.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default(
                "/greengrass/groups/{GroupId}/certificateauthorities/configuration/expiry"
            ),
            path_params=[param[str]("GroupId", group_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    GreengrassGroupsCertificateauthoritiesConfigurationExpiryRequest
                    | GreengrassGroupsCertificateauthoritiesConfigurationExpiryRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateGroupCertificateConfigurationResponse],
            error_mapper=update_group_certificate_configuration_error_mapper,
            request_options=request_options,
        )


class AsyncCertificateauthoritiesWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_group_certificate_authority(
        self,
        group_id: str,
        *,
        x_amzn_client_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateGroupCertificateAuthorityResponse, CreateGroupCertificateAuthorityErrorBody]:
        """Creates a CA for the group. If a CA already exists, it will rotate the existing CA.

        Args:
            group_id: The ID of the Greengrass group.
            x_amzn_client_token: A client token used to correlate requests and responses.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/greengrass/groups/{GroupId}/certificateauthorities"),
            path_params=[param[str]("GroupId", group_id)],
            headers=[
                param[str | None]("X-Amzn-Client-Token", x_amzn_client_token),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateGroupCertificateAuthorityResponse],
            error_mapper=create_group_certificate_authority_error_mapper,
            request_options=request_options,
        )

    async def get_group_certificate_authority(
        self, certificate_authority_id: str, group_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetGroupCertificateAuthorityResponse, GetGroupCertificateAuthorityErrorBody]:
        """Retreives the CA associated with a group. Returns the public key of the CA.

        Args:
            certificate_authority_id: The ID of the certificate authority.
            group_id: The ID of the Greengrass group.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/greengrass/groups/{GroupId}/certificateauthorities/{CertificateAuthorityId}"
            ),
            path_params=[
                param[str]("CertificateAuthorityId", certificate_authority_id),
                param[str]("GroupId", group_id),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetGroupCertificateAuthorityResponse],
            error_mapper=get_group_certificate_authority_error_mapper,
            request_options=request_options,
        )

    async def get_group_certificate_configuration(
        self, group_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetGroupCertificateConfigurationResponse, GetGroupCertificateConfigurationErrorBody]:
        """Retrieves the current configuration for the CA used by the group.

        Args:
            group_id: The ID of the Greengrass group.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/greengrass/groups/{GroupId}/certificateauthorities/configuration/expiry"
            ),
            path_params=[param[str]("GroupId", group_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetGroupCertificateConfigurationResponse],
            error_mapper=get_group_certificate_configuration_error_mapper,
            request_options=request_options,
        )

    async def list_group_certificate_authorities(
        self, group_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[ListGroupCertificateAuthoritiesResponse, ListGroupCertificateAuthoritiesErrorBody]:
        """Retrieves the current CAs for a group.

        Args:
            group_id: The ID of the Greengrass group.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/greengrass/groups/{GroupId}/certificateauthorities"),
            path_params=[param[str]("GroupId", group_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListGroupCertificateAuthoritiesResponse],
            error_mapper=list_group_certificate_authorities_error_mapper,
            request_options=request_options,
        )

    async def update_group_certificate_configuration(
        self,
        group_id: str,
        *,
        body: (
            GreengrassGroupsCertificateauthoritiesConfigurationExpiryRequest
            | GreengrassGroupsCertificateauthoritiesConfigurationExpiryRequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateGroupCertificateConfigurationResponse, UpdateGroupCertificateConfigurationErrorBody]:
        """Updates the Certificate expiry time for a group.

        Args:
            group_id: The ID of the Greengrass group.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default(
                "/greengrass/groups/{GroupId}/certificateauthorities/configuration/expiry"
            ),
            path_params=[param[str]("GroupId", group_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    GreengrassGroupsCertificateauthoritiesConfigurationExpiryRequest
                    | GreengrassGroupsCertificateauthoritiesConfigurationExpiryRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateGroupCertificateConfigurationResponse],
            error_mapper=update_group_certificate_configuration_error_mapper,
            request_options=request_options,
        )
