from __future__ import annotations

from typing import Any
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
from ..errors.get_bulk_deployment_status_error import (
    GetBulkDeploymentStatusErrorBody,
    get_bulk_deployment_status_error_mapper,
)
from ..errors.get_deployment_status_error import GetDeploymentStatusErrorBody, get_deployment_status_error_mapper
from ..errors.get_thing_runtime_configuration_error import (
    GetThingRuntimeConfigurationErrorBody,
    get_thing_runtime_configuration_error_mapper,
)
from ..errors.list_bulk_deployment_detailed_reports_error import (
    ListBulkDeploymentDetailedReportsErrorBody,
    list_bulk_deployment_detailed_reports_error_mapper,
)
from ..errors.reset_deployments_error import ResetDeploymentsErrorBody, reset_deployments_error_mapper
from ..errors.stop_bulk_deployment_error import StopBulkDeploymentErrorBody, stop_bulk_deployment_error_mapper
from ..errors.update_thing_runtime_configuration_error import (
    UpdateThingRuntimeConfigurationErrorBody,
    update_thing_runtime_configuration_error_mapper,
)
from ..models.get_bulk_deployment_status_response import GetBulkDeploymentStatusResponse
from ..models.get_deployment_status_response import GetDeploymentStatusResponse
from ..models.get_thing_runtime_configuration_response import GetThingRuntimeConfigurationResponse
from ..models.greengrass_groups_deployments_reset_request import (
    GreengrassGroupsDeploymentsResetRequest,
    GreengrassGroupsDeploymentsResetRequestDict,
)
from ..models.greengrass_things_runtimeconfig_request import (
    GreengrassThingsRuntimeconfigRequest,
    GreengrassThingsRuntimeconfigRequestDict,
)
from ..models.list_bulk_deployment_detailed_reports_response import ListBulkDeploymentDetailedReportsResponse
from ..models.reset_deployments_response import ResetDeploymentsResponse
from ..server.server import Server


