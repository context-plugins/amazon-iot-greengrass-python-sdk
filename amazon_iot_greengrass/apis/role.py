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
from ..errors.associate_role_to_group_error import AssociateRoleToGroupErrorBody, associate_role_to_group_error_mapper
from ..errors.disassociate_role_from_group_error import (
    DisassociateRoleFromGroupErrorBody,
    disassociate_role_from_group_error_mapper,
)
from ..errors.get_associated_role_error import GetAssociatedRoleErrorBody, get_associated_role_error_mapper
from ..models.associate_role_to_group_response import AssociateRoleToGroupResponse
from ..models.disassociate_role_from_group_response import DisassociateRoleFromGroupResponse
from ..models.get_associated_role_response import GetAssociatedRoleResponse
from ..models.greengrass_groups_role_request import GreengrassGroupsRoleRequest, GreengrassGroupsRoleRequestDict
from ..server.server import Server


class Role:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = RoleWithRawResponse(client, server, auth)

    def associate_role_to_group(
        self,
        group_id: str,
        *,
        body: GreengrassGroupsRoleRequest | GreengrassGroupsRoleRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AssociateRoleToGroupResponse:
        """Associates a role with a group. Your Greengrass core will use the role to access AWS cloud services. The
        role's permissions should allow Greengrass core Lambda functions to perform actions against the cloud.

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
            self._with_raw_response.associate_role_to_group(group_id, body=body, request_options=request_options)
        )

    def disassociate_role_from_group(
        self, group_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> DisassociateRoleFromGroupResponse:
        """Disassociates the role from a group.

        Args:
            group_id: The ID of the Greengrass group.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(self._with_raw_response.disassociate_role_from_group(group_id, request_options=request_options))

    def get_associated_role(
        self, group_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetAssociatedRoleResponse:
        """Retrieves the role associated with a particular group.

        Args:
            group_id: The ID of the Greengrass group.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(self._with_raw_response.get_associated_role(group_id, request_options=request_options))

    @property
    def with_raw_response(self) -> RoleWithRawResponse:
        return self._with_raw_response


class AsyncRole:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncRoleWithRawResponse(client, server, auth)

    async def associate_role_to_group(
        self,
        group_id: str,
        *,
        body: GreengrassGroupsRoleRequest | GreengrassGroupsRoleRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AssociateRoleToGroupResponse:
        """Associates a role with a group. Your Greengrass core will use the role to access AWS cloud services. The
        role's permissions should allow Greengrass core Lambda functions to perform actions against the cloud.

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
            await self._with_raw_response.associate_role_to_group(group_id, body=body, request_options=request_options)
        )

    async def disassociate_role_from_group(
        self, group_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DisassociateRoleFromGroupResponse:
        """Disassociates the role from a group.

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
            await self._with_raw_response.disassociate_role_from_group(group_id, request_options=request_options)
        )

    async def get_associated_role(
        self, group_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetAssociatedRoleResponse:
        """Retrieves the role associated with a particular group.

        Args:
            group_id: The ID of the Greengrass group.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(await self._with_raw_response.get_associated_role(group_id, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncRoleWithRawResponse:
        return self._with_raw_response


class RoleWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def associate_role_to_group(
        self,
        group_id: str,
        *,
        body: GreengrassGroupsRoleRequest | GreengrassGroupsRoleRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[AssociateRoleToGroupResponse, AssociateRoleToGroupErrorBody]:
        """Associates a role with a group. Your Greengrass core will use the role to access AWS cloud services. The
        role's permissions should allow Greengrass core Lambda functions to perform actions against the cloud.

        Args:
            group_id: The ID of the Greengrass group.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/greengrass/groups/{GroupId}/role"),
            path_params=[param[str]("GroupId", group_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GreengrassGroupsRoleRequest | GreengrassGroupsRoleRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[AssociateRoleToGroupResponse],
            error_mapper=associate_role_to_group_error_mapper,
            request_options=request_options,
        )

    def disassociate_role_from_group(
        self, group_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DisassociateRoleFromGroupResponse, DisassociateRoleFromGroupErrorBody]:
        """Disassociates the role from a group.

        Args:
            group_id: The ID of the Greengrass group.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/greengrass/groups/{GroupId}/role"),
            path_params=[param[str]("GroupId", group_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DisassociateRoleFromGroupResponse],
            error_mapper=disassociate_role_from_group_error_mapper,
            request_options=request_options,
        )

    def get_associated_role(
        self, group_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetAssociatedRoleResponse, GetAssociatedRoleErrorBody]:
        """Retrieves the role associated with a particular group.

        Args:
            group_id: The ID of the Greengrass group.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/greengrass/groups/{GroupId}/role"),
            path_params=[param[str]("GroupId", group_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetAssociatedRoleResponse],
            error_mapper=get_associated_role_error_mapper,
            request_options=request_options,
        )


class AsyncRoleWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def associate_role_to_group(
        self,
        group_id: str,
        *,
        body: GreengrassGroupsRoleRequest | GreengrassGroupsRoleRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AssociateRoleToGroupResponse, AssociateRoleToGroupErrorBody]:
        """Associates a role with a group. Your Greengrass core will use the role to access AWS cloud services. The
        role's permissions should allow Greengrass core Lambda functions to perform actions against the cloud.

        Args:
            group_id: The ID of the Greengrass group.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/greengrass/groups/{GroupId}/role"),
            path_params=[param[str]("GroupId", group_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GreengrassGroupsRoleRequest | GreengrassGroupsRoleRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[AssociateRoleToGroupResponse],
            error_mapper=associate_role_to_group_error_mapper,
            request_options=request_options,
        )

    async def disassociate_role_from_group(
        self, group_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DisassociateRoleFromGroupResponse, DisassociateRoleFromGroupErrorBody]:
        """Disassociates the role from a group.

        Args:
            group_id: The ID of the Greengrass group.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/greengrass/groups/{GroupId}/role"),
            path_params=[param[str]("GroupId", group_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DisassociateRoleFromGroupResponse],
            error_mapper=disassociate_role_from_group_error_mapper,
            request_options=request_options,
        )

    async def get_associated_role(
        self, group_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetAssociatedRoleResponse, GetAssociatedRoleErrorBody]:
        """Retrieves the role associated with a particular group.

        Args:
            group_id: The ID of the Greengrass group.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/greengrass/groups/{GroupId}/role"),
            path_params=[param[str]("GroupId", group_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetAssociatedRoleResponse],
            error_mapper=get_associated_role_error_mapper,
            request_options=request_options,
        )
