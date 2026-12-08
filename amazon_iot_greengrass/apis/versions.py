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
from ..errors.create_connector_definition_version_error import (
    CreateConnectorDefinitionVersionErrorBody,
    create_connector_definition_version_error_mapper,
)
from ..errors.create_core_definition_version_error import (
    CreateCoreDefinitionVersionErrorBody,
    create_core_definition_version_error_mapper,
)
from ..errors.create_device_definition_version_error import (
    CreateDeviceDefinitionVersionErrorBody,
    create_device_definition_version_error_mapper,
)
from ..errors.create_function_definition_version_error import (
    CreateFunctionDefinitionVersionErrorBody,
    create_function_definition_version_error_mapper,
)
from ..errors.create_group_version_error import CreateGroupVersionErrorBody, create_group_version_error_mapper
from ..errors.create_logger_definition_version_error import (
    CreateLoggerDefinitionVersionErrorBody,
    create_logger_definition_version_error_mapper,
)
from ..errors.create_resource_definition_version_error import (
    CreateResourceDefinitionVersionErrorBody,
    create_resource_definition_version_error_mapper,
)
from ..errors.create_subscription_definition_version_error import (
    CreateSubscriptionDefinitionVersionErrorBody,
    create_subscription_definition_version_error_mapper,
)
from ..errors.get_connector_definition_version_error import (
    GetConnectorDefinitionVersionErrorBody,
    get_connector_definition_version_error_mapper,
)
from ..errors.get_core_definition_version_error import (
    GetCoreDefinitionVersionErrorBody,
    get_core_definition_version_error_mapper,
)
from ..errors.get_device_definition_version_error import (
    GetDeviceDefinitionVersionErrorBody,
    get_device_definition_version_error_mapper,
)
from ..errors.get_function_definition_version_error import (
    GetFunctionDefinitionVersionErrorBody,
    get_function_definition_version_error_mapper,
)
from ..errors.get_group_version_error import GetGroupVersionErrorBody, get_group_version_error_mapper
from ..errors.get_logger_definition_version_error import (
    GetLoggerDefinitionVersionErrorBody,
    get_logger_definition_version_error_mapper,
)
from ..errors.get_resource_definition_version_error import (
    GetResourceDefinitionVersionErrorBody,
    get_resource_definition_version_error_mapper,
)
from ..errors.get_subscription_definition_version_error import (
    GetSubscriptionDefinitionVersionErrorBody,
    get_subscription_definition_version_error_mapper,
)
from ..errors.list_component_versions2_error import (
    ListComponentVersions2ErrorBody,
    list_component_versions2_error_mapper,
)
from ..errors.list_connector_definition_versions_error import (
    ListConnectorDefinitionVersionsErrorBody,
    list_connector_definition_versions_error_mapper,
)
from ..errors.list_core_definition_versions_error import (
    ListCoreDefinitionVersionsErrorBody,
    list_core_definition_versions_error_mapper,
)
from ..errors.list_device_definition_versions_error import (
    ListDeviceDefinitionVersionsErrorBody,
    list_device_definition_versions_error_mapper,
)
from ..errors.list_function_definition_versions_error import (
    ListFunctionDefinitionVersionsErrorBody,
    list_function_definition_versions_error_mapper,
)
from ..errors.list_group_versions_error import ListGroupVersionsErrorBody, list_group_versions_error_mapper
from ..errors.list_logger_definition_versions_error import (
    ListLoggerDefinitionVersionsErrorBody,
    list_logger_definition_versions_error_mapper,
)
from ..errors.list_resource_definition_versions_error import (
    ListResourceDefinitionVersionsErrorBody,
    list_resource_definition_versions_error_mapper,
)
from ..errors.list_subscription_definition_versions_error import (
    ListSubscriptionDefinitionVersionsErrorBody,
    list_subscription_definition_versions_error_mapper,
)
from ..models.connector_definition_version import ConnectorDefinitionVersion, ConnectorDefinitionVersionDict
from ..models.core_definition_version import CoreDefinitionVersion, CoreDefinitionVersionDict
from ..models.create_connector_definition_version_response import CreateConnectorDefinitionVersionResponse
from ..models.create_core_definition_version_response import CreateCoreDefinitionVersionResponse
from ..models.create_device_definition_version_response import CreateDeviceDefinitionVersionResponse
from ..models.create_function_definition_version_response import CreateFunctionDefinitionVersionResponse
from ..models.create_group_version_response import CreateGroupVersionResponse
from ..models.create_logger_definition_version_response import CreateLoggerDefinitionVersionResponse
from ..models.create_resource_definition_version_response import CreateResourceDefinitionVersionResponse
from ..models.create_subscription_definition_version_response import CreateSubscriptionDefinitionVersionResponse
from ..models.device_definition_version import DeviceDefinitionVersion, DeviceDefinitionVersionDict
from ..models.function_definition_version import FunctionDefinitionVersion, FunctionDefinitionVersionDict
from ..models.get_connector_definition_version_response import GetConnectorDefinitionVersionResponse
from ..models.get_core_definition_version_response import GetCoreDefinitionVersionResponse
from ..models.get_device_definition_version_response import GetDeviceDefinitionVersionResponse
from ..models.get_function_definition_version_response import GetFunctionDefinitionVersionResponse
from ..models.get_group_version_response import GetGroupVersionResponse
from ..models.get_logger_definition_version_response import GetLoggerDefinitionVersionResponse
from ..models.get_resource_definition_version_response import GetResourceDefinitionVersionResponse
from ..models.get_subscription_definition_version_response import GetSubscriptionDefinitionVersionResponse
from ..models.group_version import GroupVersion, GroupVersionDict
from ..models.list_component_versions_response import ListComponentVersionsResponse
from ..models.list_connector_definition_versions_response import ListConnectorDefinitionVersionsResponse
from ..models.list_core_definition_versions_response import ListCoreDefinitionVersionsResponse
from ..models.list_device_definition_versions_response import ListDeviceDefinitionVersionsResponse
from ..models.list_function_definition_versions_response import ListFunctionDefinitionVersionsResponse
from ..models.list_group_versions_response import ListGroupVersionsResponse
from ..models.list_logger_definition_versions_response import ListLoggerDefinitionVersionsResponse
from ..models.list_resource_definition_versions_response import ListResourceDefinitionVersionsResponse
from ..models.list_subscription_definition_versions_response import ListSubscriptionDefinitionVersionsResponse
from ..models.logger_definition_version import LoggerDefinitionVersion, LoggerDefinitionVersionDict
from ..models.resource_definition_version import ResourceDefinitionVersion, ResourceDefinitionVersionDict
from ..models.subscription_definition_version import SubscriptionDefinitionVersion, SubscriptionDefinitionVersionDict
from ..server.server import Server