class Operations:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = OperationsWithRawResponse(client, server, auth)

    def get_bulk_deployment_status(
        self, bulk_deployment_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetBulkDeploymentStatusResponse:
        """Returns the status of a bulk deployment.

        Args:
            bulk_deployment_id: The ID of the bulk deployment.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ``error`` is ``BadRequestException | RawError``."""
        return unwrap(
            self._with_raw_response.get_bulk_deployment_status(bulk_deployment_id, request_options=request_options)
        )

    def get_deployment_status(
        self, deployment_id: str, group_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetDeploymentStatusResponse:
        """Returns the status of a deployment.

        Args:
            deployment_id: The ID of the deployment.
            group_id: The ID of the Greengrass group.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ``error`` is ``BadRequestException | RawError``."""
        return unwrap(
            self._with_raw_response.get_deployment_status(deployment_id, group_id, request_options=request_options)
        )

    def get_thing_runtime_configuration(
        self, thing_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetThingRuntimeConfigurationResponse:
        """Get the runtime configuration of a thing.

        Args:
            thing_name: The thing name.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(
            self._with_raw_response.get_thing_runtime_configuration(thing_name, request_options=request_options)
        )

    def list_bulk_deployment_detailed_reports(
        self,
        bulk_deployment_id: str,
        *,
        max_results: str | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListBulkDeploymentDetailedReportsResponse:
        """Gets a paginated list of the deployments that have been started in a bulk deployment operation, and their
        current deployment status.

        Args:
            bulk_deployment_id: The ID of the bulk deployment.
            max_results: The maximum number of results to be returned per request.
            next_token: The token for the next set of results, or ''null'' if there are no additional results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ``error`` is ``BadRequestException | RawError``."""
        return unwrap(
            self._with_raw_response.list_bulk_deployment_detailed_reports(
                bulk_deployment_id, max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    def reset_deployments(
        self,
        group_id: str,
        *,
        x_amzn_client_token: str | None = None,
        body: GreengrassGroupsDeploymentsResetRequest | GreengrassGroupsDeploymentsResetRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ResetDeploymentsResponse:
        """Resets a group's deployments.

        Args:
            group_id: The ID of the Greengrass group.
            x_amzn_client_token: A client token used to correlate requests and responses.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ``error`` is ``BadRequestException | RawError``."""
        return unwrap(
            self._with_raw_response.reset_deployments(
                group_id, x_amzn_client_token=x_amzn_client_token, body=body, request_options=request_options
            ),
        )

    def stop_bulk_deployment(
        self, bulk_deployment_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Stops the execution of a bulk deployment. This action returns a status of ''Stopping'' until the deployment
        is stopped. You cannot start a new bulk deployment while a previous deployment is in the ''Stopping'' state.
        This action doesn't rollback completed deployments or cancel pending deployments.

        Args:
            bulk_deployment_id: The ID of the bulk deployment.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ``error`` is ``BadRequestException | RawError``."""
        return unwrap(self._with_raw_response.stop_bulk_deployment(bulk_deployment_id, request_options=request_options))

    def update_thing_runtime_configuration(
        self,
        thing_name: str,
        *,
        body: GreengrassThingsRuntimeconfigRequest | GreengrassThingsRuntimeconfigRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates the runtime configuration of a thing.

        Args:
            thing_name: The thing name.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(
            self._with_raw_response.update_thing_runtime_configuration(
                thing_name, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> OperationsWithRawResponse:
        return self._with_raw_response


class AsyncOperations:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncOperationsWithRawResponse(client, server, auth)

    async def get_bulk_deployment_status(
        self, bulk_deployment_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetBulkDeploymentStatusResponse:
        """Returns the status of a bulk deployment.

        Args:
            bulk_deployment_id: The ID of the bulk deployment.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ``error`` is ``BadRequestException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_bulk_deployment_status(
                bulk_deployment_id, request_options=request_options
            ),
        )

    async def get_deployment_status(
        self, deployment_id: str, group_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetDeploymentStatusResponse:
        """Returns the status of a deployment.

        Args:
            deployment_id: The ID of the deployment.
            group_id: The ID of the Greengrass group.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ``error`` is ``BadRequestException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_deployment_status(
                deployment_id, group_id, request_options=request_options
            ),
        )

    async def get_thing_runtime_configuration(
        self, thing_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetThingRuntimeConfigurationResponse:
        """Get the runtime configuration of a thing.

        Args:
            thing_name: The thing name.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_thing_runtime_configuration(thing_name, request_options=request_options)
        )

    async def list_bulk_deployment_detailed_reports(
        self,
        bulk_deployment_id: str,
        *,
        max_results: str | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListBulkDeploymentDetailedReportsResponse:
        """Gets a paginated list of the deployments that have been started in a bulk deployment operation, and their
        current deployment status.

        Args:
            bulk_deployment_id: The ID of the bulk deployment.
            max_results: The maximum number of results to be returned per request.
            next_token: The token for the next set of results, or ''null'' if there are no additional results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ``error`` is ``BadRequestException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_bulk_deployment_detailed_reports(
                bulk_deployment_id, max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    async def reset_deployments(
        self,
        group_id: str,
        *,
        x_amzn_client_token: str | None = None,
        body: GreengrassGroupsDeploymentsResetRequest | GreengrassGroupsDeploymentsResetRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ResetDeploymentsResponse:
        """Resets a group's deployments.

        Args:
            group_id: The ID of the Greengrass group.
            x_amzn_client_token: A client token used to correlate requests and responses.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ``error`` is ``BadRequestException | RawError``."""
        return unwrap(
            await self._with_raw_response.reset_deployments(
                group_id, x_amzn_client_token=x_amzn_client_token, body=body, request_options=request_options
            ),
        )

    async def stop_bulk_deployment(
        self, bulk_deployment_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Stops the execution of a bulk deployment. This action returns a status of ''Stopping'' until the deployment
        is stopped. You cannot start a new bulk deployment while a previous deployment is in the ''Stopping'' state.
        This action doesn't rollback completed deployments or cancel pending deployments.

        Args:
            bulk_deployment_id: The ID of the bulk deployment.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ``error`` is ``BadRequestException | RawError``."""
        return unwrap(
            await self._with_raw_response.stop_bulk_deployment(bulk_deployment_id, request_options=request_options)
        )

    async def update_thing_runtime_configuration(
        self,
        thing_name: str,
        *,
        body: GreengrassThingsRuntimeconfigRequest | GreengrassThingsRuntimeconfigRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates the runtime configuration of a thing.

        Args:
            thing_name: The thing name.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(
            await self._with_raw_response.update_thing_runtime_configuration(
                thing_name, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncOperationsWithRawResponse:
        return self._with_raw_response


class OperationsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_bulk_deployment_status(
        self, bulk_deployment_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetBulkDeploymentStatusResponse, GetBulkDeploymentStatusErrorBody]:
        """Returns the status of a bulk deployment.

        Args:
            bulk_deployment_id: The ID of the bulk deployment.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/greengrass/bulk/deployments/{BulkDeploymentId}/status"),
            path_params=[param[str]("BulkDeploymentId", bulk_deployment_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetBulkDeploymentStatusResponse],
            error_mapper=get_bulk_deployment_status_error_mapper,
            request_options=request_options,
        )

    def get_deployment_status(
        self, deployment_id: str, group_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetDeploymentStatusResponse, GetDeploymentStatusErrorBody]:
        """Returns the status of a deployment.

        Args:
            deployment_id: The ID of the deployment.
            group_id: The ID of the Greengrass group.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/greengrass/groups/{GroupId}/deployments/{DeploymentId}/status"),
            path_params=[param[str]("DeploymentId", deployment_id), param[str]("GroupId", group_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetDeploymentStatusResponse],
            error_mapper=get_deployment_status_error_mapper,
            request_options=request_options,
        )

    def get_thing_runtime_configuration(
        self, thing_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetThingRuntimeConfigurationResponse, GetThingRuntimeConfigurationErrorBody]:
        """Get the runtime configuration of a thing.

        Args:
            thing_name: The thing name.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/greengrass/things/{ThingName}/runtimeconfig"),
            path_params=[param[str]("ThingName", thing_name)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetThingRuntimeConfigurationResponse],
            error_mapper=get_thing_runtime_configuration_error_mapper,
            request_options=request_options,
        )

    def list_bulk_deployment_detailed_reports(
        self,
        bulk_deployment_id: str,
        *,
        max_results: str | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListBulkDeploymentDetailedReportsResponse, ListBulkDeploymentDetailedReportsErrorBody]:
        """Gets a paginated list of the deployments that have been started in a bulk deployment operation, and their
        current deployment status.

        Args:
            bulk_deployment_id: The ID of the bulk deployment.
            max_results: The maximum number of results to be returned per request.
            next_token: The token for the next set of results, or ''null'' if there are no additional results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/greengrass/bulk/deployments/{BulkDeploymentId}/detailed-reports"),
            path_params=[param[str]("BulkDeploymentId", bulk_deployment_id)],
            query_params=[param[str | None]("MaxResults", max_results), param[str | None]("NextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListBulkDeploymentDetailedReportsResponse],
            error_mapper=list_bulk_deployment_detailed_reports_error_mapper,
            request_options=request_options,
        )

    def reset_deployments(
        self,
        group_id: str,
        *,
        x_amzn_client_token: str | None = None,
        body: GreengrassGroupsDeploymentsResetRequest | GreengrassGroupsDeploymentsResetRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ResetDeploymentsResponse, ResetDeploymentsErrorBody]:
        """Resets a group's deployments.

        Args:
            group_id: The ID of the Greengrass group.
            x_amzn_client_token: A client token used to correlate requests and responses.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/greengrass/groups/{GroupId}/deployments/$reset"),
            path_params=[param[str]("GroupId", group_id)],
            headers=[
                param[str | None]("X-Amzn-Client-Token", x_amzn_client_token),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[
                GreengrassGroupsDeploymentsResetRequest | GreengrassGroupsDeploymentsResetRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ResetDeploymentsResponse],
            error_mapper=reset_deployments_error_mapper,
            request_options=request_options,
        )

    def stop_bulk_deployment(
        self, bulk_deployment_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], StopBulkDeploymentErrorBody]:
        """Stops the execution of a bulk deployment. This action returns a status of ''Stopping'' until the deployment
        is stopped. You cannot start a new bulk deployment while a previous deployment is in the ''Stopping'' state.
        This action doesn't rollback completed deployments or cancel pending deployments.

        Args:
            bulk_deployment_id: The ID of the bulk deployment.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/greengrass/bulk/deployments/{BulkDeploymentId}/$stop"),
            path_params=[param[str]("BulkDeploymentId", bulk_deployment_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=stop_bulk_deployment_error_mapper,
            request_options=request_options,
        )

    def update_thing_runtime_configuration(
        self,
        thing_name: str,
        *,
        body: GreengrassThingsRuntimeconfigRequest | GreengrassThingsRuntimeconfigRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateThingRuntimeConfigurationErrorBody]:
        """Updates the runtime configuration of a thing.

        Args:
            thing_name: The thing name.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/greengrass/things/{ThingName}/runtimeconfig"),
            path_params=[param[str]("ThingName", thing_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GreengrassThingsRuntimeconfigRequest | GreengrassThingsRuntimeconfigRequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=update_thing_runtime_configuration_error_mapper,
            request_options=request_options,
        )


class AsyncOperationsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_bulk_deployment_status(
        self, bulk_deployment_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetBulkDeploymentStatusResponse, GetBulkDeploymentStatusErrorBody]:
        """Returns the status of a bulk deployment.

        Args:
            bulk_deployment_id: The ID of the bulk deployment.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/greengrass/bulk/deployments/{BulkDeploymentId}/status"),
            path_params=[param[str]("BulkDeploymentId", bulk_deployment_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetBulkDeploymentStatusResponse],
            error_mapper=get_bulk_deployment_status_error_mapper,
            request_options=request_options,
        )

    async def get_deployment_status(
        self, deployment_id: str, group_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetDeploymentStatusResponse, GetDeploymentStatusErrorBody]:
        """Returns the status of a deployment.

        Args:
            deployment_id: The ID of the deployment.
            group_id: The ID of the Greengrass group.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/greengrass/groups/{GroupId}/deployments/{DeploymentId}/status"),
            path_params=[param[str]("DeploymentId", deployment_id), param[str]("GroupId", group_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetDeploymentStatusResponse],
            error_mapper=get_deployment_status_error_mapper,
            request_options=request_options,
        )

    async def get_thing_runtime_configuration(
        self, thing_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetThingRuntimeConfigurationResponse, GetThingRuntimeConfigurationErrorBody]:
        """Get the runtime configuration of a thing.

        Args:
            thing_name: The thing name.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/greengrass/things/{ThingName}/runtimeconfig"),
            path_params=[param[str]("ThingName", thing_name)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetThingRuntimeConfigurationResponse],
            error_mapper=get_thing_runtime_configuration_error_mapper,
            request_options=request_options,
        )

    async def list_bulk_deployment_detailed_reports(
        self,
        bulk_deployment_id: str,
        *,
        max_results: str | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListBulkDeploymentDetailedReportsResponse, ListBulkDeploymentDetailedReportsErrorBody]:
        """Gets a paginated list of the deployments that have been started in a bulk deployment operation, and their
        current deployment status.

        Args:
            bulk_deployment_id: The ID of the bulk deployment.
            max_results: The maximum number of results to be returned per request.
            next_token: The token for the next set of results, or ''null'' if there are no additional results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/greengrass/bulk/deployments/{BulkDeploymentId}/detailed-reports"),
            path_params=[param[str]("BulkDeploymentId", bulk_deployment_id)],
            query_params=[param[str | None]("MaxResults", max_results), param[str | None]("NextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListBulkDeploymentDetailedReportsResponse],
            error_mapper=list_bulk_deployment_detailed_reports_error_mapper,
            request_options=request_options,
        )

    async def reset_deployments(
        self,
        group_id: str,
        *,
        x_amzn_client_token: str | None = None,
        body: GreengrassGroupsDeploymentsResetRequest | GreengrassGroupsDeploymentsResetRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ResetDeploymentsResponse, ResetDeploymentsErrorBody]:
        """Resets a group's deployments.

        Args:
            group_id: The ID of the Greengrass group.
            x_amzn_client_token: A client token used to correlate requests and responses.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/greengrass/groups/{GroupId}/deployments/$reset"),
            path_params=[param[str]("GroupId", group_id)],
            headers=[
                param[str | None]("X-Amzn-Client-Token", x_amzn_client_token),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[
                GreengrassGroupsDeploymentsResetRequest | GreengrassGroupsDeploymentsResetRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ResetDeploymentsResponse],
            error_mapper=reset_deployments_error_mapper,
            request_options=request_options,
        )

    async def stop_bulk_deployment(
        self, bulk_deployment_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], StopBulkDeploymentErrorBody]:
        """Stops the execution of a bulk deployment. This action returns a status of ''Stopping'' until the deployment
        is stopped. You cannot start a new bulk deployment while a previous deployment is in the ''Stopping'' state.
        This action doesn't rollback completed deployments or cancel pending deployments.

        Args:
            bulk_deployment_id: The ID of the bulk deployment.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/greengrass/bulk/deployments/{BulkDeploymentId}/$stop"),
            path_params=[param[str]("BulkDeploymentId", bulk_deployment_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=stop_bulk_deployment_error_mapper,
            request_options=request_options,
        )

    async def update_thing_runtime_configuration(
        self,
        thing_name: str,
        *,
        body: GreengrassThingsRuntimeconfigRequest | GreengrassThingsRuntimeconfigRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateThingRuntimeConfigurationErrorBody]:
        """Updates the runtime configuration of a thing.

        Args:
            thing_name: The thing name.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/greengrass/things/{ThingName}/runtimeconfig"),
            path_params=[param[str]("ThingName", thing_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GreengrassThingsRuntimeconfigRequest | GreengrassThingsRuntimeconfigRequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=update_thing_runtime_configuration_error_mapper,
            request_options=request_options,
        )