class Versions:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = VersionsWithRawResponse(client, server, auth)

    def create_connector_definition_version(
        self,
        connector_definition_id: str,
        *,
        x_amzn_client_token: str | None = None,
        body: ConnectorDefinitionVersion | ConnectorDefinitionVersionDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateConnectorDefinitionVersionResponse:
        """Creates a version of a connector definition which has already been defined.

        Args:
            connector_definition_id: The ID of the connector definition.
            x_amzn_client_token: A client token used to correlate requests and responses.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ``error`` is ``BadRequestException | RawError``."""
        return unwrap(
            self._with_raw_response.create_connector_definition_version(
                connector_definition_id,
                x_amzn_client_token=x_amzn_client_token,
                body=body,
                request_options=request_options,
            ),
        )

    def create_core_definition_version(
        self,
        core_definition_id: str,
        *,
        x_amzn_client_token: str | None = None,
        body: CoreDefinitionVersion | CoreDefinitionVersionDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateCoreDefinitionVersionResponse:
        """Creates a version of a core definition that has already been defined. Greengrass groups must each contain
        exactly one Greengrass core.

        Args:
            core_definition_id: The ID of the core definition.
            x_amzn_client_token: A client token used to correlate requests and responses.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ``error`` is ``BadRequestException | RawError``."""
        return unwrap(
            self._with_raw_response.create_core_definition_version(
                core_definition_id, x_amzn_client_token=x_amzn_client_token, body=body, request_options=request_options
            ),
        )

    def create_device_definition_version(
        self,
        device_definition_id: str,
        *,
        x_amzn_client_token: str | None = None,
        body: DeviceDefinitionVersion | DeviceDefinitionVersionDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateDeviceDefinitionVersionResponse:
        """Creates a version of a device definition that has already been defined.

        Args:
            device_definition_id: The ID of the device definition.
            x_amzn_client_token: A client token used to correlate requests and responses.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ``error`` is ``BadRequestException | RawError``."""
        return unwrap(
            self._with_raw_response.create_device_definition_version(
                device_definition_id,
                x_amzn_client_token=x_amzn_client_token,
                body=body,
                request_options=request_options,
            ),
        )

    def create_function_definition_version(
        self,
        function_definition_id: str,
        *,
        x_amzn_client_token: str | None = None,
        body: FunctionDefinitionVersion | FunctionDefinitionVersionDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateFunctionDefinitionVersionResponse:
        """Creates a version of a Lambda function definition that has already been defined.

        Args:
            function_definition_id: The ID of the Lambda function definition.
            x_amzn_client_token: A client token used to correlate requests and responses.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ``error`` is ``BadRequestException | RawError``."""
        return unwrap(
            self._with_raw_response.create_function_definition_version(
                function_definition_id,
                x_amzn_client_token=x_amzn_client_token,
                body=body,
                request_options=request_options,
            ),
        )

    def create_group_version(
        self,
        group_id: str,
        *,
        x_amzn_client_token: str | None = None,
        body: GroupVersion | GroupVersionDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateGroupVersionResponse:
        """Creates a version of a group which has already been defined.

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
            self._with_raw_response.create_group_version(
                group_id, x_amzn_client_token=x_amzn_client_token, body=body, request_options=request_options
            ),
        )

    def create_logger_definition_version(
        self,
        logger_definition_id: str,
        *,
        x_amzn_client_token: str | None = None,
        body: LoggerDefinitionVersion | LoggerDefinitionVersionDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateLoggerDefinitionVersionResponse:
        """Creates a version of a logger definition that has already been defined.

        Args:
            logger_definition_id: The ID of the logger definition.
            x_amzn_client_token: A client token used to correlate requests and responses.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ``error`` is ``BadRequestException | RawError``."""
        return unwrap(
            self._with_raw_response.create_logger_definition_version(
                logger_definition_id,
                x_amzn_client_token=x_amzn_client_token,
                body=body,
                request_options=request_options,
            ),
        )

    def create_resource_definition_version(
        self,
        resource_definition_id: str,
        *,
        x_amzn_client_token: str | None = None,
        body: ResourceDefinitionVersion | ResourceDefinitionVersionDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateResourceDefinitionVersionResponse:
        """Creates a version of a resource definition that has already been defined.

        Args:
            resource_definition_id: The ID of the resource definition.
            x_amzn_client_token: A client token used to correlate requests and responses.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ``error`` is ``BadRequestException | RawError``."""
        return unwrap(
            self._with_raw_response.create_resource_definition_version(
                resource_definition_id,
                x_amzn_client_token=x_amzn_client_token,
                body=body,
                request_options=request_options,
            ),
        )

    def create_subscription_definition_version(
        self,
        subscription_definition_id: str,
        *,
        x_amzn_client_token: str | None = None,
        body: SubscriptionDefinitionVersion | SubscriptionDefinitionVersionDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateSubscriptionDefinitionVersionResponse:
        """Creates a version of a subscription definition which has already been defined.

        Args:
            subscription_definition_id: The ID of the subscription definition.
            x_amzn_client_token: A client token used to correlate requests and responses.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ``error`` is ``BadRequestException | RawError``."""
        return unwrap(
            self._with_raw_response.create_subscription_definition_version(
                subscription_definition_id,
                x_amzn_client_token=x_amzn_client_token,
                body=body,
                request_options=request_options,
            ),
        )

    def get_connector_definition_version(
        self,
        connector_definition_id: str,
        connector_definition_version_id: str,
        *,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetConnectorDefinitionVersionResponse:
        """Retrieves information about a connector definition version, including the connectors that the version
        contains. Connectors are prebuilt modules that interact with local infrastructure, device protocols, AWS, and
        other cloud services.

        Args:
            connector_definition_id: The ID of the connector definition.
            connector_definition_version_id: The ID of the connector definition version. This value maps to the
                ''Version'' property of the corresponding ''VersionInformation'' object, which is returned by
                ''ListConnectorDefinitionVersions'' requests. If the version is the last one that was associated with a
                connector definition, the value also maps to the ''LatestVersion'' property of the corresponding
                ''DefinitionInformation'' object.
            next_token: The token for the next set of results, or ''null'' if there are no additional results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ``error`` is ``BadRequestException | RawError``."""
        return unwrap(
            self._with_raw_response.get_connector_definition_version(
                connector_definition_id,
                connector_definition_version_id,
                next_token=next_token,
                request_options=request_options,
            ),
        )

    def get_core_definition_version(
        self,
        core_definition_id: str,
        core_definition_version_id: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetCoreDefinitionVersionResponse:
        """Retrieves information about a core definition version.

        Args:
            core_definition_id: The ID of the core definition.
            core_definition_version_id: The ID of the core definition version. This value maps to the ''Version''
                property of the corresponding ''VersionInformation'' object, which is returned by
                ''ListCoreDefinitionVersions'' requests. If the version is the last one that was associated with a core
                definition, the value also maps to the ''LatestVersion'' property of the corresponding
                ''DefinitionInformation'' object.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ``error`` is ``BadRequestException | RawError``."""
        return unwrap(
            self._with_raw_response.get_core_definition_version(
                core_definition_id, core_definition_version_id, request_options=request_options
            ),
        )

    def get_device_definition_version(
        self,
        device_definition_id: str,
        device_definition_version_id: str,
        *,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetDeviceDefinitionVersionResponse:
        """Retrieves information about a device definition version.

        Args:
            device_definition_id: The ID of the device definition.
            device_definition_version_id: The ID of the device definition version. This value maps to the ''Version''
                property of the corresponding ''VersionInformation'' object, which is returned by
                ''ListDeviceDefinitionVersions'' requests. If the version is the last one that was associated with a
                device definition, the value also maps to the ''LatestVersion'' property of the corresponding
                ''DefinitionInformation'' object.
            next_token: The token for the next set of results, or ''null'' if there are no additional results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ``error`` is ``BadRequestException | RawError``."""
        return unwrap(
            self._with_raw_response.get_device_definition_version(
                device_definition_id,
                device_definition_version_id,
                next_token=next_token,
                request_options=request_options,
            ),
        )

    def get_function_definition_version(
        self,
        function_definition_id: str,
        function_definition_version_id: str,
        *,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetFunctionDefinitionVersionResponse:
        """Retrieves information about a Lambda function definition version, including which Lambda functions are
        included in the version and their configurations.

        Args:
            function_definition_id: The ID of the Lambda function definition.
            function_definition_version_id: The ID of the function definition version. This value maps to the
                ''Version'' property of the corresponding ''VersionInformation'' object, which is returned by
                ''ListFunctionDefinitionVersions'' requests. If the version is the last one that was associated with a
                function definition, the value also maps to the ''LatestVersion'' property of the corresponding
                ''DefinitionInformation'' object.
            next_token: The token for the next set of results, or ''null'' if there are no additional results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ``error`` is ``BadRequestException | RawError``."""
        return unwrap(
            self._with_raw_response.get_function_definition_version(
                function_definition_id,
                function_definition_version_id,
                next_token=next_token,
                request_options=request_options,
            ),
        )

    def get_group_version(
        self, group_id: str, group_version_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetGroupVersionResponse:
        """Retrieves information about a group version.

        Args:
            group_id: The ID of the Greengrass group.
            group_version_id: The ID of the group version. This value maps to the ''Version'' property of the
                corresponding ''VersionInformation'' object, which is returned by ''ListGroupVersions'' requests. If the
                version is the last one that was associated with a group, the value also maps to the ''LatestVersion''
                property of the corresponding ''GroupInformation'' object.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ``error`` is ``BadRequestException | RawError``."""
        return unwrap(
            self._with_raw_response.get_group_version(group_id, group_version_id, request_options=request_options)
        )

    def get_logger_definition_version(
        self,
        logger_definition_id: str,
        logger_definition_version_id: str,
        *,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetLoggerDefinitionVersionResponse:
        """Retrieves information about a logger definition version.

        Args:
            logger_definition_id: The ID of the logger definition.
            logger_definition_version_id: The ID of the logger definition version. This value maps to the ''Version''
                property of the corresponding ''VersionInformation'' object, which is returned by
                ''ListLoggerDefinitionVersions'' requests. If the version is the last one that was associated with a
                logger definition, the value also maps to the ''LatestVersion'' property of the corresponding
                ''DefinitionInformation'' object.
            next_token: The token for the next set of results, or ''null'' if there are no additional results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ``error`` is ``BadRequestException | RawError``."""
        return unwrap(
            self._with_raw_response.get_logger_definition_version(
                logger_definition_id,
                logger_definition_version_id,
                next_token=next_token,
                request_options=request_options,
            ),
        )

    def get_resource_definition_version(
        self,
        resource_definition_id: str,
        resource_definition_version_id: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetResourceDefinitionVersionResponse:
        """Retrieves information about a resource definition version, including which resources are included in the
        version.

        Args:
            resource_definition_id: The ID of the resource definition.
            resource_definition_version_id: The ID of the resource definition version. This value maps to the
                ''Version'' property of the corresponding ''VersionInformation'' object, which is returned by
                ''ListResourceDefinitionVersions'' requests. If the version is the last one that was associated with a
                resource definition, the value also maps to the ''LatestVersion'' property of the corresponding
                ''DefinitionInformation'' object.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ``error`` is ``BadRequestException | RawError``."""
        return unwrap(
            self._with_raw_response.get_resource_definition_version(
                resource_definition_id, resource_definition_version_id, request_options=request_options
            ),
        )

    def get_subscription_definition_version(
        self,
        subscription_definition_id: str,
        subscription_definition_version_id: str,
        *,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetSubscriptionDefinitionVersionResponse:
        """Retrieves information about a subscription definition version.

        Args:
            subscription_definition_id: The ID of the subscription definition.
            subscription_definition_version_id: The ID of the subscription definition version. This value maps to the
                ''Version'' property of the corresponding ''VersionInformation'' object, which is returned by
                ''ListSubscriptionDefinitionVersions'' requests. If the version is the last one that was associated with
                a subscription definition, the value also maps to the ''LatestVersion'' property of the corresponding
                ''DefinitionInformation'' object.
            next_token: The token for the next set of results, or ''null'' if there are no additional results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ``error`` is ``BadRequestException | RawError``."""
        return unwrap(
            self._with_raw_response.get_subscription_definition_version(
                subscription_definition_id,
                subscription_definition_version_id,
                next_token=next_token,
                request_options=request_options,
            ),
        )

    def list_component_versions2(
        self,
        arn: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListComponentVersionsResponse:
        """Retrieves a paginated list of all versions for a component. Greater versions are listed first.

        Args:
            arn: The ARN of the component.
            max_results: The maximum number of results to be returned per paginated request.
            next_token: The token to be used for the next set of paginated results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.list_component_versions2(
                arn, max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    def list_connector_definition_versions(
        self,
        connector_definition_id: str,
        *,
        max_results: str | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListConnectorDefinitionVersionsResponse:
        """Lists the versions of a connector definition, which are containers for connectors. Connectors run on the
        Greengrass core and contain built-in integration with local infrastructure, device protocols, AWS, and other
        cloud services.

        Args:
            connector_definition_id: The ID of the connector definition.
            max_results: The maximum number of results to be returned per request.
            next_token: The token for the next set of results, or ''null'' if there are no additional results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ``error`` is ``BadRequestException | RawError``."""
        return unwrap(
            self._with_raw_response.list_connector_definition_versions(
                connector_definition_id, max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    def list_core_definition_versions(
        self,
        core_definition_id: str,
        *,
        max_results: str | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListCoreDefinitionVersionsResponse:
        """Lists the versions of a core definition.

        Args:
            core_definition_id: The ID of the core definition.
            max_results: The maximum number of results to be returned per request.
            next_token: The token for the next set of results, or ''null'' if there are no additional results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ``error`` is ``BadRequestException | RawError``."""
        return unwrap(
            self._with_raw_response.list_core_definition_versions(
                core_definition_id, max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    def list_device_definition_versions(
        self,
        device_definition_id: str,
        *,
        max_results: str | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListDeviceDefinitionVersionsResponse:
        """Lists the versions of a device definition.

        Args:
            device_definition_id: The ID of the device definition.
            max_results: The maximum number of results to be returned per request.
            next_token: The token for the next set of results, or ''null'' if there are no additional results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ``error`` is ``BadRequestException | RawError``."""
        return unwrap(
            self._with_raw_response.list_device_definition_versions(
                device_definition_id, max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    def list_function_definition_versions(
        self,
        function_definition_id: str,
        *,
        max_results: str | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListFunctionDefinitionVersionsResponse:
        """Lists the versions of a Lambda function definition.

        Args:
            function_definition_id: The ID of the Lambda function definition.
            max_results: The maximum number of results to be returned per request.
            next_token: The token for the next set of results, or ''null'' if there are no additional results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ``error`` is ``BadRequestException | RawError``."""
        return unwrap(
            self._with_raw_response.list_function_definition_versions(
                function_definition_id, max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    def list_group_versions(
        self,
        group_id: str,
        *,
        max_results: str | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListGroupVersionsResponse:
        """Lists the versions of a group.

        Args:
            group_id: The ID of the Greengrass group.
            max_results: The maximum number of results to be returned per request.
            next_token: The token for the next set of results, or ''null'' if there are no additional results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ``error`` is ``BadRequestException | RawError``."""
        return unwrap(
            self._with_raw_response.list_group_versions(
                group_id, max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    def list_logger_definition_versions(
        self,
        logger_definition_id: str,
        *,
        max_results: str | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListLoggerDefinitionVersionsResponse:
        """Lists the versions of a logger definition.

        Args:
            logger_definition_id: The ID of the logger definition.
            max_results: The maximum number of results to be returned per request.
            next_token: The token for the next set of results, or ''null'' if there are no additional results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ``error`` is ``BadRequestException | RawError``."""
        return unwrap(
            self._with_raw_response.list_logger_definition_versions(
                logger_definition_id, max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    def list_resource_definition_versions(
        self,
        resource_definition_id: str,
        *,
        max_results: str | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListResourceDefinitionVersionsResponse:
        """Lists the versions of a resource definition.

        Args:
            resource_definition_id: The ID of the resource definition.
            max_results: The maximum number of results to be returned per request.
            next_token: The token for the next set of results, or ''null'' if there are no additional results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ``error`` is ``BadRequestException | RawError``."""
        return unwrap(
            self._with_raw_response.list_resource_definition_versions(
                resource_definition_id, max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    def list_subscription_definition_versions(
        self,
        subscription_definition_id: str,
        *,
        max_results: str | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListSubscriptionDefinitionVersionsResponse:
        """Lists the versions of a subscription definition.

        Args:
            subscription_definition_id: The ID of the subscription definition.
            max_results: The maximum number of results to be returned per request.
            next_token: The token for the next set of results, or ''null'' if there are no additional results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ``error`` is ``BadRequestException | RawError``."""
        return unwrap(
            self._with_raw_response.list_subscription_definition_versions(
                subscription_definition_id,
                max_results=max_results,
                next_token=next_token,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> VersionsWithRawResponse:
        return self._with_raw_response


class AsyncVersions:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncVersionsWithRawResponse(client, server, auth)

    async def create_connector_definition_version(
        self,
        connector_definition_id: str,
        *,
        x_amzn_client_token: str | None = None,
        body: ConnectorDefinitionVersion | ConnectorDefinitionVersionDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateConnectorDefinitionVersionResponse:
        """Creates a version of a connector definition which has already been defined.

        Args:
            connector_definition_id: The ID of the connector definition.
            x_amzn_client_token: A client token used to correlate requests and responses.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ``error`` is ``BadRequestException | RawError``."""
        return unwrap(
            await self._with_raw_response.create_connector_definition_version(
                connector_definition_id,
                x_amzn_client_token=x_amzn_client_token,
                body=body,
                request_options=request_options,
            ),
        )

    async def create_core_definition_version(
        self,
        core_definition_id: str,
        *,
        x_amzn_client_token: str | None = None,
        body: CoreDefinitionVersion | CoreDefinitionVersionDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateCoreDefinitionVersionResponse:
        """Creates a version of a core definition that has already been defined. Greengrass groups must each contain
        exactly one Greengrass core.

        Args:
            core_definition_id: The ID of the core definition.
            x_amzn_client_token: A client token used to correlate requests and responses.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ``error`` is ``BadRequestException | RawError``."""
        return unwrap(
            await self._with_raw_response.create_core_definition_version(
                core_definition_id, x_amzn_client_token=x_amzn_client_token, body=body, request_options=request_options
            ),
        )

    async def create_device_definition_version(
        self,
        device_definition_id: str,
        *,
        x_amzn_client_token: str | None = None,
        body: DeviceDefinitionVersion | DeviceDefinitionVersionDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateDeviceDefinitionVersionResponse:
        """Creates a version of a device definition that has already been defined.

        Args:
            device_definition_id: The ID of the device definition.
            x_amzn_client_token: A client token used to correlate requests and responses.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ``error`` is ``BadRequestException | RawError``."""
        return unwrap(
            await self._with_raw_response.create_device_definition_version(
                device_definition_id,
                x_amzn_client_token=x_amzn_client_token,
                body=body,
                request_options=request_options,
            ),
        )

    async def create_function_definition_version(
        self,
        function_definition_id: str,
        *,
        x_amzn_client_token: str | None = None,
        body: FunctionDefinitionVersion | FunctionDefinitionVersionDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateFunctionDefinitionVersionResponse:
        """Creates a version of a Lambda function definition that has already been defined.

        Args:
            function_definition_id: The ID of the Lambda function definition.
            x_amzn_client_token: A client token used to correlate requests and responses.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ``error`` is ``BadRequestException | RawError``."""
        return unwrap(
            await self._with_raw_response.create_function_definition_version(
                function_definition_id,
                x_amzn_client_token=x_amzn_client_token,
                body=body,
                request_options=request_options,
            ),
        )

    async def create_group_version(
        self,
        group_id: str,
        *,
        x_amzn_client_token: str | None = None,
        body: GroupVersion | GroupVersionDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateGroupVersionResponse:
        """Creates a version of a group which has already been defined.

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
            await self._with_raw_response.create_group_version(
                group_id, x_amzn_client_token=x_amzn_client_token, body=body, request_options=request_options
            ),
        )

    async def create_logger_definition_version(
        self,
        logger_definition_id: str,
        *,
        x_amzn_client_token: str | None = None,
        body: LoggerDefinitionVersion | LoggerDefinitionVersionDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateLoggerDefinitionVersionResponse:
        """Creates a version of a logger definition that has already been defined.

        Args:
            logger_definition_id: The ID of the logger definition.
            x_amzn_client_token: A client token used to correlate requests and responses.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ``error`` is ``BadRequestException | RawError``."""
        return unwrap(
            await self._with_raw_response.create_logger_definition_version(
                logger_definition_id,
                x_amzn_client_token=x_amzn_client_token,
                body=body,
                request_options=request_options,
            ),
        )

    async def create_resource_definition_version(
        self,
        resource_definition_id: str,
        *,
        x_amzn_client_token: str | None = None,
        body: ResourceDefinitionVersion | ResourceDefinitionVersionDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateResourceDefinitionVersionResponse:
        """Creates a version of a resource definition that has already been defined.

        Args:
            resource_definition_id: The ID of the resource definition.
            x_amzn_client_token: A client token used to correlate requests and responses.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ``error`` is ``BadRequestException | RawError``."""
        return unwrap(
            await self._with_raw_response.create_resource_definition_version(
                resource_definition_id,
                x_amzn_client_token=x_amzn_client_token,
                body=body,
                request_options=request_options,
            ),
        )

    async def create_subscription_definition_version(
        self,
        subscription_definition_id: str,
        *,
        x_amzn_client_token: str | None = None,
        body: SubscriptionDefinitionVersion | SubscriptionDefinitionVersionDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateSubscriptionDefinitionVersionResponse:
        """Creates a version of a subscription definition which has already been defined.

        Args:
            subscription_definition_id: The ID of the subscription definition.
            x_amzn_client_token: A client token used to correlate requests and responses.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ``error`` is ``BadRequestException | RawError``."""
        return unwrap(
            await self._with_raw_response.create_subscription_definition_version(
                subscription_definition_id,
                x_amzn_client_token=x_amzn_client_token,
                body=body,
                request_options=request_options,
            ),
        )

    async def get_connector_definition_version(
        self,
        connector_definition_id: str,
        connector_definition_version_id: str,
        *,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetConnectorDefinitionVersionResponse:
        """Retrieves information about a connector definition version, including the connectors that the version
        contains. Connectors are prebuilt modules that interact with local infrastructure, device protocols, AWS, and
        other cloud services.

        Args:
            connector_definition_id: The ID of the connector definition.
            connector_definition_version_id: The ID of the connector definition version. This value maps to the
                ''Version'' property of the corresponding ''VersionInformation'' object, which is returned by
                ''ListConnectorDefinitionVersions'' requests. If the version is the last one that was associated with a
                connector definition, the value also maps to the ''LatestVersion'' property of the corresponding
                ''DefinitionInformation'' object.
            next_token: The token for the next set of results, or ''null'' if there are no additional results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ``error`` is ``BadRequestException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_connector_definition_version(
                connector_definition_id,
                connector_definition_version_id,
                next_token=next_token,
                request_options=request_options,
            ),
        )

    async def get_core_definition_version(
        self,
        core_definition_id: str,
        core_definition_version_id: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetCoreDefinitionVersionResponse:
        """Retrieves information about a core definition version.

        Args:
            core_definition_id: The ID of the core definition.
            core_definition_version_id: The ID of the core definition version. This value maps to the ''Version''
                property of the corresponding ''VersionInformation'' object, which is returned by
                ''ListCoreDefinitionVersions'' requests. If the version is the last one that was associated with a core
                definition, the value also maps to the ''LatestVersion'' property of the corresponding
                ''DefinitionInformation'' object.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ``error`` is ``BadRequestException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_core_definition_version(
                core_definition_id, core_definition_version_id, request_options=request_options
            ),
        )

    async def get_device_definition_version(
        self,
        device_definition_id: str,
        device_definition_version_id: str,
        *,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetDeviceDefinitionVersionResponse:
        """Retrieves information about a device definition version.

        Args:
            device_definition_id: The ID of the device definition.
            device_definition_version_id: The ID of the device definition version. This value maps to the ''Version''
                property of the corresponding ''VersionInformation'' object, which is returned by
                ''ListDeviceDefinitionVersions'' requests. If the version is the last one that was associated with a
                device definition, the value also maps to the ''LatestVersion'' property of the corresponding
                ''DefinitionInformation'' object.
            next_token: The token for the next set of results, or ''null'' if there are no additional results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ``error`` is ``BadRequestException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_device_definition_version(
                device_definition_id,
                device_definition_version_id,
                next_token=next_token,
                request_options=request_options,
            ),
        )

    async def get_function_definition_version(
        self,
        function_definition_id: str,
        function_definition_version_id: str,
        *,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetFunctionDefinitionVersionResponse:
        """Retrieves information about a Lambda function definition version, including which Lambda functions are
        included in the version and their configurations.

        Args:
            function_definition_id: The ID of the Lambda function definition.
            function_definition_version_id: The ID of the function definition version. This value maps to the
                ''Version'' property of the corresponding ''VersionInformation'' object, which is returned by
                ''ListFunctionDefinitionVersions'' requests. If the version is the last one that was associated with a
                function definition, the value also maps to the ''LatestVersion'' property of the corresponding
                ''DefinitionInformation'' object.
            next_token: The token for the next set of results, or ''null'' if there are no additional results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ``error`` is ``BadRequestException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_function_definition_version(
                function_definition_id,
                function_definition_version_id,
                next_token=next_token,
                request_options=request_options,
            ),
        )

    async def get_group_version(
        self, group_id: str, group_version_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetGroupVersionResponse:
        """Retrieves information about a group version.

        Args:
            group_id: The ID of the Greengrass group.
            group_version_id: The ID of the group version. This value maps to the ''Version'' property of the
                corresponding ''VersionInformation'' object, which is returned by ''ListGroupVersions'' requests. If the
                version is the last one that was associated with a group, the value also maps to the ''LatestVersion''
                property of the corresponding ''GroupInformation'' object.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ``error`` is ``BadRequestException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_group_version(group_id, group_version_id, request_options=request_options)
        )

    async def get_logger_definition_version(
        self,
        logger_definition_id: str,
        logger_definition_version_id: str,
        *,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetLoggerDefinitionVersionResponse:
        """Retrieves information about a logger definition version.

        Args:
            logger_definition_id: The ID of the logger definition.
            logger_definition_version_id: The ID of the logger definition version. This value maps to the ''Version''
                property of the corresponding ''VersionInformation'' object, which is returned by
                ''ListLoggerDefinitionVersions'' requests. If the version is the last one that was associated with a
                logger definition, the value also maps to the ''LatestVersion'' property of the corresponding
                ''DefinitionInformation'' object.
            next_token: The token for the next set of results, or ''null'' if there are no additional results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ``error`` is ``BadRequestException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_logger_definition_version(
                logger_definition_id,
                logger_definition_version_id,
                next_token=next_token,
                request_options=request_options,
            ),
        )

    async def get_resource_definition_version(
        self,
        resource_definition_id: str,
        resource_definition_version_id: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetResourceDefinitionVersionResponse:
        """Retrieves information about a resource definition version, including which resources are included in the
        version.

        Args:
            resource_definition_id: The ID of the resource definition.
            resource_definition_version_id: The ID of the resource definition version. This value maps to the
                ''Version'' property of the corresponding ''VersionInformation'' object, which is returned by
                ''ListResourceDefinitionVersions'' requests. If the version is the last one that was associated with a
                resource definition, the value also maps to the ''LatestVersion'' property of the corresponding
                ''DefinitionInformation'' object.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ``error`` is ``BadRequestException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_resource_definition_version(
                resource_definition_id, resource_definition_version_id, request_options=request_options
            ),
        )

    async def get_subscription_definition_version(
        self,
        subscription_definition_id: str,
        subscription_definition_version_id: str,
        *,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetSubscriptionDefinitionVersionResponse:
        """Retrieves information about a subscription definition version.

        Args:
            subscription_definition_id: The ID of the subscription definition.
            subscription_definition_version_id: The ID of the subscription definition version. This value maps to the
                ''Version'' property of the corresponding ''VersionInformation'' object, which is returned by
                ''ListSubscriptionDefinitionVersions'' requests. If the version is the last one that was associated with
                a subscription definition, the value also maps to the ''LatestVersion'' property of the corresponding
                ''DefinitionInformation'' object.
            next_token: The token for the next set of results, or ''null'' if there are no additional results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ``error`` is ``BadRequestException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_subscription_definition_version(
                subscription_definition_id,
                subscription_definition_version_id,
                next_token=next_token,
                request_options=request_options,
            ),
        )

    async def list_component_versions2(
        self,
        arn: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListComponentVersionsResponse:
        """Retrieves a paginated list of all versions for a component. Greater versions are listed first.

        Args:
            arn: The ARN of the component.
            max_results: The maximum number of results to be returned per paginated request.
            next_token: The token to be used for the next set of paginated results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_component_versions2(
                arn, max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    async def list_connector_definition_versions(
        self,
        connector_definition_id: str,
        *,
        max_results: str | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListConnectorDefinitionVersionsResponse:
        """Lists the versions of a connector definition, which are containers for connectors. Connectors run on the
        Greengrass core and contain built-in integration with local infrastructure, device protocols, AWS, and other
        cloud services.

        Args:
            connector_definition_id: The ID of the connector definition.
            max_results: The maximum number of results to be returned per request.
            next_token: The token for the next set of results, or ''null'' if there are no additional results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ``error`` is ``BadRequestException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_connector_definition_versions(
                connector_definition_id, max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    async def list_core_definition_versions(
        self,
        core_definition_id: str,
        *,
        max_results: str | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListCoreDefinitionVersionsResponse:
        """Lists the versions of a core definition.

        Args:
            core_definition_id: The ID of the core definition.
            max_results: The maximum number of results to be returned per request.
            next_token: The token for the next set of results, or ''null'' if there are no additional results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ``error`` is ``BadRequestException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_core_definition_versions(
                core_definition_id, max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    async def list_device_definition_versions(
        self,
        device_definition_id: str,
        *,
        max_results: str | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListDeviceDefinitionVersionsResponse:
        """Lists the versions of a device definition.

        Args:
            device_definition_id: The ID of the device definition.
            max_results: The maximum number of results to be returned per request.
            next_token: The token for the next set of results, or ''null'' if there are no additional results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ``error`` is ``BadRequestException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_device_definition_versions(
                device_definition_id, max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    async def list_function_definition_versions(
        self,
        function_definition_id: str,
        *,
        max_results: str | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListFunctionDefinitionVersionsResponse:
        """Lists the versions of a Lambda function definition.

        Args:
            function_definition_id: The ID of the Lambda function definition.
            max_results: The maximum number of results to be returned per request.
            next_token: The token for the next set of results, or ''null'' if there are no additional results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ``error`` is ``BadRequestException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_function_definition_versions(
                function_definition_id, max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    async def list_group_versions(
        self,
        group_id: str,
        *,
        max_results: str | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListGroupVersionsResponse:
        """Lists the versions of a group.

        Args:
            group_id: The ID of the Greengrass group.
            max_results: The maximum number of results to be returned per request.
            next_token: The token for the next set of results, or ''null'' if there are no additional results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ``error`` is ``BadRequestException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_group_versions(
                group_id, max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    async def list_logger_definition_versions(
        self,
        logger_definition_id: str,
        *,
        max_results: str | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListLoggerDefinitionVersionsResponse:
        """Lists the versions of a logger definition.

        Args:
            logger_definition_id: The ID of the logger definition.
            max_results: The maximum number of results to be returned per request.
            next_token: The token for the next set of results, or ''null'' if there are no additional results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ``error`` is ``BadRequestException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_logger_definition_versions(
                logger_definition_id, max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    async def list_resource_definition_versions(
        self,
        resource_definition_id: str,
        *,
        max_results: str | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListResourceDefinitionVersionsResponse:
        """Lists the versions of a resource definition.

        Args:
            resource_definition_id: The ID of the resource definition.
            max_results: The maximum number of results to be returned per request.
            next_token: The token for the next set of results, or ''null'' if there are no additional results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ``error`` is ``BadRequestException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_resource_definition_versions(
                resource_definition_id, max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    async def list_subscription_definition_versions(
        self,
        subscription_definition_id: str,
        *,
        max_results: str | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListSubscriptionDefinitionVersionsResponse:
        """Lists the versions of a subscription definition.

        Args:
            subscription_definition_id: The ID of the subscription definition.
            max_results: The maximum number of results to be returned per request.
            next_token: The token for the next set of results, or ''null'' if there are no additional results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ``error`` is ``BadRequestException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_subscription_definition_versions(
                subscription_definition_id,
                max_results=max_results,
                next_token=next_token,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> AsyncVersionsWithRawResponse:
        return self._with_raw_response


class VersionsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_connector_definition_version(
        self,
        connector_definition_id: str,
        *,
        x_amzn_client_token: str | None = None,
        body: ConnectorDefinitionVersion | ConnectorDefinitionVersionDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateConnectorDefinitionVersionResponse, CreateConnectorDefinitionVersionErrorBody]:
        """Creates a version of a connector definition which has already been defined.

        Args:
            connector_definition_id: The ID of the connector definition.
            x_amzn_client_token: A client token used to correlate requests and responses.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/greengrass/definition/connectors/{ConnectorDefinitionId}/versions"),
            path_params=[param[str]("ConnectorDefinitionId", connector_definition_id)],
            headers=[
                param[str | None]("X-Amzn-Client-Token", x_amzn_client_token),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[ConnectorDefinitionVersion | ConnectorDefinitionVersionDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateConnectorDefinitionVersionResponse],
            error_mapper=create_connector_definition_version_error_mapper,
            request_options=request_options,
        )

    def create_core_definition_version(
        self,
        core_definition_id: str,
        *,
        x_amzn_client_token: str | None = None,
        body: CoreDefinitionVersion | CoreDefinitionVersionDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateCoreDefinitionVersionResponse, CreateCoreDefinitionVersionErrorBody]:
        """Creates a version of a core definition that has already been defined. Greengrass groups must each contain
        exactly one Greengrass core.

        Args:
            core_definition_id: The ID of the core definition.
            x_amzn_client_token: A client token used to correlate requests and responses.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/greengrass/definition/cores/{CoreDefinitionId}/versions"),
            path_params=[param[str]("CoreDefinitionId", core_definition_id)],
            headers=[
                param[str | None]("X-Amzn-Client-Token", x_amzn_client_token),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[CoreDefinitionVersion | CoreDefinitionVersionDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateCoreDefinitionVersionResponse],
            error_mapper=create_core_definition_version_error_mapper,
            request_options=request_options,
        )

    def create_device_definition_version(
        self,
        device_definition_id: str,
        *,
        x_amzn_client_token: str | None = None,
        body: DeviceDefinitionVersion | DeviceDefinitionVersionDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateDeviceDefinitionVersionResponse, CreateDeviceDefinitionVersionErrorBody]:
        """Creates a version of a device definition that has already been defined.

        Args:
            device_definition_id: The ID of the device definition.
            x_amzn_client_token: A client token used to correlate requests and responses.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/greengrass/definition/devices/{DeviceDefinitionId}/versions"),
            path_params=[param[str]("DeviceDefinitionId", device_definition_id)],
            headers=[
                param[str | None]("X-Amzn-Client-Token", x_amzn_client_token),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[DeviceDefinitionVersion | DeviceDefinitionVersionDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateDeviceDefinitionVersionResponse],
            error_mapper=create_device_definition_version_error_mapper,
            request_options=request_options,
        )

    def create_function_definition_version(
        self,
        function_definition_id: str,
        *,
        x_amzn_client_token: str | None = None,
        body: FunctionDefinitionVersion | FunctionDefinitionVersionDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateFunctionDefinitionVersionResponse, CreateFunctionDefinitionVersionErrorBody]:
        """Creates a version of a Lambda function definition that has already been defined.

        Args:
            function_definition_id: The ID of the Lambda function definition.
            x_amzn_client_token: A client token used to correlate requests and responses.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/greengrass/definition/functions/{FunctionDefinitionId}/versions"),
            path_params=[param[str]("FunctionDefinitionId", function_definition_id)],
            headers=[
                param[str | None]("X-Amzn-Client-Token", x_amzn_client_token),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[FunctionDefinitionVersion | FunctionDefinitionVersionDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateFunctionDefinitionVersionResponse],
            error_mapper=create_function_definition_version_error_mapper,
            request_options=request_options,
        )

    def create_group_version(
        self,
        group_id: str,
        *,
        x_amzn_client_token: str | None = None,
        body: GroupVersion | GroupVersionDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateGroupVersionResponse, CreateGroupVersionErrorBody]:
        """Creates a version of a group which has already been defined.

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
            url_template=self._server.default("/greengrass/groups/{GroupId}/versions"),
            path_params=[param[str]("GroupId", group_id)],
            headers=[
                param[str | None]("X-Amzn-Client-Token", x_amzn_client_token),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[GroupVersion | GroupVersionDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateGroupVersionResponse],
            error_mapper=create_group_version_error_mapper,
            request_options=request_options,
        )

    def create_logger_definition_version(
        self,
        logger_definition_id: str,
        *,
        x_amzn_client_token: str | None = None,
        body: LoggerDefinitionVersion | LoggerDefinitionVersionDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateLoggerDefinitionVersionResponse, CreateLoggerDefinitionVersionErrorBody]:
        """Creates a version of a logger definition that has already been defined.

        Args:
            logger_definition_id: The ID of the logger definition.
            x_amzn_client_token: A client token used to correlate requests and responses.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/greengrass/definition/loggers/{LoggerDefinitionId}/versions"),
            path_params=[param[str]("LoggerDefinitionId", logger_definition_id)],
            headers=[
                param[str | None]("X-Amzn-Client-Token", x_amzn_client_token),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[LoggerDefinitionVersion | LoggerDefinitionVersionDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateLoggerDefinitionVersionResponse],
            error_mapper=create_logger_definition_version_error_mapper,
            request_options=request_options,
        )

    def create_resource_definition_version(
        self,
        resource_definition_id: str,
        *,
        x_amzn_client_token: str | None = None,
        body: ResourceDefinitionVersion | ResourceDefinitionVersionDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateResourceDefinitionVersionResponse, CreateResourceDefinitionVersionErrorBody]:
        """Creates a version of a resource definition that has already been defined.

        Args:
            resource_definition_id: The ID of the resource definition.
            x_amzn_client_token: A client token used to correlate requests and responses.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/greengrass/definition/resources/{ResourceDefinitionId}/versions"),
            path_params=[param[str]("ResourceDefinitionId", resource_definition_id)],
            headers=[
                param[str | None]("X-Amzn-Client-Token", x_amzn_client_token),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[ResourceDefinitionVersion | ResourceDefinitionVersionDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateResourceDefinitionVersionResponse],
            error_mapper=create_resource_definition_version_error_mapper,
            request_options=request_options,
        )

    def create_subscription_definition_version(
        self,
        subscription_definition_id: str,
        *,
        x_amzn_client_token: str | None = None,
        body: SubscriptionDefinitionVersion | SubscriptionDefinitionVersionDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateSubscriptionDefinitionVersionResponse, CreateSubscriptionDefinitionVersionErrorBody]:
        """Creates a version of a subscription definition which has already been defined.

        Args:
            subscription_definition_id: The ID of the subscription definition.
            x_amzn_client_token: A client token used to correlate requests and responses.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default(
                "/greengrass/definition/subscriptions/{SubscriptionDefinitionId}/versions"
            ),
            path_params=[param[str]("SubscriptionDefinitionId", subscription_definition_id)],
            headers=[
                param[str | None]("X-Amzn-Client-Token", x_amzn_client_token),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[SubscriptionDefinitionVersion | SubscriptionDefinitionVersionDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateSubscriptionDefinitionVersionResponse],
            error_mapper=create_subscription_definition_version_error_mapper,
            request_options=request_options,
        )

    def get_connector_definition_version(
        self,
        connector_definition_id: str,
        connector_definition_version_id: str,
        *,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetConnectorDefinitionVersionResponse, GetConnectorDefinitionVersionErrorBody]:
        """Retrieves information about a connector definition version, including the connectors that the version
        contains. Connectors are prebuilt modules that interact with local infrastructure, device protocols, AWS, and
        other cloud services.

        Args:
            connector_definition_id: The ID of the connector definition.
            connector_definition_version_id: The ID of the connector definition version. This value maps to the
                ''Version'' property of the corresponding ''VersionInformation'' object, which is returned by
                ''ListConnectorDefinitionVersions'' requests. If the version is the last one that was associated with a
                connector definition, the value also maps to the ''LatestVersion'' property of the corresponding
                ''DefinitionInformation'' object.
            next_token: The token for the next set of results, or ''null'' if there are no additional results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/greengrass/definition/connectors/{ConnectorDefinitionId}/versions/{ConnectorDefinitionVersionId}"
            ),
            path_params=[
                param[str]("ConnectorDefinitionId", connector_definition_id),
                param[str]("ConnectorDefinitionVersionId", connector_definition_version_id),
            ],
            query_params=[param[str | None]("NextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetConnectorDefinitionVersionResponse],
            error_mapper=get_connector_definition_version_error_mapper,
            request_options=request_options,
        )

    def get_core_definition_version(
        self,
        core_definition_id: str,
        core_definition_version_id: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetCoreDefinitionVersionResponse, GetCoreDefinitionVersionErrorBody]:
        """Retrieves information about a core definition version.

        Args:
            core_definition_id: The ID of the core definition.
            core_definition_version_id: The ID of the core definition version. This value maps to the ''Version''
                property of the corresponding ''VersionInformation'' object, which is returned by
                ''ListCoreDefinitionVersions'' requests. If the version is the last one that was associated with a core
                definition, the value also maps to the ''LatestVersion'' property of the corresponding
                ''DefinitionInformation'' object.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/greengrass/definition/cores/{CoreDefinitionId}/versions/{CoreDefinitionVersionId}"
            ),
            path_params=[
                param[str]("CoreDefinitionId", core_definition_id),
                param[str]("CoreDefinitionVersionId", core_definition_version_id),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetCoreDefinitionVersionResponse],
            error_mapper=get_core_definition_version_error_mapper,
            request_options=request_options,
        )

    def get_device_definition_version(
        self,
        device_definition_id: str,
        device_definition_version_id: str,
        *,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetDeviceDefinitionVersionResponse, GetDeviceDefinitionVersionErrorBody]:
        """Retrieves information about a device definition version.

        Args:
            device_definition_id: The ID of the device definition.
            device_definition_version_id: The ID of the device definition version. This value maps to the ''Version''
                property of the corresponding ''VersionInformation'' object, which is returned by
                ''ListDeviceDefinitionVersions'' requests. If the version is the last one that was associated with a
                device definition, the value also maps to the ''LatestVersion'' property of the corresponding
                ''DefinitionInformation'' object.
            next_token: The token for the next set of results, or ''null'' if there are no additional results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/greengrass/definition/devices/{DeviceDefinitionId}/versions/{DeviceDefinitionVersionId}"
            ),
            path_params=[
                param[str]("DeviceDefinitionId", device_definition_id),
                param[str]("DeviceDefinitionVersionId", device_definition_version_id),
            ],
            query_params=[param[str | None]("NextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetDeviceDefinitionVersionResponse],
            error_mapper=get_device_definition_version_error_mapper,
            request_options=request_options,
        )

    def get_function_definition_version(
        self,
        function_definition_id: str,
        function_definition_version_id: str,
        *,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetFunctionDefinitionVersionResponse, GetFunctionDefinitionVersionErrorBody]:
        """Retrieves information about a Lambda function definition version, including which Lambda functions are
        included in the version and their configurations.

        Args:
            function_definition_id: The ID of the Lambda function definition.
            function_definition_version_id: The ID of the function definition version. This value maps to the
                ''Version'' property of the corresponding ''VersionInformation'' object, which is returned by
                ''ListFunctionDefinitionVersions'' requests. If the version is the last one that was associated with a
                function definition, the value also maps to the ''LatestVersion'' property of the corresponding
                ''DefinitionInformation'' object.
            next_token: The token for the next set of results, or ''null'' if there are no additional results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/greengrass/definition/functions/{FunctionDefinitionId}/versions/{FunctionDefinitionVersionId}"
            ),
            path_params=[
                param[str]("FunctionDefinitionId", function_definition_id),
                param[str]("FunctionDefinitionVersionId", function_definition_version_id),
            ],
            query_params=[param[str | None]("NextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetFunctionDefinitionVersionResponse],
            error_mapper=get_function_definition_version_error_mapper,
            request_options=request_options,
        )

    def get_group_version(
        self, group_id: str, group_version_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetGroupVersionResponse, GetGroupVersionErrorBody]:
        """Retrieves information about a group version.

        Args:
            group_id: The ID of the Greengrass group.
            group_version_id: The ID of the group version. This value maps to the ''Version'' property of the
                corresponding ''VersionInformation'' object, which is returned by ''ListGroupVersions'' requests. If the
                version is the last one that was associated with a group, the value also maps to the ''LatestVersion''
                property of the corresponding ''GroupInformation'' object.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/greengrass/groups/{GroupId}/versions/{GroupVersionId}"),
            path_params=[param[str]("GroupId", group_id), param[str]("GroupVersionId", group_version_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetGroupVersionResponse],
            error_mapper=get_group_version_error_mapper,
            request_options=request_options,
        )

    def get_logger_definition_version(
        self,
        logger_definition_id: str,
        logger_definition_version_id: str,
        *,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetLoggerDefinitionVersionResponse, GetLoggerDefinitionVersionErrorBody]:
        """Retrieves information about a logger definition version.

        Args:
            logger_definition_id: The ID of the logger definition.
            logger_definition_version_id: The ID of the logger definition version. This value maps to the ''Version''
                property of the corresponding ''VersionInformation'' object, which is returned by
                ''ListLoggerDefinitionVersions'' requests. If the version is the last one that was associated with a
                logger definition, the value also maps to the ''LatestVersion'' property of the corresponding
                ''DefinitionInformation'' object.
            next_token: The token for the next set of results, or ''null'' if there are no additional results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/greengrass/definition/loggers/{LoggerDefinitionId}/versions/{LoggerDefinitionVersionId}"
            ),
            path_params=[
                param[str]("LoggerDefinitionId", logger_definition_id),
                param[str]("LoggerDefinitionVersionId", logger_definition_version_id),
            ],
            query_params=[param[str | None]("NextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetLoggerDefinitionVersionResponse],
            error_mapper=get_logger_definition_version_error_mapper,
            request_options=request_options,
        )

    def get_resource_definition_version(
        self,
        resource_definition_id: str,
        resource_definition_version_id: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetResourceDefinitionVersionResponse, GetResourceDefinitionVersionErrorBody]:
        """Retrieves information about a resource definition version, including which resources are included in the
        version.

        Args:
            resource_definition_id: The ID of the resource definition.
            resource_definition_version_id: The ID of the resource definition version. This value maps to the
                ''Version'' property of the corresponding ''VersionInformation'' object, which is returned by
                ''ListResourceDefinitionVersions'' requests. If the version is the last one that was associated with a
                resource definition, the value also maps to the ''LatestVersion'' property of the corresponding
                ''DefinitionInformation'' object.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/greengrass/definition/resources/{ResourceDefinitionId}/versions/{ResourceDefinitionVersionId}"
            ),
            path_params=[
                param[str]("ResourceDefinitionId", resource_definition_id),
                param[str]("ResourceDefinitionVersionId", resource_definition_version_id),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetResourceDefinitionVersionResponse],
            error_mapper=get_resource_definition_version_error_mapper,
            request_options=request_options,
        )

    def get_subscription_definition_version(
        self,
        subscription_definition_id: str,
        subscription_definition_version_id: str,
        *,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetSubscriptionDefinitionVersionResponse, GetSubscriptionDefinitionVersionErrorBody]:
        """Retrieves information about a subscription definition version.

        Args:
            subscription_definition_id: The ID of the subscription definition.
            subscription_definition_version_id: The ID of the subscription definition version. This value maps to the
                ''Version'' property of the corresponding ''VersionInformation'' object, which is returned by
                ''ListSubscriptionDefinitionVersions'' requests. If the version is the last one that was associated with
                a subscription definition, the value also maps to the ''LatestVersion'' property of the corresponding
                ''DefinitionInformation'' object.
            next_token: The token for the next set of results, or ''null'' if there are no additional results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/greengrass/definition/subscriptions/{SubscriptionDefinitionId}/versions/{SubscriptionDefinitionVersionId}",
            ),
            path_params=[
                param[str]("SubscriptionDefinitionId", subscription_definition_id),
                param[str]("SubscriptionDefinitionVersionId", subscription_definition_version_id),
            ],
            query_params=[param[str | None]("NextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetSubscriptionDefinitionVersionResponse],
            error_mapper=get_subscription_definition_version_error_mapper,
            request_options=request_options,
        )

    def list_component_versions2(
        self,
        arn: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListComponentVersionsResponse, ListComponentVersions2ErrorBody]:
        """Retrieves a paginated list of all versions for a component. Greater versions are listed first.

        Args:
            arn: The ARN of the component.
            max_results: The maximum number of results to be returned per paginated request.
            next_token: The token to be used for the next set of paginated results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/greengrass/v2/components/{arn}/versions"),
            path_params=[param[str]("arn", arn)],
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListComponentVersionsResponse],
            error_mapper=list_component_versions2_error_mapper,
            request_options=request_options,
        )

    def list_connector_definition_versions(
        self,
        connector_definition_id: str,
        *,
        max_results: str | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListConnectorDefinitionVersionsResponse, ListConnectorDefinitionVersionsErrorBody]:
        """Lists the versions of a connector definition, which are containers for connectors. Connectors run on the
        Greengrass core and contain built-in integration with local infrastructure, device protocols, AWS, and other
        cloud services.

        Args:
            connector_definition_id: The ID of the connector definition.
            max_results: The maximum number of results to be returned per request.
            next_token: The token for the next set of results, or ''null'' if there are no additional results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/greengrass/definition/connectors/{ConnectorDefinitionId}/versions"),
            path_params=[param[str]("ConnectorDefinitionId", connector_definition_id)],
            query_params=[param[str | None]("MaxResults", max_results), param[str | None]("NextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListConnectorDefinitionVersionsResponse],
            error_mapper=list_connector_definition_versions_error_mapper,
            request_options=request_options,
        )

    def list_core_definition_versions(
        self,
        core_definition_id: str,
        *,
        max_results: str | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListCoreDefinitionVersionsResponse, ListCoreDefinitionVersionsErrorBody]:
        """Lists the versions of a core definition.

        Args:
            core_definition_id: The ID of the core definition.
            max_results: The maximum number of results to be returned per request.
            next_token: The token for the next set of results, or ''null'' if there are no additional results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/greengrass/definition/cores/{CoreDefinitionId}/versions"),
            path_params=[param[str]("CoreDefinitionId", core_definition_id)],
            query_params=[param[str | None]("MaxResults", max_results), param[str | None]("NextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListCoreDefinitionVersionsResponse],
            error_mapper=list_core_definition_versions_error_mapper,
            request_options=request_options,
        )

    def list_device_definition_versions(
        self,
        device_definition_id: str,
        *,
        max_results: str | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListDeviceDefinitionVersionsResponse, ListDeviceDefinitionVersionsErrorBody]:
        """Lists the versions of a device definition.

        Args:
            device_definition_id: The ID of the device definition.
            max_results: The maximum number of results to be returned per request.
            next_token: The token for the next set of results, or ''null'' if there are no additional results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/greengrass/definition/devices/{DeviceDefinitionId}/versions"),
            path_params=[param[str]("DeviceDefinitionId", device_definition_id)],
            query_params=[param[str | None]("MaxResults", max_results), param[str | None]("NextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListDeviceDefinitionVersionsResponse],
            error_mapper=list_device_definition_versions_error_mapper,
            request_options=request_options,
        )

    def list_function_definition_versions(
        self,
        function_definition_id: str,
        *,
        max_results: str | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListFunctionDefinitionVersionsResponse, ListFunctionDefinitionVersionsErrorBody]:
        """Lists the versions of a Lambda function definition.

        Args:
            function_definition_id: The ID of the Lambda function definition.
            max_results: The maximum number of results to be returned per request.
            next_token: The token for the next set of results, or ''null'' if there are no additional results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/greengrass/definition/functions/{FunctionDefinitionId}/versions"),
            path_params=[param[str]("FunctionDefinitionId", function_definition_id)],
            query_params=[param[str | None]("MaxResults", max_results), param[str | None]("NextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListFunctionDefinitionVersionsResponse],
            error_mapper=list_function_definition_versions_error_mapper,
            request_options=request_options,
        )

    def list_group_versions(
        self,
        group_id: str,
        *,
        max_results: str | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListGroupVersionsResponse, ListGroupVersionsErrorBody]:
        """Lists the versions of a group.

        Args:
            group_id: The ID of the Greengrass group.
            max_results: The maximum number of results to be returned per request.
            next_token: The token for the next set of results, or ''null'' if there are no additional results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/greengrass/groups/{GroupId}/versions"),
            path_params=[param[str]("GroupId", group_id)],
            query_params=[param[str | None]("MaxResults", max_results), param[str | None]("NextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListGroupVersionsResponse],
            error_mapper=list_group_versions_error_mapper,
            request_options=request_options,
        )

    def list_logger_definition_versions(
        self,
        logger_definition_id: str,
        *,
        max_results: str | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListLoggerDefinitionVersionsResponse, ListLoggerDefinitionVersionsErrorBody]:
        """Lists the versions of a logger definition.

        Args:
            logger_definition_id: The ID of the logger definition.
            max_results: The maximum number of results to be returned per request.
            next_token: The token for the next set of results, or ''null'' if there are no additional results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/greengrass/definition/loggers/{LoggerDefinitionId}/versions"),
            path_params=[param[str]("LoggerDefinitionId", logger_definition_id)],
            query_params=[param[str | None]("MaxResults", max_results), param[str | None]("NextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListLoggerDefinitionVersionsResponse],
            error_mapper=list_logger_definition_versions_error_mapper,
            request_options=request_options,
        )

    def list_resource_definition_versions(
        self,
        resource_definition_id: str,
        *,
        max_results: str | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListResourceDefinitionVersionsResponse, ListResourceDefinitionVersionsErrorBody]:
        """Lists the versions of a resource definition.

        Args:
            resource_definition_id: The ID of the resource definition.
            max_results: The maximum number of results to be returned per request.
            next_token: The token for the next set of results, or ''null'' if there are no additional results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/greengrass/definition/resources/{ResourceDefinitionId}/versions"),
            path_params=[param[str]("ResourceDefinitionId", resource_definition_id)],
            query_params=[param[str | None]("MaxResults", max_results), param[str | None]("NextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListResourceDefinitionVersionsResponse],
            error_mapper=list_resource_definition_versions_error_mapper,
            request_options=request_options,
        )

    def list_subscription_definition_versions(
        self,
        subscription_definition_id: str,
        *,
        max_results: str | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListSubscriptionDefinitionVersionsResponse, ListSubscriptionDefinitionVersionsErrorBody]:
        """Lists the versions of a subscription definition.

        Args:
            subscription_definition_id: The ID of the subscription definition.
            max_results: The maximum number of results to be returned per request.
            next_token: The token for the next set of results, or ''null'' if there are no additional results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/greengrass/definition/subscriptions/{SubscriptionDefinitionId}/versions"
            ),
            path_params=[param[str]("SubscriptionDefinitionId", subscription_definition_id)],
            query_params=[param[str | None]("MaxResults", max_results), param[str | None]("NextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListSubscriptionDefinitionVersionsResponse],
            error_mapper=list_subscription_definition_versions_error_mapper,
            request_options=request_options,
        )


class AsyncVersionsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_connector_definition_version(
        self,
        connector_definition_id: str,
        *,
        x_amzn_client_token: str | None = None,
        body: ConnectorDefinitionVersion | ConnectorDefinitionVersionDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateConnectorDefinitionVersionResponse, CreateConnectorDefinitionVersionErrorBody]:
        """Creates a version of a connector definition which has already been defined.

        Args:
            connector_definition_id: The ID of the connector definition.
            x_amzn_client_token: A client token used to correlate requests and responses.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/greengrass/definition/connectors/{ConnectorDefinitionId}/versions"),
            path_params=[param[str]("ConnectorDefinitionId", connector_definition_id)],
            headers=[
                param[str | None]("X-Amzn-Client-Token", x_amzn_client_token),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[ConnectorDefinitionVersion | ConnectorDefinitionVersionDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateConnectorDefinitionVersionResponse],
            error_mapper=create_connector_definition_version_error_mapper,
            request_options=request_options,
        )

    async def create_core_definition_version(
        self,
        core_definition_id: str,
        *,
        x_amzn_client_token: str | None = None,
        body: CoreDefinitionVersion | CoreDefinitionVersionDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateCoreDefinitionVersionResponse, CreateCoreDefinitionVersionErrorBody]:
        """Creates a version of a core definition that has already been defined. Greengrass groups must each contain
        exactly one Greengrass core.

        Args:
            core_definition_id: The ID of the core definition.
            x_amzn_client_token: A client token used to correlate requests and responses.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/greengrass/definition/cores/{CoreDefinitionId}/versions"),
            path_params=[param[str]("CoreDefinitionId", core_definition_id)],
            headers=[
                param[str | None]("X-Amzn-Client-Token", x_amzn_client_token),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[CoreDefinitionVersion | CoreDefinitionVersionDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateCoreDefinitionVersionResponse],
            error_mapper=create_core_definition_version_error_mapper,
            request_options=request_options,
        )

    async def create_device_definition_version(
        self,
        device_definition_id: str,
        *,
        x_amzn_client_token: str | None = None,
        body: DeviceDefinitionVersion | DeviceDefinitionVersionDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateDeviceDefinitionVersionResponse, CreateDeviceDefinitionVersionErrorBody]:
        """Creates a version of a device definition that has already been defined.

        Args:
            device_definition_id: The ID of the device definition.
            x_amzn_client_token: A client token used to correlate requests and responses.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/greengrass/definition/devices/{DeviceDefinitionId}/versions"),
            path_params=[param[str]("DeviceDefinitionId", device_definition_id)],
            headers=[
                param[str | None]("X-Amzn-Client-Token", x_amzn_client_token),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[DeviceDefinitionVersion | DeviceDefinitionVersionDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateDeviceDefinitionVersionResponse],
            error_mapper=create_device_definition_version_error_mapper,
            request_options=request_options,
        )

    async def create_function_definition_version(
        self,
        function_definition_id: str,
        *,
        x_amzn_client_token: str | None = None,
        body: FunctionDefinitionVersion | FunctionDefinitionVersionDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateFunctionDefinitionVersionResponse, CreateFunctionDefinitionVersionErrorBody]:
        """Creates a version of a Lambda function definition that has already been defined.

        Args:
            function_definition_id: The ID of the Lambda function definition.
            x_amzn_client_token: A client token used to correlate requests and responses.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/greengrass/definition/functions/{FunctionDefinitionId}/versions"),
            path_params=[param[str]("FunctionDefinitionId", function_definition_id)],
            headers=[
                param[str | None]("X-Amzn-Client-Token", x_amzn_client_token),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[FunctionDefinitionVersion | FunctionDefinitionVersionDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateFunctionDefinitionVersionResponse],
            error_mapper=create_function_definition_version_error_mapper,
            request_options=request_options,
        )

    async def create_group_version(
        self,
        group_id: str,
        *,
        x_amzn_client_token: str | None = None,
        body: GroupVersion | GroupVersionDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateGroupVersionResponse, CreateGroupVersionErrorBody]:
        """Creates a version of a group which has already been defined.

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
            url_template=self._server.default("/greengrass/groups/{GroupId}/versions"),
            path_params=[param[str]("GroupId", group_id)],
            headers=[
                param[str | None]("X-Amzn-Client-Token", x_amzn_client_token),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[GroupVersion | GroupVersionDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateGroupVersionResponse],
            error_mapper=create_group_version_error_mapper,
            request_options=request_options,
        )

    async def create_logger_definition_version(
        self,
        logger_definition_id: str,
        *,
        x_amzn_client_token: str | None = None,
        body: LoggerDefinitionVersion | LoggerDefinitionVersionDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateLoggerDefinitionVersionResponse, CreateLoggerDefinitionVersionErrorBody]:
        """Creates a version of a logger definition that has already been defined.

        Args:
            logger_definition_id: The ID of the logger definition.
            x_amzn_client_token: A client token used to correlate requests and responses.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/greengrass/definition/loggers/{LoggerDefinitionId}/versions"),
            path_params=[param[str]("LoggerDefinitionId", logger_definition_id)],
            headers=[
                param[str | None]("X-Amzn-Client-Token", x_amzn_client_token),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[LoggerDefinitionVersion | LoggerDefinitionVersionDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateLoggerDefinitionVersionResponse],
            error_mapper=create_logger_definition_version_error_mapper,
            request_options=request_options,
        )

    async def create_resource_definition_version(
        self,
        resource_definition_id: str,
        *,
        x_amzn_client_token: str | None = None,
        body: ResourceDefinitionVersion | ResourceDefinitionVersionDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateResourceDefinitionVersionResponse, CreateResourceDefinitionVersionErrorBody]:
        """Creates a version of a resource definition that has already been defined.

        Args:
            resource_definition_id: The ID of the resource definition.
            x_amzn_client_token: A client token used to correlate requests and responses.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/greengrass/definition/resources/{ResourceDefinitionId}/versions"),
            path_params=[param[str]("ResourceDefinitionId", resource_definition_id)],
            headers=[
                param[str | None]("X-Amzn-Client-Token", x_amzn_client_token),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[ResourceDefinitionVersion | ResourceDefinitionVersionDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateResourceDefinitionVersionResponse],
            error_mapper=create_resource_definition_version_error_mapper,
            request_options=request_options,
        )

    async def create_subscription_definition_version(
        self,
        subscription_definition_id: str,
        *,
        x_amzn_client_token: str | None = None,
        body: SubscriptionDefinitionVersion | SubscriptionDefinitionVersionDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateSubscriptionDefinitionVersionResponse, CreateSubscriptionDefinitionVersionErrorBody]:
        """Creates a version of a subscription definition which has already been defined.

        Args:
            subscription_definition_id: The ID of the subscription definition.
            x_amzn_client_token: A client token used to correlate requests and responses.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default(
                "/greengrass/definition/subscriptions/{SubscriptionDefinitionId}/versions"
            ),
            path_params=[param[str]("SubscriptionDefinitionId", subscription_definition_id)],
            headers=[
                param[str | None]("X-Amzn-Client-Token", x_amzn_client_token),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[SubscriptionDefinitionVersion | SubscriptionDefinitionVersionDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateSubscriptionDefinitionVersionResponse],
            error_mapper=create_subscription_definition_version_error_mapper,
            request_options=request_options,
        )

    async def get_connector_definition_version(
        self,
        connector_definition_id: str,
        connector_definition_version_id: str,
        *,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetConnectorDefinitionVersionResponse, GetConnectorDefinitionVersionErrorBody]:
        """Retrieves information about a connector definition version, including the connectors that the version
        contains. Connectors are prebuilt modules that interact with local infrastructure, device protocols, AWS, and
        other cloud services.

        Args:
            connector_definition_id: The ID of the connector definition.
            connector_definition_version_id: The ID of the connector definition version. This value maps to the
                ''Version'' property of the corresponding ''VersionInformation'' object, which is returned by
                ''ListConnectorDefinitionVersions'' requests. If the version is the last one that was associated with a
                connector definition, the value also maps to the ''LatestVersion'' property of the corresponding
                ''DefinitionInformation'' object.
            next_token: The token for the next set of results, or ''null'' if there are no additional results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/greengrass/definition/connectors/{ConnectorDefinitionId}/versions/{ConnectorDefinitionVersionId}"
            ),
            path_params=[
                param[str]("ConnectorDefinitionId", connector_definition_id),
                param[str]("ConnectorDefinitionVersionId", connector_definition_version_id),
            ],
            query_params=[param[str | None]("NextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetConnectorDefinitionVersionResponse],
            error_mapper=get_connector_definition_version_error_mapper,
            request_options=request_options,
        )

    async def get_core_definition_version(
        self,
        core_definition_id: str,
        core_definition_version_id: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetCoreDefinitionVersionResponse, GetCoreDefinitionVersionErrorBody]:
        """Retrieves information about a core definition version.

        Args:
            core_definition_id: The ID of the core definition.
            core_definition_version_id: The ID of the core definition version. This value maps to the ''Version''
                property of the corresponding ''VersionInformation'' object, which is returned by
                ''ListCoreDefinitionVersions'' requests. If the version is the last one that was associated with a core
                definition, the value also maps to the ''LatestVersion'' property of the corresponding
                ''DefinitionInformation'' object.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/greengrass/definition/cores/{CoreDefinitionId}/versions/{CoreDefinitionVersionId}"
            ),
            path_params=[
                param[str]("CoreDefinitionId", core_definition_id),
                param[str]("CoreDefinitionVersionId", core_definition_version_id),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetCoreDefinitionVersionResponse],
            error_mapper=get_core_definition_version_error_mapper,
            request_options=request_options,
        )

    async def get_device_definition_version(
        self,
        device_definition_id: str,
        device_definition_version_id: str,
        *,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetDeviceDefinitionVersionResponse, GetDeviceDefinitionVersionErrorBody]:
        """Retrieves information about a device definition version.

        Args:
            device_definition_id: The ID of the device definition.
            device_definition_version_id: The ID of the device definition version. This value maps to the ''Version''
                property of the corresponding ''VersionInformation'' object, which is returned by
                ''ListDeviceDefinitionVersions'' requests. If the version is the last one that was associated with a
                device definition, the value also maps to the ''LatestVersion'' property of the corresponding
                ''DefinitionInformation'' object.
            next_token: The token for the next set of results, or ''null'' if there are no additional results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/greengrass/definition/devices/{DeviceDefinitionId}/versions/{DeviceDefinitionVersionId}"
            ),
            path_params=[
                param[str]("DeviceDefinitionId", device_definition_id),
                param[str]("DeviceDefinitionVersionId", device_definition_version_id),
            ],
            query_params=[param[str | None]("NextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetDeviceDefinitionVersionResponse],
            error_mapper=get_device_definition_version_error_mapper,
            request_options=request_options,
        )

    async def get_function_definition_version(
        self,
        function_definition_id: str,
        function_definition_version_id: str,
        *,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetFunctionDefinitionVersionResponse, GetFunctionDefinitionVersionErrorBody]:
        """Retrieves information about a Lambda function definition version, including which Lambda functions are
        included in the version and their configurations.

        Args:
            function_definition_id: The ID of the Lambda function definition.
            function_definition_version_id: The ID of the function definition version. This value maps to the
                ''Version'' property of the corresponding ''VersionInformation'' object, which is returned by
                ''ListFunctionDefinitionVersions'' requests. If the version is the last one that was associated with a
                function definition, the value also maps to the ''LatestVersion'' property of the corresponding
                ''DefinitionInformation'' object.
            next_token: The token for the next set of results, or ''null'' if there are no additional results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/greengrass/definition/functions/{FunctionDefinitionId}/versions/{FunctionDefinitionVersionId}"
            ),
            path_params=[
                param[str]("FunctionDefinitionId", function_definition_id),
                param[str]("FunctionDefinitionVersionId", function_definition_version_id),
            ],
            query_params=[param[str | None]("NextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetFunctionDefinitionVersionResponse],
            error_mapper=get_function_definition_version_error_mapper,
            request_options=request_options,
        )

    async def get_group_version(
        self, group_id: str, group_version_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetGroupVersionResponse, GetGroupVersionErrorBody]:
        """Retrieves information about a group version.

        Args:
            group_id: The ID of the Greengrass group.
            group_version_id: The ID of the group version. This value maps to the ''Version'' property of the
                corresponding ''VersionInformation'' object, which is returned by ''ListGroupVersions'' requests. If the
                version is the last one that was associated with a group, the value also maps to the ''LatestVersion''
                property of the corresponding ''GroupInformation'' object.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/greengrass/groups/{GroupId}/versions/{GroupVersionId}"),
            path_params=[param[str]("GroupId", group_id), param[str]("GroupVersionId", group_version_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetGroupVersionResponse],
            error_mapper=get_group_version_error_mapper,
            request_options=request_options,
        )

    async def get_logger_definition_version(
        self,
        logger_definition_id: str,
        logger_definition_version_id: str,
        *,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetLoggerDefinitionVersionResponse, GetLoggerDefinitionVersionErrorBody]:
        """Retrieves information about a logger definition version.

        Args:
            logger_definition_id: The ID of the logger definition.
            logger_definition_version_id: The ID of the logger definition version. This value maps to the ''Version''
                property of the corresponding ''VersionInformation'' object, which is returned by
                ''ListLoggerDefinitionVersions'' requests. If the version is the last one that was associated with a
                logger definition, the value also maps to the ''LatestVersion'' property of the corresponding
                ''DefinitionInformation'' object.
            next_token: The token for the next set of results, or ''null'' if there are no additional results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/greengrass/definition/loggers/{LoggerDefinitionId}/versions/{LoggerDefinitionVersionId}"
            ),
            path_params=[
                param[str]("LoggerDefinitionId", logger_definition_id),
                param[str]("LoggerDefinitionVersionId", logger_definition_version_id),
            ],
            query_params=[param[str | None]("NextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetLoggerDefinitionVersionResponse],
            error_mapper=get_logger_definition_version_error_mapper,
            request_options=request_options,
        )

    async def get_resource_definition_version(
        self,
        resource_definition_id: str,
        resource_definition_version_id: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetResourceDefinitionVersionResponse, GetResourceDefinitionVersionErrorBody]:
        """Retrieves information about a resource definition version, including which resources are included in the
        version.

        Args:
            resource_definition_id: The ID of the resource definition.
            resource_definition_version_id: The ID of the resource definition version. This value maps to the
                ''Version'' property of the corresponding ''VersionInformation'' object, which is returned by
                ''ListResourceDefinitionVersions'' requests. If the version is the last one that was associated with a
                resource definition, the value also maps to the ''LatestVersion'' property of the corresponding
                ''DefinitionInformation'' object.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/greengrass/definition/resources/{ResourceDefinitionId}/versions/{ResourceDefinitionVersionId}"
            ),
            path_params=[
                param[str]("ResourceDefinitionId", resource_definition_id),
                param[str]("ResourceDefinitionVersionId", resource_definition_version_id),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetResourceDefinitionVersionResponse],
            error_mapper=get_resource_definition_version_error_mapper,
            request_options=request_options,
        )

    async def get_subscription_definition_version(
        self,
        subscription_definition_id: str,
        subscription_definition_version_id: str,
        *,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetSubscriptionDefinitionVersionResponse, GetSubscriptionDefinitionVersionErrorBody]:
        """Retrieves information about a subscription definition version.

        Args:
            subscription_definition_id: The ID of the subscription definition.
            subscription_definition_version_id: The ID of the subscription definition version. This value maps to the
                ''Version'' property of the corresponding ''VersionInformation'' object, which is returned by
                ''ListSubscriptionDefinitionVersions'' requests. If the version is the last one that was associated with
                a subscription definition, the value also maps to the ''LatestVersion'' property of the corresponding
                ''DefinitionInformation'' object.
            next_token: The token for the next set of results, or ''null'' if there are no additional results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/greengrass/definition/subscriptions/{SubscriptionDefinitionId}/versions/{SubscriptionDefinitionVersionId}",
            ),
            path_params=[
                param[str]("SubscriptionDefinitionId", subscription_definition_id),
                param[str]("SubscriptionDefinitionVersionId", subscription_definition_version_id),
            ],
            query_params=[param[str | None]("NextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetSubscriptionDefinitionVersionResponse],
            error_mapper=get_subscription_definition_version_error_mapper,
            request_options=request_options,
        )

    async def list_component_versions2(
        self,
        arn: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListComponentVersionsResponse, ListComponentVersions2ErrorBody]:
        """Retrieves a paginated list of all versions for a component. Greater versions are listed first.

        Args:
            arn: The ARN of the component.
            max_results: The maximum number of results to be returned per paginated request.
            next_token: The token to be used for the next set of paginated results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/greengrass/v2/components/{arn}/versions"),
            path_params=[param[str]("arn", arn)],
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListComponentVersionsResponse],
            error_mapper=list_component_versions2_error_mapper,
            request_options=request_options,
        )

    async def list_connector_definition_versions(
        self,
        connector_definition_id: str,
        *,
        max_results: str | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListConnectorDefinitionVersionsResponse, ListConnectorDefinitionVersionsErrorBody]:
        """Lists the versions of a connector definition, which are containers for connectors. Connectors run on the
        Greengrass core and contain built-in integration with local infrastructure, device protocols, AWS, and other
        cloud services.

        Args:
            connector_definition_id: The ID of the connector definition.
            max_results: The maximum number of results to be returned per request.
            next_token: The token for the next set of results, or ''null'' if there are no additional results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/greengrass/definition/connectors/{ConnectorDefinitionId}/versions"),
            path_params=[param[str]("ConnectorDefinitionId", connector_definition_id)],
            query_params=[param[str | None]("MaxResults", max_results), param[str | None]("NextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListConnectorDefinitionVersionsResponse],
            error_mapper=list_connector_definition_versions_error_mapper,
            request_options=request_options,
        )

    async def list_core_definition_versions(
        self,
        core_definition_id: str,
        *,
        max_results: str | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListCoreDefinitionVersionsResponse, ListCoreDefinitionVersionsErrorBody]:
        """Lists the versions of a core definition.

        Args:
            core_definition_id: The ID of the core definition.
            max_results: The maximum number of results to be returned per request.
            next_token: The token for the next set of results, or ''null'' if there are no additional results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/greengrass/definition/cores/{CoreDefinitionId}/versions"),
            path_params=[param[str]("CoreDefinitionId", core_definition_id)],
            query_params=[param[str | None]("MaxResults", max_results), param[str | None]("NextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListCoreDefinitionVersionsResponse],
            error_mapper=list_core_definition_versions_error_mapper,
            request_options=request_options,
        )

    async def list_device_definition_versions(
        self,
        device_definition_id: str,
        *,
        max_results: str | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListDeviceDefinitionVersionsResponse, ListDeviceDefinitionVersionsErrorBody]:
        """Lists the versions of a device definition.

        Args:
            device_definition_id: The ID of the device definition.
            max_results: The maximum number of results to be returned per request.
            next_token: The token for the next set of results, or ''null'' if there are no additional results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/greengrass/definition/devices/{DeviceDefinitionId}/versions"),
            path_params=[param[str]("DeviceDefinitionId", device_definition_id)],
            query_params=[param[str | None]("MaxResults", max_results), param[str | None]("NextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListDeviceDefinitionVersionsResponse],
            error_mapper=list_device_definition_versions_error_mapper,
            request_options=request_options,
        )

    async def list_function_definition_versions(
        self,
        function_definition_id: str,
        *,
        max_results: str | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListFunctionDefinitionVersionsResponse, ListFunctionDefinitionVersionsErrorBody]:
        """Lists the versions of a Lambda function definition.

        Args:
            function_definition_id: The ID of the Lambda function definition.
            max_results: The maximum number of results to be returned per request.
            next_token: The token for the next set of results, or ''null'' if there are no additional results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/greengrass/definition/functions/{FunctionDefinitionId}/versions"),
            path_params=[param[str]("FunctionDefinitionId", function_definition_id)],
            query_params=[param[str | None]("MaxResults", max_results), param[str | None]("NextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListFunctionDefinitionVersionsResponse],
            error_mapper=list_function_definition_versions_error_mapper,
            request_options=request_options,
        )

    async def list_group_versions(
        self,
        group_id: str,
        *,
        max_results: str | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListGroupVersionsResponse, ListGroupVersionsErrorBody]:
        """Lists the versions of a group.

        Args:
            group_id: The ID of the Greengrass group.
            max_results: The maximum number of results to be returned per request.
            next_token: The token for the next set of results, or ''null'' if there are no additional results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/greengrass/groups/{GroupId}/versions"),
            path_params=[param[str]("GroupId", group_id)],
            query_params=[param[str | None]("MaxResults", max_results), param[str | None]("NextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListGroupVersionsResponse],
            error_mapper=list_group_versions_error_mapper,
            request_options=request_options,
        )

    async def list_logger_definition_versions(
        self,
        logger_definition_id: str,
        *,
        max_results: str | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListLoggerDefinitionVersionsResponse, ListLoggerDefinitionVersionsErrorBody]:
        """Lists the versions of a logger definition.

        Args:
            logger_definition_id: The ID of the logger definition.
            max_results: The maximum number of results to be returned per request.
            next_token: The token for the next set of results, or ''null'' if there are no additional results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/greengrass/definition/loggers/{LoggerDefinitionId}/versions"),
            path_params=[param[str]("LoggerDefinitionId", logger_definition_id)],
            query_params=[param[str | None]("MaxResults", max_results), param[str | None]("NextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListLoggerDefinitionVersionsResponse],
            error_mapper=list_logger_definition_versions_error_mapper,
            request_options=request_options,
        )

    async def list_resource_definition_versions(
        self,
        resource_definition_id: str,
        *,
        max_results: str | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListResourceDefinitionVersionsResponse, ListResourceDefinitionVersionsErrorBody]:
        """Lists the versions of a resource definition.

        Args:
            resource_definition_id: The ID of the resource definition.
            max_results: The maximum number of results to be returned per request.
            next_token: The token for the next set of results, or ''null'' if there are no additional results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/greengrass/definition/resources/{ResourceDefinitionId}/versions"),
            path_params=[param[str]("ResourceDefinitionId", resource_definition_id)],
            query_params=[param[str | None]("MaxResults", max_results), param[str | None]("NextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListResourceDefinitionVersionsResponse],
            error_mapper=list_resource_definition_versions_error_mapper,
            request_options=request_options,
        )

    async def list_subscription_definition_versions(
        self,
        subscription_definition_id: str,
        *,
        max_results: str | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListSubscriptionDefinitionVersionsResponse, ListSubscriptionDefinitionVersionsErrorBody]:
        """Lists the versions of a subscription definition.

        Args:
            subscription_definition_id: The ID of the subscription definition.
            max_results: The maximum number of results to be returned per request.
            next_token: The token for the next set of results, or ''null'' if there are no additional results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/greengrass/definition/subscriptions/{SubscriptionDefinitionId}/versions"
            ),
            path_params=[param[str]("SubscriptionDefinitionId", subscription_definition_id)],
            query_params=[param[str | None]("MaxResults", max_results), param[str | None]("NextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListSubscriptionDefinitionVersionsResponse],
            error_mapper=list_subscription_definition_versions_error_mapper,
            request_options=request_options,
        )
