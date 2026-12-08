from __future__ import annotations

from typing import Any
from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RawError,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_json_decoder,
    json_body,
    json_decoder,
    param,
    raw_error_response,
    unwrap,
)
from ..errors.associate_service_role_to_account_error import (
    AssociateServiceRoleToAccountErrorBody,
    associate_service_role_to_account_error_mapper,
)
from ..errors.batch_associate_client_device_with_core_device_error import (
    BatchAssociateClientDeviceWithCoreDeviceErrorBody,
    batch_associate_client_device_with_core_device_error_mapper,
)
from ..errors.batch_disassociate_client_device_from_core_device_error import (
    BatchDisassociateClientDeviceFromCoreDeviceErrorBody,
    batch_disassociate_client_device_from_core_device_error_mapper,
)
from ..errors.cancel_deployment_error import CancelDeploymentErrorBody, cancel_deployment_error_mapper
from ..errors.create_component_version_error import (
    CreateComponentVersionErrorBody,
    create_component_version_error_mapper,
)
from ..errors.create_connector_definition_error import (
    CreateConnectorDefinitionErrorBody,
    create_connector_definition_error_mapper,
)
from ..errors.create_core_definition_error import CreateCoreDefinitionErrorBody, create_core_definition_error_mapper
from ..errors.create_deployment_error import CreateDeploymentErrorBody, create_deployment_error_mapper
from ..errors.create_device_definition_error import (
    CreateDeviceDefinitionErrorBody,
    create_device_definition_error_mapper,
)
from ..errors.create_function_definition_error import (
    CreateFunctionDefinitionErrorBody,
    create_function_definition_error_mapper,
)
from ..errors.create_group_error import CreateGroupErrorBody, create_group_error_mapper
from ..errors.create_logger_definition_error import (
    CreateLoggerDefinitionErrorBody,
    create_logger_definition_error_mapper,
)
from ..errors.create_resource_definition_error import (
    CreateResourceDefinitionErrorBody,
    create_resource_definition_error_mapper,
)
from ..errors.create_software_update_job_error import (
    CreateSoftwareUpdateJobErrorBody,
    create_software_update_job_error_mapper,
)
from ..errors.create_subscription_definition_error import (
    CreateSubscriptionDefinitionErrorBody,
    create_subscription_definition_error_mapper,
)
from ..errors.delete_component_error import DeleteComponentErrorBody, delete_component_error_mapper
from ..errors.delete_connector_definition_error import (
    DeleteConnectorDefinitionErrorBody,
    delete_connector_definition_error_mapper,
)
from ..errors.delete_core_definition_error import DeleteCoreDefinitionErrorBody, delete_core_definition_error_mapper
from ..errors.delete_core_device_error import DeleteCoreDeviceErrorBody, delete_core_device_error_mapper
from ..errors.delete_deployment_error import DeleteDeploymentErrorBody, delete_deployment_error_mapper
from ..errors.delete_device_definition_error import (
    DeleteDeviceDefinitionErrorBody,
    delete_device_definition_error_mapper,
)
from ..errors.delete_function_definition_error import (
    DeleteFunctionDefinitionErrorBody,
    delete_function_definition_error_mapper,
)
from ..errors.delete_group_error import DeleteGroupErrorBody, delete_group_error_mapper
from ..errors.delete_logger_definition_error import (
    DeleteLoggerDefinitionErrorBody,
    delete_logger_definition_error_mapper,
)
from ..errors.delete_resource_definition_error import (
    DeleteResourceDefinitionErrorBody,
    delete_resource_definition_error_mapper,
)
from ..errors.delete_subscription_definition_error import (
    DeleteSubscriptionDefinitionErrorBody,
    delete_subscription_definition_error_mapper,
)
from ..errors.describe_component_error import DescribeComponentErrorBody, describe_component_error_mapper
from ..errors.disassociate_service_role_from_account_error import (
    DisassociateServiceRoleFromAccountErrorBody,
    disassociate_service_role_from_account_error_mapper,
)
from ..errors.get_component_error import GetComponentErrorBody, get_component_error_mapper
from ..errors.get_component_version_artifact_error import (
    GetComponentVersionArtifactErrorBody,
    get_component_version_artifact_error_mapper,
)
from ..errors.get_connectivity_info1_error import GetConnectivityInfo1ErrorBody, get_connectivity_info1_error_mapper
from ..errors.get_connectivity_info_error import GetConnectivityInfoErrorBody, get_connectivity_info_error_mapper
from ..errors.get_connector_definition_error import (
    GetConnectorDefinitionErrorBody,
    get_connector_definition_error_mapper,
)
from ..errors.get_core_definition_error import GetCoreDefinitionErrorBody, get_core_definition_error_mapper
from ..errors.get_core_device_error import GetCoreDeviceErrorBody, get_core_device_error_mapper
from ..errors.get_deployment_error import GetDeploymentErrorBody, get_deployment_error_mapper
from ..errors.get_device_definition_error import GetDeviceDefinitionErrorBody, get_device_definition_error_mapper
from ..errors.get_function_definition_error import GetFunctionDefinitionErrorBody, get_function_definition_error_mapper
from ..errors.get_group_error import GetGroupErrorBody, get_group_error_mapper
from ..errors.get_logger_definition_error import GetLoggerDefinitionErrorBody, get_logger_definition_error_mapper
from ..errors.get_resource_definition_error import GetResourceDefinitionErrorBody, get_resource_definition_error_mapper
from ..errors.get_service_role_for_account_error import (
    GetServiceRoleForAccountErrorBody,
    get_service_role_for_account_error_mapper,
)
from ..errors.get_subscription_definition_error import (
    GetSubscriptionDefinitionErrorBody,
    get_subscription_definition_error_mapper,
)
from ..errors.list_bulk_deployments_error import ListBulkDeploymentsErrorBody, list_bulk_deployments_error_mapper
from ..errors.list_client_devices_associated_with_core_device_error import (
    ListClientDevicesAssociatedWithCoreDeviceErrorBody,
    list_client_devices_associated_with_core_device_error_mapper,
)
from ..errors.list_component_versions_error import ListComponentVersionsErrorBody, list_component_versions_error_mapper
from ..errors.list_components_error import ListComponentsErrorBody, list_components_error_mapper
from ..errors.list_core_devices_error import ListCoreDevicesErrorBody, list_core_devices_error_mapper
from ..errors.list_deployments_error import ListDeploymentsErrorBody, list_deployments_error_mapper
from ..errors.list_effective_deployments_error import (
    ListEffectiveDeploymentsErrorBody,
    list_effective_deployments_error_mapper,
)
from ..errors.list_installed_components_error import (
    ListInstalledComponentsErrorBody,
    list_installed_components_error_mapper,
)
from ..errors.resolve_component_candidates_error import (
    ResolveComponentCandidatesErrorBody,
    resolve_component_candidates_error_mapper,
)
from ..errors.start_bulk_deployment_error import StartBulkDeploymentErrorBody, start_bulk_deployment_error_mapper
from ..errors.update_connectivity_info1_error import (
    UpdateConnectivityInfo1ErrorBody,
    update_connectivity_info1_error_mapper,
)
from ..errors.update_connectivity_info_error import (
    UpdateConnectivityInfoErrorBody,
    update_connectivity_info_error_mapper,
)
from ..errors.update_connector_definition_error import (
    UpdateConnectorDefinitionErrorBody,
    update_connector_definition_error_mapper,
)
from ..errors.update_core_definition_error import UpdateCoreDefinitionErrorBody, update_core_definition_error_mapper
from ..errors.update_device_definition_error import (
    UpdateDeviceDefinitionErrorBody,
    update_device_definition_error_mapper,
)
from ..errors.update_function_definition_error import (
    UpdateFunctionDefinitionErrorBody,
    update_function_definition_error_mapper,
)
from ..errors.update_group_error import UpdateGroupErrorBody, update_group_error_mapper
from ..errors.update_logger_definition_error import (
    UpdateLoggerDefinitionErrorBody,
    update_logger_definition_error_mapper,
)
from ..errors.update_resource_definition_error import (
    UpdateResourceDefinitionErrorBody,
    update_resource_definition_error_mapper,
)
from ..errors.update_subscription_definition_error import (
    UpdateSubscriptionDefinitionErrorBody,
    update_subscription_definition_error_mapper,
)
from ..models.associate_service_role_to_account_response import AssociateServiceRoleToAccountResponse
from ..models.batch_associate_client_device_with_core_device_response import (
    BatchAssociateClientDeviceWithCoreDeviceResponse,
)
from ..models.batch_disassociate_client_device_from_core_device_response import (
    BatchDisassociateClientDeviceFromCoreDeviceResponse,
)
from ..models.cancel_deployment_response import CancelDeploymentResponse
from ..models.create_component_version_response import CreateComponentVersionResponse
from ..models.create_connector_definition_response import CreateConnectorDefinitionResponse
from ..models.create_core_definition_response import CreateCoreDefinitionResponse
from ..models.create_deployment_response import CreateDeploymentResponse
from ..models.create_device_definition_response import CreateDeviceDefinitionResponse
from ..models.create_function_definition_response import CreateFunctionDefinitionResponse
from ..models.create_group_response import CreateGroupResponse
from ..models.create_logger_definition_response import CreateLoggerDefinitionResponse
from ..models.create_resource_definition_response import CreateResourceDefinitionResponse
from ..models.create_software_update_job_response import CreateSoftwareUpdateJobResponse
from ..models.create_subscription_definition_response import CreateSubscriptionDefinitionResponse
from ..models.describe_component_response import DescribeComponentResponse
from ..models.disassociate_service_role_from_account_response import DisassociateServiceRoleFromAccountResponse
from ..models.enums.history_filter import HistoryFilterOrStr
from ..models.enums.recipe_output_format_get_component import RecipeOutputFormatGetComponentOrStr
from ..models.enums.s3_endpoint_type import S3EndpointTypeOrStr
from ..models.enums.scope import ScopeOrStr
from ..models.enums.status_list_core_devices import StatusListCoreDevicesOrStr
from ..models.enums.topology_filter import TopologyFilterOrStr
from ..models.enums.x_amz_iot_endpoint_type import XAmzIotEndpointTypeOrStr
from ..models.get_component_response import GetComponentResponse
from ..models.get_component_version_artifact_response import GetComponentVersionArtifactResponse
from ..models.get_connectivity_info_response import GetConnectivityInfoResponse
from ..models.get_connector_definition_response import GetConnectorDefinitionResponse
from ..models.get_core_definition_response import GetCoreDefinitionResponse
from ..models.get_core_device_response import GetCoreDeviceResponse
from ..models.get_deployment_response import GetDeploymentResponse
from ..models.get_device_definition_response import GetDeviceDefinitionResponse
from ..models.get_function_definition_response import GetFunctionDefinitionResponse
from ..models.get_group_response import GetGroupResponse
from ..models.get_logger_definition_response import GetLoggerDefinitionResponse
from ..models.get_resource_definition_response import GetResourceDefinitionResponse
from ..models.get_service_role_for_account_response import GetServiceRoleForAccountResponse
from ..models.get_subscription_definition_response import GetSubscriptionDefinitionResponse
from ..models.greengrass_bulk_deployments_request import (
    GreengrassBulkDeploymentsRequest,
    GreengrassBulkDeploymentsRequestDict,
)
from ..models.greengrass_definition_connectors_request import (
    GreengrassDefinitionConnectorsRequest,
    GreengrassDefinitionConnectorsRequestDict,
)
from ..models.greengrass_definition_connectors_request_update_connector_definition import (
    GreengrassDefinitionConnectorsRequestUpdateConnectorDefinition,
    GreengrassDefinitionConnectorsRequestUpdateConnectorDefinitionDict,
)
from ..models.greengrass_definition_cores_request import (
    GreengrassDefinitionCoresRequest,
    GreengrassDefinitionCoresRequestDict,
)
from ..models.greengrass_definition_cores_request_update_core_definition import (
    GreengrassDefinitionCoresRequestUpdateCoreDefinition,
    GreengrassDefinitionCoresRequestUpdateCoreDefinitionDict,
)
from ..models.greengrass_definition_devices_request import (
    GreengrassDefinitionDevicesRequest,
    GreengrassDefinitionDevicesRequestDict,
)
from ..models.greengrass_definition_devices_request_update_device_definition import (
    GreengrassDefinitionDevicesRequestUpdateDeviceDefinition,
    GreengrassDefinitionDevicesRequestUpdateDeviceDefinitionDict,
)
from ..models.greengrass_definition_functions_request import (
    GreengrassDefinitionFunctionsRequest,
    GreengrassDefinitionFunctionsRequestDict,
)
from ..models.greengrass_definition_functions_request_update_function_definition import (
    GreengrassDefinitionFunctionsRequestUpdateFunctionDefinition,
    GreengrassDefinitionFunctionsRequestUpdateFunctionDefinitionDict,
)
from ..models.greengrass_definition_loggers_request import (
    GreengrassDefinitionLoggersRequest,
    GreengrassDefinitionLoggersRequestDict,
)
from ..models.greengrass_definition_loggers_request_update_logger_definition import (
    GreengrassDefinitionLoggersRequestUpdateLoggerDefinition,
    GreengrassDefinitionLoggersRequestUpdateLoggerDefinitionDict,
)
from ..models.greengrass_definition_resources_request import (
    GreengrassDefinitionResourcesRequest,
    GreengrassDefinitionResourcesRequestDict,
)
from ..models.greengrass_definition_resources_request_update_resource_definition import (
    GreengrassDefinitionResourcesRequestUpdateResourceDefinition,
    GreengrassDefinitionResourcesRequestUpdateResourceDefinitionDict,
)
from ..models.greengrass_definition_subscriptions_request import (
    GreengrassDefinitionSubscriptionsRequest,
    GreengrassDefinitionSubscriptionsRequestDict,
)
from ..models.greengrass_definition_subscriptions_request_update_subscription_definition import (
    GreengrassDefinitionSubscriptionsRequestUpdateSubscriptionDefinition,
    GreengrassDefinitionSubscriptionsRequestUpdateSubscriptionDefinitionDict,
)
from ..models.greengrass_get_connectivity_info_response import GreengrassGetConnectivityInfoResponse
from ..models.greengrass_groups_request import GreengrassGroupsRequest, GreengrassGroupsRequestDict
from ..models.greengrass_groups_request_update_group import (
    GreengrassGroupsRequestUpdateGroup,
    GreengrassGroupsRequestUpdateGroupDict,
)
from ..models.greengrass_servicerole_request import GreengrassServiceroleRequest, GreengrassServiceroleRequestDict
from ..models.greengrass_things_connectivity_info_request import (
    GreengrassThingsConnectivityInfoRequest,
    GreengrassThingsConnectivityInfoRequestDict,
)
from ..models.greengrass_things_connectivity_info_request_update_connectivity_info import (
    GreengrassThingsConnectivityInfoRequestUpdateConnectivityInfo,
    GreengrassThingsConnectivityInfoRequestUpdateConnectivityInfoDict,
)
from ..models.greengrass_update_connectivity_info_response import GreengrassUpdateConnectivityInfoResponse
from ..models.greengrass_updates_request import GreengrassUpdatesRequest, GreengrassUpdatesRequestDict
from ..models.greengrass_v2_core_devices_associate_client_devices_request import (
    GreengrassV2CoreDevicesAssociateClientDevicesRequest,
    GreengrassV2CoreDevicesAssociateClientDevicesRequestDict,
)
from ..models.greengrass_v2_core_devices_disassociate_client_devices_request import (
    GreengrassV2CoreDevicesDisassociateClientDevicesRequest,
    GreengrassV2CoreDevicesDisassociateClientDevicesRequestDict,
)
from ..models.greengrass_v2_create_component_version_request import (
    GreengrassV2CreateComponentVersionRequest,
    GreengrassV2CreateComponentVersionRequestDict,
)
from ..models.greengrass_v2_deployments_request import (
    GreengrassV2DeploymentsRequest,
    GreengrassV2DeploymentsRequestDict,
)
from ..models.greengrass_v2_resolve_component_candidates_request import (
    GreengrassV2ResolveComponentCandidatesRequest,
    GreengrassV2ResolveComponentCandidatesRequestDict,
)
from ..models.list_bulk_deployments_response import ListBulkDeploymentsResponse
from ..models.list_client_devices_associated_with_core_device_response import (
    ListClientDevicesAssociatedWithCoreDeviceResponse,
)
from ..models.list_component_versions_response import ListComponentVersionsResponse
from ..models.list_components_response import ListComponentsResponse
from ..models.list_connector_definitions_response import ListConnectorDefinitionsResponse
from ..models.list_core_definitions_response import ListCoreDefinitionsResponse
from ..models.list_core_devices_response import ListCoreDevicesResponse
from ..models.list_deployments_response import ListDeploymentsResponse
from ..models.list_device_definitions_response import ListDeviceDefinitionsResponse
from ..models.list_effective_deployments_response import ListEffectiveDeploymentsResponse
from ..models.list_function_definitions_response import ListFunctionDefinitionsResponse
from ..models.list_groups_response import ListGroupsResponse
from ..models.list_installed_components_response import ListInstalledComponentsResponse
from ..models.list_logger_definitions_response import ListLoggerDefinitionsResponse
from ..models.list_resource_definitions_response import ListResourceDefinitionsResponse
from ..models.list_subscription_definitions_response import ListSubscriptionDefinitionsResponse
from ..models.resolve_component_candidates_response import ResolveComponentCandidatesResponse
from ..models.start_bulk_deployment_response import StartBulkDeploymentResponse
from ..models.update_connectivity_info_response import UpdateConnectivityInfoResponse
from ..server.server import Server


class Greengrass:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = GreengrassWithRawResponse(client, server, auth)

    def associate_service_role_to_account(
        self,
        *,
        body: GreengrassServiceroleRequest | GreengrassServiceroleRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> AssociateServiceRoleToAccountResponse:
        """Associates a Greengrass service role with IoT Greengrass for your Amazon Web Services account in this Amazon
        Web Services Region. IoT Greengrass uses this role to verify the identity of client devices and manage core
        device connectivity information. The role must include the AWSGreengrassResourceAccessRolePolicy managed policy
        or a custom policy that defines equivalent permissions for the IoT Greengrass features that you use. For more
        information, see Greengrass service role in the IoT Greengrass Version 2 Developer Guide.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ValidationException ``error`` is ``ValidationException |
                InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.associate_service_role_to_account(body=body, request_options=request_options)
        )

    def batch_associate_client_device_with_core_device(
        self,
        core_device_thing_name: str,
        *,
        body: (
            GreengrassV2CoreDevicesAssociateClientDevicesRequest
            | GreengrassV2CoreDevicesAssociateClientDevicesRequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> BatchAssociateClientDeviceWithCoreDeviceResponse:
        """Associates a list of client devices with a core device. Use this API operation to specify which client
        devices can discover a core device through cloud discovery. With cloud discovery, client devices connect to IoT
        Greengrass to retrieve associated core devices' connectivity information and certificates. For more information,
        see Configure cloud discovery in the IoT Greengrass V2 Developer Guide. Client devices are local IoT devices
        that connect to and communicate with an IoT Greengrass core device over MQTT. You can connect client devices to
        a core device to sync MQTT messages and data to Amazon Web Services IoT Core and interact with client devices in
        Greengrass components. For more information, see Interact with local IoT devices in the IoT Greengrass V2
        Developer Guide.

        Args:
            core_device_thing_name: The name of the core device. This is also the name of the IoT thing.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.batch_associate_client_device_with_core_device(
                core_device_thing_name, body=body, request_options=request_options
            ),
        )

    def batch_disassociate_client_device_from_core_device(
        self,
        core_device_thing_name: str,
        *,
        body: (
            GreengrassV2CoreDevicesDisassociateClientDevicesRequest
            | GreengrassV2CoreDevicesDisassociateClientDevicesRequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> BatchDisassociateClientDeviceFromCoreDeviceResponse:
        """Disassociates a list of client devices from a core device. After you disassociate a client device from a core
        device, the client device won't be able to use cloud discovery to retrieve the core device's connectivity
        information and certificates.

        Args:
            core_device_thing_name: The name of the core device. This is also the name of the IoT thing.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.batch_disassociate_client_device_from_core_device(
                core_device_thing_name, body=body, request_options=request_options
            ),
        )

    def cancel_deployment(
        self, deployment_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> CancelDeploymentResponse:
        """Cancels a deployment. This operation cancels the deployment for devices that haven't yet received it. If a
        device already received the deployment, this operation doesn't change anything for that device.

        Args:
            deployment_id: The ID of the deployment.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(self._with_raw_response.cancel_deployment(deployment_id, request_options=request_options))

    def create_component_version(
        self,
        *,
        body: GreengrassV2CreateComponentVersionRequest | GreengrassV2CreateComponentVersionRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateComponentVersionResponse:
        """Creates a component. Components are software that run on Greengrass core devices. After you develop and test
        a component on your core device, you can use this operation to upload your component to IoT Greengrass. Then,
        you can deploy the component to other core devices. You can use this operation to do the following: Create
        components from recipes Create a component from a recipe, which is a file that defines the component's metadata,
        parameters, dependencies, lifecycle, artifacts, and platform capability. For more information, see IoT
        Greengrass component recipe reference in the IoT Greengrass V2 Developer Guide. To create a component from a
        recipe, specify inlineRecipe when you call this operation. Create components from Lambda functions Create a
        component from an Lambda function that runs on IoT Greengrass. This creates a recipe and artifacts from the
        Lambda function's deployment package. You can use this operation to migrate Lambda functions from IoT Greengrass
        V1 to IoT Greengrass V2. This function accepts Lambda functions in all supported versions of Python, Node.js,
        and Java runtimes. IoT Greengrass doesn't apply any additional restrictions on deprecated Lambda runtime versi

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException RequestAlreadyInProgressException;
                ValidationException ServiceQuotaExceededException ThrottlingException ``error`` is
                ``RequestAlreadyInProgressException | ServiceQuotaExceededException | AccessDeniedException |
                ConflictException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.create_component_version(body=body, request_options=request_options))

    def create_connector_definition(
        self,
        *,
        x_amzn_client_token: str | None = None,
        body: GreengrassDefinitionConnectorsRequest | GreengrassDefinitionConnectorsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateConnectorDefinitionResponse:
        """Creates a connector definition. You may provide the initial version of the connector definition now or use
        ''CreateConnectorDefinitionVersion'' at a later time.

        Args:
            x_amzn_client_token: A client token used to correlate requests and responses.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ``error`` is ``BadRequestException | RawError``."""
        return unwrap(
            self._with_raw_response.create_connector_definition(
                x_amzn_client_token=x_amzn_client_token, body=body, request_options=request_options
            ),
        )

    def create_core_definition(
        self,
        *,
        x_amzn_client_token: str | None = None,
        body: GreengrassDefinitionCoresRequest | GreengrassDefinitionCoresRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateCoreDefinitionResponse:
        """Creates a core definition. You may provide the initial version of the core definition now or use
        ''CreateCoreDefinitionVersion'' at a later time. Greengrass groups must each contain exactly one Greengrass
        core.

        Args:
            x_amzn_client_token: A client token used to correlate requests and responses.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ``error`` is ``BadRequestException | RawError``."""
        return unwrap(
            self._with_raw_response.create_core_definition(
                x_amzn_client_token=x_amzn_client_token, body=body, request_options=request_options
            ),
        )

    def create_deployment(
        self,
        *,
        body: GreengrassV2DeploymentsRequest | GreengrassV2DeploymentsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateDeploymentResponse:
        """Creates a continuous deployment for a target, which is a Greengrass core device or group of core devices.
        When you add a new core device to a group of core devices that has a deployment, IoT Greengrass deploys that
        group's deployment to the new device. You can define one deployment for each target. When you create a new
        deployment for a target that has an existing deployment, you replace the previous deployment. IoT Greengrass
        applies the new deployment to the target devices. Every deployment has a revision number that indicates how many
        deployment revisions you define for a target. Use this operation to create a new revision of an existing
        deployment. For more information, see the Create deployments in the IoT Greengrass V2 Developer Guide.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException RequestAlreadyInProgressException;
                ValidationException ResourceNotFoundException ThrottlingException ``error`` is
                ``RequestAlreadyInProgressException | AccessDeniedException | ResourceNotFoundException |
                ConflictException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.create_deployment(body=body, request_options=request_options))

    def create_device_definition(
        self,
        *,
        x_amzn_client_token: str | None = None,
        body: GreengrassDefinitionDevicesRequest | GreengrassDefinitionDevicesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateDeviceDefinitionResponse:
        """Creates a device definition. You may provide the initial version of the device definition now or use
        ''CreateDeviceDefinitionVersion'' at a later time.

        Args:
            x_amzn_client_token: A client token used to correlate requests and responses.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ``error`` is ``BadRequestException | RawError``."""
        return unwrap(
            self._with_raw_response.create_device_definition(
                x_amzn_client_token=x_amzn_client_token, body=body, request_options=request_options
            ),
        )

    def create_function_definition(
        self,
        *,
        x_amzn_client_token: str | None = None,
        body: GreengrassDefinitionFunctionsRequest | GreengrassDefinitionFunctionsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateFunctionDefinitionResponse:
        """Creates a Lambda function definition which contains a list of Lambda functions and their configurations to be
        used in a group. You can create an initial version of the definition by providing a list of Lambda functions and
        their configurations now, or use ''CreateFunctionDefinitionVersion'' later.

        Args:
            x_amzn_client_token: A client token used to correlate requests and responses.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ``error`` is ``BadRequestException | RawError``."""
        return unwrap(
            self._with_raw_response.create_function_definition(
                x_amzn_client_token=x_amzn_client_token, body=body, request_options=request_options
            ),
        )

    def create_group(
        self,
        *,
        x_amzn_client_token: str | None = None,
        body: GreengrassGroupsRequest | GreengrassGroupsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateGroupResponse:
        """Creates a group. You may provide the initial version of the group or use ''CreateGroupVersion'' at a later
        time. Tip: You can use the ''gg_group_setup'' package (https://github.com/awslabs/aws-greengrass-group-setup) as
        a library or command-line application to create and deploy Greengrass groups.

        Args:
            x_amzn_client_token: A client token used to correlate requests and responses.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ``error`` is ``BadRequestException | RawError``."""
        return unwrap(
            self._with_raw_response.create_group(
                x_amzn_client_token=x_amzn_client_token, body=body, request_options=request_options
            ),
        )

    def create_logger_definition(
        self,
        *,
        x_amzn_client_token: str | None = None,
        body: GreengrassDefinitionLoggersRequest | GreengrassDefinitionLoggersRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateLoggerDefinitionResponse:
        """Creates a logger definition. You may provide the initial version of the logger definition now or use
        ''CreateLoggerDefinitionVersion'' at a later time.

        Args:
            x_amzn_client_token: A client token used to correlate requests and responses.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ``error`` is ``BadRequestException | RawError``."""
        return unwrap(
            self._with_raw_response.create_logger_definition(
                x_amzn_client_token=x_amzn_client_token, body=body, request_options=request_options
            ),
        )

    def create_resource_definition(
        self,
        *,
        x_amzn_client_token: str | None = None,
        body: GreengrassDefinitionResourcesRequest | GreengrassDefinitionResourcesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateResourceDefinitionResponse:
        """Creates a resource definition which contains a list of resources to be used in a group. You can create an
        initial version of the definition by providing a list of resources now, or use
        ''CreateResourceDefinitionVersion'' later.

        Args:
            x_amzn_client_token: A client token used to correlate requests and responses.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ``error`` is ``BadRequestException | RawError``."""
        return unwrap(
            self._with_raw_response.create_resource_definition(
                x_amzn_client_token=x_amzn_client_token, body=body, request_options=request_options
            ),
        )

    def create_software_update_job(
        self,
        *,
        x_amzn_client_token: str | None = None,
        body: GreengrassUpdatesRequest | GreengrassUpdatesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateSoftwareUpdateJobResponse:
        """Creates a software update for a core or group of cores (specified as an IoT thing group.) Use this to update
        the OTA Agent as well as the Greengrass core software. It makes use of the IoT Jobs feature which provides
        additional commands to manage a Greengrass core software update job.

        Args:
            x_amzn_client_token: A client token used to correlate requests and responses.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(
            self._with_raw_response.create_software_update_job(
                x_amzn_client_token=x_amzn_client_token, body=body, request_options=request_options
            ),
        )

    def create_subscription_definition(
        self,
        *,
        x_amzn_client_token: str | None = None,
        body: GreengrassDefinitionSubscriptionsRequest | GreengrassDefinitionSubscriptionsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateSubscriptionDefinitionResponse:
        """Creates a subscription definition. You may provide the initial version of the subscription definition now or
        use ''CreateSubscriptionDefinitionVersion'' at a later time.

        Args:
            x_amzn_client_token: A client token used to correlate requests and responses.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ``error`` is ``BadRequestException | RawError``."""
        return unwrap(
            self._with_raw_response.create_subscription_definition(
                x_amzn_client_token=x_amzn_client_token, body=body, request_options=request_options
            ),
        )

    def delete_component(self, arn: str, *, request_options: RequestOptionsOrDict | None = None) -> str:
        """Deletes a version of a component from IoT Greengrass. This operation deletes the component's recipe and
        artifacts. As a result, deployments that refer to this component version will fail. If you have deployments that
        use this component version, you can remove the component from the deployment or update the deployment to use a
        valid version.

        Args:
            arn: The ARN of the component version.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(self._with_raw_response.delete_component(arn, request_options=request_options))

    def delete_connector_definition(
        self, connector_definition_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes a connector definition.

        Args:
            connector_definition_id: The ID of the connector definition.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ``error`` is ``BadRequestException | RawError``."""
        return unwrap(
            self._with_raw_response.delete_connector_definition(
                connector_definition_id, request_options=request_options
            ),
        )

    def delete_core_definition(
        self, core_definition_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes a core definition.

        Args:
            core_definition_id: The ID of the core definition.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ``error`` is ``BadRequestException | RawError``."""
        return unwrap(
            self._with_raw_response.delete_core_definition(core_definition_id, request_options=request_options)
        )

    def delete_core_device(
        self, core_device_thing_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> str:
        """Deletes a Greengrass core device, which is an IoT thing. This operation removes the core device from the list
        of core devices. This operation doesn't delete the IoT thing. For more information about how to delete the IoT
        thing, see DeleteThing in the IoT API Reference.

        Args:
            core_device_thing_name: The name of the core device. This is also the name of the IoT thing.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            self._with_raw_response.delete_core_device(core_device_thing_name, request_options=request_options)
        )

    def delete_deployment(self, deployment_id: str, *, request_options: RequestOptionsOrDict | None = None) -> str:
        """Deletes a deployment. To delete an active deployment, you must first cancel it. For more information, see
        CancelDeployment. Deleting a deployment doesn't affect core devices that run that deployment, because core
        devices store the deployment's configuration on the device. Additionally, core devices can roll back to a
        previous deployment that has been deleted.

        Args:
            deployment_id: The ID of the deployment.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(self._with_raw_response.delete_deployment(deployment_id, request_options=request_options))

    def delete_device_definition(
        self, device_definition_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes a device definition.

        Args:
            device_definition_id: The ID of the device definition.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ``error`` is ``BadRequestException | RawError``."""
        return unwrap(
            self._with_raw_response.delete_device_definition(device_definition_id, request_options=request_options)
        )

    def delete_function_definition(
        self, function_definition_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes a Lambda function definition.

        Args:
            function_definition_id: The ID of the Lambda function definition.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ``error`` is ``BadRequestException | RawError``."""
        return unwrap(
            self._with_raw_response.delete_function_definition(function_definition_id, request_options=request_options)
        )

    def delete_group(self, group_id: str, *, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]:
        """Deletes a group.

        Args:
            group_id: The ID of the Greengrass group.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ``error`` is ``BadRequestException | RawError``."""
        return unwrap(self._with_raw_response.delete_group(group_id, request_options=request_options))

    def delete_logger_definition(
        self, logger_definition_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes a logger definition.

        Args:
            logger_definition_id: The ID of the logger definition.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ``error`` is ``BadRequestException | RawError``."""
        return unwrap(
            self._with_raw_response.delete_logger_definition(logger_definition_id, request_options=request_options)
        )

    def delete_resource_definition(
        self, resource_definition_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes a resource definition.

        Args:
            resource_definition_id: The ID of the resource definition.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ``error`` is ``BadRequestException | RawError``."""
        return unwrap(
            self._with_raw_response.delete_resource_definition(resource_definition_id, request_options=request_options)
        )

    def delete_subscription_definition(
        self, subscription_definition_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes a subscription definition.

        Args:
            subscription_definition_id: The ID of the subscription definition.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ``error`` is ``BadRequestException | RawError``."""
        return unwrap(
            self._with_raw_response.delete_subscription_definition(
                subscription_definition_id, request_options=request_options
            ),
        )

    def describe_component(
        self, arn: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> DescribeComponentResponse:
        """Retrieves metadata for a version of a component.

        Args:
            arn: The ARN of the component version.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.describe_component(arn, request_options=request_options))

    def disassociate_service_role_from_account(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> DisassociateServiceRoleFromAccountResponse:
        """Disassociates the Greengrass service role from IoT Greengrass for your Amazon Web Services account in this
        Amazon Web Services Region. Without a service role, IoT Greengrass can't verify the identity of client devices
        or manage core device connectivity information. For more information, see Greengrass service role in the IoT
        Greengrass Version 2 Developer Guide.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ``error`` is ``InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.disassociate_service_role_from_account(request_options=request_options))

    def get_component(
        self,
        arn: str,
        *,
        recipe_output_format: RecipeOutputFormatGetComponentOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetComponentResponse:
        """Gets the recipe for a version of a component.

        Args:
            arn: The ARN of the component version.
            recipe_output_format: The format of the recipe.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.get_component(
                arn, recipe_output_format=recipe_output_format, request_options=request_options
            ),
        )

    def get_component_version_artifact(
        self,
        arn: str,
        artifact_name: str,
        *,
        s3_endpoint_type: S3EndpointTypeOrStr | None = None,
        x_amz_iot_endpoint_type: XAmzIotEndpointTypeOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetComponentVersionArtifactResponse:
        """Gets the pre-signed URL to download a public or a Lambda component artifact. Core devices call this operation
        to identify the URL that they can use to download an artifact to install.

        Args:
            arn: The ARN of the component version. Specify the ARN of a public or a Lambda component version.
            artifact_name: The name of the artifact. You can use the GetComponent operation to download the component
                recipe, which includes the URI of the artifact. The artifact name is the section of the URI after the
                scheme. For example, in the artifact URI greengrass:SomeArtifact.zip, the artifact name is
                SomeArtifact.zip.
            s3_endpoint_type: Specifies the endpoint to use when getting Amazon S3 pre-signed URLs. All Amazon Web
                Services Regions except US East (N. Virginia) use REGIONAL in all cases. In the US East (N. Virginia)
                Region the default is GLOBAL, but you can change it to REGIONAL with this parameter.
            x_amz_iot_endpoint_type: Determines if the Amazon S3 URL returned is a FIPS pre-signed URL endpoint. Specify
                fips if you want the returned Amazon S3 pre-signed URL to point to an Amazon S3 FIPS endpoint. If you
                don't specify a value, the default is standard.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.get_component_version_artifact(
                arn,
                artifact_name,
                s3_endpoint_type=s3_endpoint_type,
                x_amz_iot_endpoint_type=x_amz_iot_endpoint_type,
                request_options=request_options,
            ),
        )

    def get_connectivity_info(
        self, thing_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetConnectivityInfoResponse:
        """Retrieves connectivity information for a Greengrass core device. Connectivity information includes endpoints
        and ports where client devices can connect to an MQTT broker on the core device. When a client device calls the
        IoT Greengrass discovery API, IoT Greengrass returns connectivity information for all of the core devices where
        the client device can connect. For more information, see Connect client devices to core devices in the IoT
        Greengrass Version 2 Developer Guide.

        Args:
            thing_name: The name of the core device. This is also the name of the IoT thing.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ValidationException ``error`` is ``ValidationException |
                InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.get_connectivity_info(thing_name, request_options=request_options))

    def get_connectivity_info1(
        self, thing_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GreengrassGetConnectivityInfoResponse:
        """Retrieves the connectivity information for a core.

        Args:
            thing_name: The thing name.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(self._with_raw_response.get_connectivity_info1(thing_name, request_options=request_options))

    def get_connector_definition(
        self, connector_definition_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetConnectorDefinitionResponse:
        """Retrieves information about a connector definition.

        Args:
            connector_definition_id: The ID of the connector definition.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ``error`` is ``BadRequestException | RawError``."""
        return unwrap(
            self._with_raw_response.get_connector_definition(connector_definition_id, request_options=request_options)
        )

    def get_core_definition(
        self, core_definition_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetCoreDefinitionResponse:
        """Retrieves information about a core definition version.

        Args:
            core_definition_id: The ID of the core definition.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ``error`` is ``BadRequestException | RawError``."""
        return unwrap(self._with_raw_response.get_core_definition(core_definition_id, request_options=request_options))

    def get_core_device(
        self, core_device_thing_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetCoreDeviceResponse:
        """Retrieves metadata for a Greengrass core device. IoT Greengrass relies on individual devices to send status
        updates to the Amazon Web Services Cloud. If the IoT Greengrass Core software isn't running on the device, or if
        device isn't connected to the Amazon Web Services Cloud, then the reported status of that device might not
        reflect its current status. The status timestamp indicates when the device status was last updated. Core devices
        send status updates at the following times: When the IoT Greengrass Core software starts When the core device
        receives a deployment from the Amazon Web Services Cloud When the status of any component on the core device
        becomes BROKEN At a regular interval that you can configure, which defaults to 24 hours For IoT Greengrass Core
        v2.7.0, the core device sends status updates upon local deployment and cloud deployment

        Args:
            core_device_thing_name: The name of the core device. This is also the name of the IoT thing.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.get_core_device(core_device_thing_name, request_options=request_options))

    def get_deployment(
        self, deployment_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetDeploymentResponse:
        """Gets a deployment. Deployments define the components that run on Greengrass core devices.

        Args:
            deployment_id: The ID of the deployment.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.get_deployment(deployment_id, request_options=request_options))

    def get_device_definition(
        self, device_definition_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetDeviceDefinitionResponse:
        """Retrieves information about a device definition.

        Args:
            device_definition_id: The ID of the device definition.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ``error`` is ``BadRequestException | RawError``."""
        return unwrap(
            self._with_raw_response.get_device_definition(device_definition_id, request_options=request_options)
        )

    def get_function_definition(
        self, function_definition_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetFunctionDefinitionResponse:
        """Retrieves information about a Lambda function definition, including its creation time and latest version.

        Args:
            function_definition_id: The ID of the Lambda function definition.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ``error`` is ``BadRequestException | RawError``."""
        return unwrap(
            self._with_raw_response.get_function_definition(function_definition_id, request_options=request_options)
        )

    def get_group(self, group_id: str, *, request_options: RequestOptionsOrDict | None = None) -> GetGroupResponse:
        """Retrieves information about a group.

        Args:
            group_id: The ID of the Greengrass group.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ``error`` is ``BadRequestException | RawError``."""
        return unwrap(self._with_raw_response.get_group(group_id, request_options=request_options))

    def get_logger_definition(
        self, logger_definition_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetLoggerDefinitionResponse:
        """Retrieves information about a logger definition.

        Args:
            logger_definition_id: The ID of the logger definition.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ``error`` is ``BadRequestException | RawError``."""
        return unwrap(
            self._with_raw_response.get_logger_definition(logger_definition_id, request_options=request_options)
        )

    def get_resource_definition(
        self, resource_definition_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetResourceDefinitionResponse:
        """Retrieves information about a resource definition, including its creation time and latest version.

        Args:
            resource_definition_id: The ID of the resource definition.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ``error`` is ``BadRequestException | RawError``."""
        return unwrap(
            self._with_raw_response.get_resource_definition(resource_definition_id, request_options=request_options)
        )

    def get_service_role_for_account(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetServiceRoleForAccountResponse:
        """Gets the service role associated with IoT Greengrass for your Amazon Web Services account in this Amazon Web
        Services Region. IoT Greengrass uses this role to verify the identity of client devices and manage core device
        connectivity information. For more information, see Greengrass service role in the IoT Greengrass Version 2
        Developer Guide.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ``error`` is ``InternalServerException | RawError``."""
        return unwrap(self._with_raw_response.get_service_role_for_account(request_options=request_options))

    def get_subscription_definition(
        self, subscription_definition_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetSubscriptionDefinitionResponse:
        """Retrieves information about a subscription definition.

        Args:
            subscription_definition_id: The ID of the subscription definition.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ``error`` is ``BadRequestException | RawError``."""
        return unwrap(
            self._with_raw_response.get_subscription_definition(
                subscription_definition_id, request_options=request_options
            ),
        )

    def list_bulk_deployments(
        self,
        *,
        max_results: str | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListBulkDeploymentsResponse:
        """Returns a list of bulk deployments.

        Args:
            max_results: The maximum number of results to be returned per request.
            next_token: The token for the next set of results, or ''null'' if there are no additional results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ``error`` is ``BadRequestException | RawError``."""
        return unwrap(
            self._with_raw_response.list_bulk_deployments(
                max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    def list_client_devices_associated_with_core_device(
        self,
        core_device_thing_name: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListClientDevicesAssociatedWithCoreDeviceResponse:
        """Retrieves a paginated list of client devices that are associated with a core device.

        Args:
            core_device_thing_name: The name of the core device. This is also the name of the IoT thing.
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
            self._with_raw_response.list_client_devices_associated_with_core_device(
                core_device_thing_name, max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    def list_component_versions(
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
            self._with_raw_response.list_component_versions(
                arn, max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    def list_components(
        self,
        *,
        scope: ScopeOrStr | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListComponentsResponse:
        """Retrieves a paginated list of component summaries. This list includes components that you have permission to
        view.

        Args:
            scope: The scope of the components to list. Default: PRIVATE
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
            self._with_raw_response.list_components(
                scope=scope, max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    def list_connector_definitions(
        self,
        *,
        max_results: str | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListConnectorDefinitionsResponse:
        """Retrieves a list of connector definitions.

        Args:
            max_results: The maximum number of results to be returned per request.
            next_token: The token for the next set of results, or ''null'' if there are no additional results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.list_connector_definitions(
                max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    def list_core_definitions(
        self,
        *,
        max_results: str | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListCoreDefinitionsResponse:
        """Retrieves a list of core definitions.

        Args:
            max_results: The maximum number of results to be returned per request.
            next_token: The token for the next set of results, or ''null'' if there are no additional results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.list_core_definitions(
                max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    def list_core_devices(
        self,
        *,
        thing_group_arn: str | None = None,
        status: StatusListCoreDevicesOrStr | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        runtime: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListCoreDevicesResponse:
        """Retrieves a paginated list of Greengrass core devices. IoT Greengrass relies on individual devices to send
        status updates to the Amazon Web Services Cloud. If the IoT Greengrass Core software isn't running on the
        device, or if device isn't connected to the Amazon Web Services Cloud, then the reported status of that device
        might not reflect its current status. The status timestamp indicates when the device status was last updated.
        Core devices send status updates at the following times: When the IoT Greengrass Core software starts When the
        core device receives a deployment from the Amazon Web Services Cloud For Greengrass nucleus 2.12.2 and earlier,
        the core device sends status updates when the status of any component on the core device becomes ERRORED or
        BROKEN. For Greengrass nucleus 2.12.3 and later, the core device sends status updates when the status of any
        component on the core device becomes ERRORED, BROKEN, RUNNING, or FINISHED. At a regular interval that you can
        configure, which defaults to 24 hours For IoT Greengrass Core v2.7.0, the core device sends status updates upon
        local deployment and cloud deployment

        Args:
            thing_group_arn: The ARN of the IoT thing group by which to filter. If you specify this parameter, the list
                includes only core devices that have successfully deployed a deployment that targets the thing group.
                When you remove a core device from a thing group, the list continues to include that core device.
            status: The core device status by which to filter. If you specify this parameter, the list includes only
                core devices that have this status. Choose one of the following options: HEALTHY – The IoT Greengrass
                Core software and all components run on the core device without issue. UNHEALTHY – The IoT Greengrass
                Core software or a component is in a failed state on the core device.
            max_results: The maximum number of results to be returned per paginated request.
            next_token: The token to be used for the next set of paginated results.
            runtime: The runtime to be used by the core device. The runtime can be: aws_nucleus_classic aws_nucleus_lite
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            self._with_raw_response.list_core_devices(
                thing_group_arn=thing_group_arn,
                status=status,
                max_results=max_results,
                next_token=next_token,
                runtime=runtime,
                request_options=request_options,
            ),
        )

    def list_deployments(
        self,
        *,
        target_arn: str | None = None,
        history_filter: HistoryFilterOrStr | None = None,
        parent_target_arn: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListDeploymentsResponse:
        """Retrieves a paginated list of deployments.

        Args:
            target_arn: The ARN of the target IoT thing or thing group.
            history_filter: The filter for the list of deployments. Choose one of the following options: ALL – The list
                includes all deployments. LATEST_ONLY – The list includes only the latest revision of each deployment.
                Default: LATEST_ONLY
            parent_target_arn: The parent deployment's target ARN within a subdeployment.
            max_results: The maximum number of results to be returned per paginated request. Default: 50
            next_token: The token to be used for the next set of paginated results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            self._with_raw_response.list_deployments(
                target_arn=target_arn,
                history_filter=history_filter,
                parent_target_arn=parent_target_arn,
                max_results=max_results,
                next_token=next_token,
                request_options=request_options,
            ),
        )

    def list_device_definitions(
        self,
        *,
        max_results: str | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListDeviceDefinitionsResponse:
        """Retrieves a list of device definitions.

        Args:
            max_results: The maximum number of results to be returned per request.
            next_token: The token for the next set of results, or ''null'' if there are no additional results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.list_device_definitions(
                max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    def list_effective_deployments(
        self,
        core_device_thing_name: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListEffectiveDeploymentsResponse:
        """Retrieves a paginated list of deployment jobs that IoT Greengrass sends to Greengrass core devices.

        Args:
            core_device_thing_name: The name of the core device. This is also the name of the IoT thing.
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
            self._with_raw_response.list_effective_deployments(
                core_device_thing_name, max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    def list_function_definitions(
        self,
        *,
        max_results: str | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListFunctionDefinitionsResponse:
        """Retrieves a list of Lambda function definitions.

        Args:
            max_results: The maximum number of results to be returned per request.
            next_token: The token for the next set of results, or ''null'' if there are no additional results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.list_function_definitions(
                max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    def list_groups(
        self,
        *,
        max_results: str | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListGroupsResponse:
        """Retrieves a list of groups.

        Args:
            max_results: The maximum number of results to be returned per request.
            next_token: The token for the next set of results, or ''null'' if there are no additional results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.list_groups(
                max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    def list_installed_components(
        self,
        core_device_thing_name: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        topology_filter: TopologyFilterOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListInstalledComponentsResponse:
        """Retrieves a paginated list of the components that a Greengrass core device runs. By default, this list
        doesn't include components that are deployed as dependencies of other components. To include dependencies in the
        response, set the topologyFilter parameter to ALL. IoT Greengrass relies on individual devices to send status
        updates to the Amazon Web Services Cloud. If the IoT Greengrass Core software isn't running on the device, or if
        device isn't connected to the Amazon Web Services Cloud, then the reported status of that device might not
        reflect its current status. The status timestamp indicates when the device status was last updated. Core devices
        send status updates at the following times: When the IoT Greengrass Core software starts When the core device
        receives a deployment from the Amazon Web Services Cloud When the status of any component on the core device
        becomes BROKEN At a regular interval that you can configure, which defaults to 24 hours For IoT Greengrass Core
        v2.7.0, the core device sends status updates upon local deployment and cloud deployment

        Args:
            core_device_thing_name: The name of the core device. This is also the name of the IoT thing.
            max_results: The maximum number of results to be returned per paginated request.
            next_token: The token to be used for the next set of paginated results.
            topology_filter: The filter for the list of components. Choose from the following options: ALL – The list
                includes all components installed on the core device. ROOT – The list includes only root components,
                which are components that you specify in a deployment. When you choose this option, the list doesn't
                include components that the core device installs as dependencies of other components. Default: ROOT
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.list_installed_components(
                core_device_thing_name,
                max_results=max_results,
                next_token=next_token,
                topology_filter=topology_filter,
                request_options=request_options,
            ),
        )

    def list_logger_definitions(
        self,
        *,
        max_results: str | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListLoggerDefinitionsResponse:
        """Retrieves a list of logger definitions.

        Args:
            max_results: The maximum number of results to be returned per request.
            next_token: The token for the next set of results, or ''null'' if there are no additional results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.list_logger_definitions(
                max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    def list_resource_definitions(
        self,
        *,
        max_results: str | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListResourceDefinitionsResponse:
        """Retrieves a list of resource definitions.

        Args:
            max_results: The maximum number of results to be returned per request.
            next_token: The token for the next set of results, or ''null'' if there are no additional results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.list_resource_definitions(
                max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    def list_subscription_definitions(
        self,
        *,
        max_results: str | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListSubscriptionDefinitionsResponse:
        """Retrieves a list of subscription definitions.

        Args:
            max_results: The maximum number of results to be returned per request.
            next_token: The token for the next set of results, or ''null'' if there are no additional results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.list_subscription_definitions(
                max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    def resolve_component_candidates(
        self,
        *,
        body: (
            GreengrassV2ResolveComponentCandidatesRequest | GreengrassV2ResolveComponentCandidatesRequestDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ResolveComponentCandidatesResponse:
        """Retrieves a list of components that meet the component, version, and platform requirements of a deployment.
        Greengrass core devices call this operation when they receive a deployment to identify the components to
        install. This operation identifies components that meet all dependency requirements for a deployment. If the
        requirements conflict, then this operation returns an error and the deployment fails. For example, this occurs
        if component A requires version >2.0.0 and component B requires version of a component dependency. When you
        specify the component candidates to resolve, IoT Greengrass compares each component's digest from the core
        device with the component's digest in the Amazon Web Services Cloud. If the digests don't match, then IoT
        Greengrass specifies to use the version from the Amazon Web Services Cloud. To use this operation, you must use
        the data plane API endpoint and authenticate with an IoT device certificate. For more information, see IoT
        Greengrass endpoints and quotas.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(self._with_raw_response.resolve_component_candidates(body=body, request_options=request_options))

    def start_bulk_deployment(
        self,
        *,
        x_amzn_client_token: str | None = None,
        body: GreengrassBulkDeploymentsRequest | GreengrassBulkDeploymentsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> StartBulkDeploymentResponse:
        """Deploys multiple groups in one operation. This action starts the bulk deployment of a specified set of group
        versions. Each group version deployment will be triggered with an adaptive rate that has a fixed upper limit. We
        recommend that you include an ''X-Amzn-Client-Token'' token in every ''StartBulkDeployment'' request. These
        requests are idempotent with respect to the token and the request parameters.

        Args:
            x_amzn_client_token: A client token used to correlate requests and responses.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ``error`` is ``BadRequestException | RawError``."""
        return unwrap(
            self._with_raw_response.start_bulk_deployment(
                x_amzn_client_token=x_amzn_client_token, body=body, request_options=request_options
            ),
        )

    def update_connectivity_info(
        self,
        thing_name: str,
        *,
        body: GreengrassThingsConnectivityInfoRequest | GreengrassThingsConnectivityInfoRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> UpdateConnectivityInfoResponse:
        """Updates connectivity information for a Greengrass core device. Connectivity information includes endpoints
        and ports where client devices can connect to an MQTT broker on the core device. When a client device calls the
        IoT Greengrass discovery API, IoT Greengrass returns connectivity information for all of the core devices where
        the client device can connect. For more information, see Connect client devices to core devices in the IoT
        Greengrass Version 2 Developer Guide.

        Args:
            thing_name: The name of the core device. This is also the name of the IoT thing.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ValidationException ``error`` is ``ValidationException |
                InternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.update_connectivity_info(thing_name, body=body, request_options=request_options)
        )

    def update_connectivity_info1(
        self,
        thing_name: str,
        *,
        body: (
            GreengrassThingsConnectivityInfoRequestUpdateConnectivityInfo
            | GreengrassThingsConnectivityInfoRequestUpdateConnectivityInfoDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GreengrassUpdateConnectivityInfoResponse:
        """Updates the connectivity information for the core. Any devices that belong to the group which has this core
        will receive this information in order to find the location of the core and connect to it.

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
            self._with_raw_response.update_connectivity_info1(thing_name, body=body, request_options=request_options)
        )

    def update_connector_definition(
        self,
        connector_definition_id: str,
        *,
        body: (
            GreengrassDefinitionConnectorsRequestUpdateConnectorDefinition
            | GreengrassDefinitionConnectorsRequestUpdateConnectorDefinitionDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates a connector definition.

        Args:
            connector_definition_id: The ID of the connector definition.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ``error`` is ``BadRequestException | RawError``."""
        return unwrap(
            self._with_raw_response.update_connector_definition(
                connector_definition_id, body=body, request_options=request_options
            ),
        )

    def update_core_definition(
        self,
        core_definition_id: str,
        *,
        body: (
            GreengrassDefinitionCoresRequestUpdateCoreDefinition
            | GreengrassDefinitionCoresRequestUpdateCoreDefinitionDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates a core definition.

        Args:
            core_definition_id: The ID of the core definition.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ``error`` is ``BadRequestException | RawError``."""
        return unwrap(
            self._with_raw_response.update_core_definition(
                core_definition_id, body=body, request_options=request_options
            ),
        )

    def update_device_definition(
        self,
        device_definition_id: str,
        *,
        body: (
            GreengrassDefinitionDevicesRequestUpdateDeviceDefinition
            | GreengrassDefinitionDevicesRequestUpdateDeviceDefinitionDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates a device definition.

        Args:
            device_definition_id: The ID of the device definition.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ``error`` is ``BadRequestException | RawError``."""
        return unwrap(
            self._with_raw_response.update_device_definition(
                device_definition_id, body=body, request_options=request_options
            ),
        )

    def update_function_definition(
        self,
        function_definition_id: str,
        *,
        body: (
            GreengrassDefinitionFunctionsRequestUpdateFunctionDefinition
            | GreengrassDefinitionFunctionsRequestUpdateFunctionDefinitionDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates a Lambda function definition.

        Args:
            function_definition_id: The ID of the Lambda function definition.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ``error`` is ``BadRequestException | RawError``."""
        return unwrap(
            self._with_raw_response.update_function_definition(
                function_definition_id, body=body, request_options=request_options
            ),
        )

    def update_group(
        self,
        group_id: str,
        *,
        body: GreengrassGroupsRequestUpdateGroup | GreengrassGroupsRequestUpdateGroupDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates a group.

        Args:
            group_id: The ID of the Greengrass group.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ``error`` is ``BadRequestException | RawError``."""
        return unwrap(self._with_raw_response.update_group(group_id, body=body, request_options=request_options))

    def update_logger_definition(
        self,
        logger_definition_id: str,
        *,
        body: (
            GreengrassDefinitionLoggersRequestUpdateLoggerDefinition
            | GreengrassDefinitionLoggersRequestUpdateLoggerDefinitionDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates a logger definition.

        Args:
            logger_definition_id: The ID of the logger definition.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ``error`` is ``BadRequestException | RawError``."""
        return unwrap(
            self._with_raw_response.update_logger_definition(
                logger_definition_id, body=body, request_options=request_options
            ),
        )

    def update_resource_definition(
        self,
        resource_definition_id: str,
        *,
        body: (
            GreengrassDefinitionResourcesRequestUpdateResourceDefinition
            | GreengrassDefinitionResourcesRequestUpdateResourceDefinitionDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates a resource definition.

        Args:
            resource_definition_id: The ID of the resource definition.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ``error`` is ``BadRequestException | RawError``."""
        return unwrap(
            self._with_raw_response.update_resource_definition(
                resource_definition_id, body=body, request_options=request_options
            ),
        )

    def update_subscription_definition(
        self,
        subscription_definition_id: str,
        *,
        body: (
            GreengrassDefinitionSubscriptionsRequestUpdateSubscriptionDefinition
            | GreengrassDefinitionSubscriptionsRequestUpdateSubscriptionDefinitionDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates a subscription definition.

        Args:
            subscription_definition_id: The ID of the subscription definition.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ``error`` is ``BadRequestException | RawError``."""
        return unwrap(
            self._with_raw_response.update_subscription_definition(
                subscription_definition_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> GreengrassWithRawResponse:
        return self._with_raw_response


class AsyncGreengrass:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncGreengrassWithRawResponse(client, server, auth)

    async def associate_service_role_to_account(
        self,
        *,
        body: GreengrassServiceroleRequest | GreengrassServiceroleRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> AssociateServiceRoleToAccountResponse:
        """Associates a Greengrass service role with IoT Greengrass for your Amazon Web Services account in this Amazon
        Web Services Region. IoT Greengrass uses this role to verify the identity of client devices and manage core
        device connectivity information. The role must include the AWSGreengrassResourceAccessRolePolicy managed policy
        or a custom policy that defines equivalent permissions for the IoT Greengrass features that you use. For more
        information, see Greengrass service role in the IoT Greengrass Version 2 Developer Guide.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ValidationException ``error`` is ``ValidationException |
                InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.associate_service_role_to_account(body=body, request_options=request_options)
        )

    async def batch_associate_client_device_with_core_device(
        self,
        core_device_thing_name: str,
        *,
        body: (
            GreengrassV2CoreDevicesAssociateClientDevicesRequest
            | GreengrassV2CoreDevicesAssociateClientDevicesRequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> BatchAssociateClientDeviceWithCoreDeviceResponse:
        """Associates a list of client devices with a core device. Use this API operation to specify which client
        devices can discover a core device through cloud discovery. With cloud discovery, client devices connect to IoT
        Greengrass to retrieve associated core devices' connectivity information and certificates. For more information,
        see Configure cloud discovery in the IoT Greengrass V2 Developer Guide. Client devices are local IoT devices
        that connect to and communicate with an IoT Greengrass core device over MQTT. You can connect client devices to
        a core device to sync MQTT messages and data to Amazon Web Services IoT Core and interact with client devices in
        Greengrass components. For more information, see Interact with local IoT devices in the IoT Greengrass V2
        Developer Guide.

        Args:
            core_device_thing_name: The name of the core device. This is also the name of the IoT thing.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.batch_associate_client_device_with_core_device(
                core_device_thing_name, body=body, request_options=request_options
            ),
        )

    async def batch_disassociate_client_device_from_core_device(
        self,
        core_device_thing_name: str,
        *,
        body: (
            GreengrassV2CoreDevicesDisassociateClientDevicesRequest
            | GreengrassV2CoreDevicesDisassociateClientDevicesRequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> BatchDisassociateClientDeviceFromCoreDeviceResponse:
        """Disassociates a list of client devices from a core device. After you disassociate a client device from a core
        device, the client device won't be able to use cloud discovery to retrieve the core device's connectivity
        information and certificates.

        Args:
            core_device_thing_name: The name of the core device. This is also the name of the IoT thing.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.batch_disassociate_client_device_from_core_device(
                core_device_thing_name, body=body, request_options=request_options
            ),
        )

    async def cancel_deployment(
        self, deployment_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> CancelDeploymentResponse:
        """Cancels a deployment. This operation cancels the deployment for devices that haven't yet received it. If a
        device already received the deployment, this operation doesn't change anything for that device.

        Args:
            deployment_id: The ID of the deployment.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(await self._with_raw_response.cancel_deployment(deployment_id, request_options=request_options))

    async def create_component_version(
        self,
        *,
        body: GreengrassV2CreateComponentVersionRequest | GreengrassV2CreateComponentVersionRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateComponentVersionResponse:
        """Creates a component. Components are software that run on Greengrass core devices. After you develop and test
        a component on your core device, you can use this operation to upload your component to IoT Greengrass. Then,
        you can deploy the component to other core devices. You can use this operation to do the following: Create
        components from recipes Create a component from a recipe, which is a file that defines the component's metadata,
        parameters, dependencies, lifecycle, artifacts, and platform capability. For more information, see IoT
        Greengrass component recipe reference in the IoT Greengrass V2 Developer Guide. To create a component from a
        recipe, specify inlineRecipe when you call this operation. Create components from Lambda functions Create a
        component from an Lambda function that runs on IoT Greengrass. This creates a recipe and artifacts from the
        Lambda function's deployment package. You can use this operation to migrate Lambda functions from IoT Greengrass
        V1 to IoT Greengrass V2. This function accepts Lambda functions in all supported versions of Python, Node.js,
        and Java runtimes. IoT Greengrass doesn't apply any additional restrictions on deprecated Lambda runtime versi

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException RequestAlreadyInProgressException;
                ValidationException ServiceQuotaExceededException ThrottlingException ``error`` is
                ``RequestAlreadyInProgressException | ServiceQuotaExceededException | AccessDeniedException |
                ConflictException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.create_component_version(body=body, request_options=request_options)
        )

    async def create_connector_definition(
        self,
        *,
        x_amzn_client_token: str | None = None,
        body: GreengrassDefinitionConnectorsRequest | GreengrassDefinitionConnectorsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateConnectorDefinitionResponse:
        """Creates a connector definition. You may provide the initial version of the connector definition now or use
        ''CreateConnectorDefinitionVersion'' at a later time.

        Args:
            x_amzn_client_token: A client token used to correlate requests and responses.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ``error`` is ``BadRequestException | RawError``."""
        return unwrap(
            await self._with_raw_response.create_connector_definition(
                x_amzn_client_token=x_amzn_client_token, body=body, request_options=request_options
            ),
        )

    async def create_core_definition(
        self,
        *,
        x_amzn_client_token: str | None = None,
        body: GreengrassDefinitionCoresRequest | GreengrassDefinitionCoresRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateCoreDefinitionResponse:
        """Creates a core definition. You may provide the initial version of the core definition now or use
        ''CreateCoreDefinitionVersion'' at a later time. Greengrass groups must each contain exactly one Greengrass
        core.

        Args:
            x_amzn_client_token: A client token used to correlate requests and responses.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ``error`` is ``BadRequestException | RawError``."""
        return unwrap(
            await self._with_raw_response.create_core_definition(
                x_amzn_client_token=x_amzn_client_token, body=body, request_options=request_options
            ),
        )

    async def create_deployment(
        self,
        *,
        body: GreengrassV2DeploymentsRequest | GreengrassV2DeploymentsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateDeploymentResponse:
        """Creates a continuous deployment for a target, which is a Greengrass core device or group of core devices.
        When you add a new core device to a group of core devices that has a deployment, IoT Greengrass deploys that
        group's deployment to the new device. You can define one deployment for each target. When you create a new
        deployment for a target that has an existing deployment, you replace the previous deployment. IoT Greengrass
        applies the new deployment to the target devices. Every deployment has a revision number that indicates how many
        deployment revisions you define for a target. Use this operation to create a new revision of an existing
        deployment. For more information, see the Create deployments in the IoT Greengrass V2 Developer Guide.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException RequestAlreadyInProgressException;
                ValidationException ResourceNotFoundException ThrottlingException ``error`` is
                ``RequestAlreadyInProgressException | AccessDeniedException | ResourceNotFoundException |
                ConflictException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.create_deployment(body=body, request_options=request_options))

    async def create_device_definition(
        self,
        *,
        x_amzn_client_token: str | None = None,
        body: GreengrassDefinitionDevicesRequest | GreengrassDefinitionDevicesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateDeviceDefinitionResponse:
        """Creates a device definition. You may provide the initial version of the device definition now or use
        ''CreateDeviceDefinitionVersion'' at a later time.

        Args:
            x_amzn_client_token: A client token used to correlate requests and responses.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ``error`` is ``BadRequestException | RawError``."""
        return unwrap(
            await self._with_raw_response.create_device_definition(
                x_amzn_client_token=x_amzn_client_token, body=body, request_options=request_options
            ),
        )

    async def create_function_definition(
        self,
        *,
        x_amzn_client_token: str | None = None,
        body: GreengrassDefinitionFunctionsRequest | GreengrassDefinitionFunctionsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateFunctionDefinitionResponse:
        """Creates a Lambda function definition which contains a list of Lambda functions and their configurations to be
        used in a group. You can create an initial version of the definition by providing a list of Lambda functions and
        their configurations now, or use ''CreateFunctionDefinitionVersion'' later.

        Args:
            x_amzn_client_token: A client token used to correlate requests and responses.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ``error`` is ``BadRequestException | RawError``."""
        return unwrap(
            await self._with_raw_response.create_function_definition(
                x_amzn_client_token=x_amzn_client_token, body=body, request_options=request_options
            ),
        )

    async def create_group(
        self,
        *,
        x_amzn_client_token: str | None = None,
        body: GreengrassGroupsRequest | GreengrassGroupsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateGroupResponse:
        """Creates a group. You may provide the initial version of the group or use ''CreateGroupVersion'' at a later
        time. Tip: You can use the ''gg_group_setup'' package (https://github.com/awslabs/aws-greengrass-group-setup) as
        a library or command-line application to create and deploy Greengrass groups.

        Args:
            x_amzn_client_token: A client token used to correlate requests and responses.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ``error`` is ``BadRequestException | RawError``."""
        return unwrap(
            await self._with_raw_response.create_group(
                x_amzn_client_token=x_amzn_client_token, body=body, request_options=request_options
            ),
        )

    async def create_logger_definition(
        self,
        *,
        x_amzn_client_token: str | None = None,
        body: GreengrassDefinitionLoggersRequest | GreengrassDefinitionLoggersRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateLoggerDefinitionResponse:
        """Creates a logger definition. You may provide the initial version of the logger definition now or use
        ''CreateLoggerDefinitionVersion'' at a later time.

        Args:
            x_amzn_client_token: A client token used to correlate requests and responses.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ``error`` is ``BadRequestException | RawError``."""
        return unwrap(
            await self._with_raw_response.create_logger_definition(
                x_amzn_client_token=x_amzn_client_token, body=body, request_options=request_options
            ),
        )

    async def create_resource_definition(
        self,
        *,
        x_amzn_client_token: str | None = None,
        body: GreengrassDefinitionResourcesRequest | GreengrassDefinitionResourcesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateResourceDefinitionResponse:
        """Creates a resource definition which contains a list of resources to be used in a group. You can create an
        initial version of the definition by providing a list of resources now, or use
        ''CreateResourceDefinitionVersion'' later.

        Args:
            x_amzn_client_token: A client token used to correlate requests and responses.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ``error`` is ``BadRequestException | RawError``."""
        return unwrap(
            await self._with_raw_response.create_resource_definition(
                x_amzn_client_token=x_amzn_client_token, body=body, request_options=request_options
            ),
        )

    async def create_software_update_job(
        self,
        *,
        x_amzn_client_token: str | None = None,
        body: GreengrassUpdatesRequest | GreengrassUpdatesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateSoftwareUpdateJobResponse:
        """Creates a software update for a core or group of cores (specified as an IoT thing group.) Use this to update
        the OTA Agent as well as the Greengrass core software. It makes use of the IoT Jobs feature which provides
        additional commands to manage a Greengrass core software update job.

        Args:
            x_amzn_client_token: A client token used to correlate requests and responses.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(
            await self._with_raw_response.create_software_update_job(
                x_amzn_client_token=x_amzn_client_token, body=body, request_options=request_options
            ),
        )

    async def create_subscription_definition(
        self,
        *,
        x_amzn_client_token: str | None = None,
        body: GreengrassDefinitionSubscriptionsRequest | GreengrassDefinitionSubscriptionsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateSubscriptionDefinitionResponse:
        """Creates a subscription definition. You may provide the initial version of the subscription definition now or
        use ''CreateSubscriptionDefinitionVersion'' at a later time.

        Args:
            x_amzn_client_token: A client token used to correlate requests and responses.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ``error`` is ``BadRequestException | RawError``."""
        return unwrap(
            await self._with_raw_response.create_subscription_definition(
                x_amzn_client_token=x_amzn_client_token, body=body, request_options=request_options
            ),
        )

    async def delete_component(self, arn: str, *, request_options: AsyncRequestOptionsOrDict | None = None) -> str:
        """Deletes a version of a component from IoT Greengrass. This operation deletes the component's recipe and
        artifacts. As a result, deployments that refer to this component version will fail. If you have deployments that
        use this component version, you can remove the component from the deployment or update the deployment to use a
        valid version.

        Args:
            arn: The ARN of the component version.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(await self._with_raw_response.delete_component(arn, request_options=request_options))

    async def delete_connector_definition(
        self, connector_definition_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes a connector definition.

        Args:
            connector_definition_id: The ID of the connector definition.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ``error`` is ``BadRequestException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_connector_definition(
                connector_definition_id, request_options=request_options
            ),
        )

    async def delete_core_definition(
        self, core_definition_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes a core definition.

        Args:
            core_definition_id: The ID of the core definition.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ``error`` is ``BadRequestException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_core_definition(core_definition_id, request_options=request_options)
        )

    async def delete_core_device(
        self, core_device_thing_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> str:
        """Deletes a Greengrass core device, which is an IoT thing. This operation removes the core device from the list
        of core devices. This operation doesn't delete the IoT thing. For more information about how to delete the IoT
        thing, see DeleteThing in the IoT API Reference.

        Args:
            core_device_thing_name: The name of the core device. This is also the name of the IoT thing.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.delete_core_device(core_device_thing_name, request_options=request_options)
        )

    async def delete_deployment(
        self, deployment_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> str:
        """Deletes a deployment. To delete an active deployment, you must first cancel it. For more information, see
        CancelDeployment. Deleting a deployment doesn't affect core devices that run that deployment, because core
        devices store the deployment's configuration on the device. Additionally, core devices can roll back to a
        previous deployment that has been deleted.

        Args:
            deployment_id: The ID of the deployment.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(await self._with_raw_response.delete_deployment(deployment_id, request_options=request_options))

    async def delete_device_definition(
        self, device_definition_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes a device definition.

        Args:
            device_definition_id: The ID of the device definition.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ``error`` is ``BadRequestException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_device_definition(
                device_definition_id, request_options=request_options
            ),
        )

    async def delete_function_definition(
        self, function_definition_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes a Lambda function definition.

        Args:
            function_definition_id: The ID of the Lambda function definition.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ``error`` is ``BadRequestException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_function_definition(
                function_definition_id, request_options=request_options
            ),
        )

    async def delete_group(
        self, group_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes a group.

        Args:
            group_id: The ID of the Greengrass group.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ``error`` is ``BadRequestException | RawError``."""
        return unwrap(await self._with_raw_response.delete_group(group_id, request_options=request_options))

    async def delete_logger_definition(
        self, logger_definition_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes a logger definition.

        Args:
            logger_definition_id: The ID of the logger definition.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ``error`` is ``BadRequestException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_logger_definition(
                logger_definition_id, request_options=request_options
            ),
        )

    async def delete_resource_definition(
        self, resource_definition_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes a resource definition.

        Args:
            resource_definition_id: The ID of the resource definition.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ``error`` is ``BadRequestException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_resource_definition(
                resource_definition_id, request_options=request_options
            ),
        )

    async def delete_subscription_definition(
        self, subscription_definition_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Deletes a subscription definition.

        Args:
            subscription_definition_id: The ID of the subscription definition.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ``error`` is ``BadRequestException | RawError``."""
        return unwrap(
            await self._with_raw_response.delete_subscription_definition(
                subscription_definition_id, request_options=request_options
            ),
        )

    async def describe_component(
        self, arn: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DescribeComponentResponse:
        """Retrieves metadata for a version of a component.

        Args:
            arn: The ARN of the component version.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.describe_component(arn, request_options=request_options))

    async def disassociate_service_role_from_account(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DisassociateServiceRoleFromAccountResponse:
        """Disassociates the Greengrass service role from IoT Greengrass for your Amazon Web Services account in this
        Amazon Web Services Region. Without a service role, IoT Greengrass can't verify the identity of client devices
        or manage core device connectivity information. For more information, see Greengrass service role in the IoT
        Greengrass Version 2 Developer Guide.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ``error`` is ``InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.disassociate_service_role_from_account(request_options=request_options)
        )

    async def get_component(
        self,
        arn: str,
        *,
        recipe_output_format: RecipeOutputFormatGetComponentOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetComponentResponse:
        """Gets the recipe for a version of a component.

        Args:
            arn: The ARN of the component version.
            recipe_output_format: The format of the recipe.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_component(
                arn, recipe_output_format=recipe_output_format, request_options=request_options
            ),
        )

    async def get_component_version_artifact(
        self,
        arn: str,
        artifact_name: str,
        *,
        s3_endpoint_type: S3EndpointTypeOrStr | None = None,
        x_amz_iot_endpoint_type: XAmzIotEndpointTypeOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetComponentVersionArtifactResponse:
        """Gets the pre-signed URL to download a public or a Lambda component artifact. Core devices call this operation
        to identify the URL that they can use to download an artifact to install.

        Args:
            arn: The ARN of the component version. Specify the ARN of a public or a Lambda component version.
            artifact_name: The name of the artifact. You can use the GetComponent operation to download the component
                recipe, which includes the URI of the artifact. The artifact name is the section of the URI after the
                scheme. For example, in the artifact URI greengrass:SomeArtifact.zip, the artifact name is
                SomeArtifact.zip.
            s3_endpoint_type: Specifies the endpoint to use when getting Amazon S3 pre-signed URLs. All Amazon Web
                Services Regions except US East (N. Virginia) use REGIONAL in all cases. In the US East (N. Virginia)
                Region the default is GLOBAL, but you can change it to REGIONAL with this parameter.
            x_amz_iot_endpoint_type: Determines if the Amazon S3 URL returned is a FIPS pre-signed URL endpoint. Specify
                fips if you want the returned Amazon S3 pre-signed URL to point to an Amazon S3 FIPS endpoint. If you
                don't specify a value, the default is standard.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_component_version_artifact(
                arn,
                artifact_name,
                s3_endpoint_type=s3_endpoint_type,
                x_amz_iot_endpoint_type=x_amz_iot_endpoint_type,
                request_options=request_options,
            ),
        )

    async def get_connectivity_info(
        self, thing_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetConnectivityInfoResponse:
        """Retrieves connectivity information for a Greengrass core device. Connectivity information includes endpoints
        and ports where client devices can connect to an MQTT broker on the core device. When a client device calls the
        IoT Greengrass discovery API, IoT Greengrass returns connectivity information for all of the core devices where
        the client device can connect. For more information, see Connect client devices to core devices in the IoT
        Greengrass Version 2 Developer Guide.

        Args:
            thing_name: The name of the core device. This is also the name of the IoT thing.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ValidationException ``error`` is ``ValidationException |
                InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.get_connectivity_info(thing_name, request_options=request_options))

    async def get_connectivity_info1(
        self, thing_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GreengrassGetConnectivityInfoResponse:
        """Retrieves the connectivity information for a core.

        Args:
            thing_name: The thing name.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException InternalServerErrorException ``error`` is ``BadRequestException |
                InternalServerErrorException | RawError``."""
        return unwrap(await self._with_raw_response.get_connectivity_info1(thing_name, request_options=request_options))

    async def get_connector_definition(
        self, connector_definition_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetConnectorDefinitionResponse:
        """Retrieves information about a connector definition.

        Args:
            connector_definition_id: The ID of the connector definition.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ``error`` is ``BadRequestException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_connector_definition(
                connector_definition_id, request_options=request_options
            ),
        )

    async def get_core_definition(
        self, core_definition_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetCoreDefinitionResponse:
        """Retrieves information about a core definition version.

        Args:
            core_definition_id: The ID of the core definition.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ``error`` is ``BadRequestException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_core_definition(core_definition_id, request_options=request_options)
        )

    async def get_core_device(
        self, core_device_thing_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetCoreDeviceResponse:
        """Retrieves metadata for a Greengrass core device. IoT Greengrass relies on individual devices to send status
        updates to the Amazon Web Services Cloud. If the IoT Greengrass Core software isn't running on the device, or if
        device isn't connected to the Amazon Web Services Cloud, then the reported status of that device might not
        reflect its current status. The status timestamp indicates when the device status was last updated. Core devices
        send status updates at the following times: When the IoT Greengrass Core software starts When the core device
        receives a deployment from the Amazon Web Services Cloud When the status of any component on the core device
        becomes BROKEN At a regular interval that you can configure, which defaults to 24 hours For IoT Greengrass Core
        v2.7.0, the core device sends status updates upon local deployment and cloud deployment

        Args:
            core_device_thing_name: The name of the core device. This is also the name of the IoT thing.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_core_device(core_device_thing_name, request_options=request_options)
        )

    async def get_deployment(
        self, deployment_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetDeploymentResponse:
        """Gets a deployment. Deployments define the components that run on Greengrass core devices.

        Args:
            deployment_id: The ID of the deployment.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.get_deployment(deployment_id, request_options=request_options))

    async def get_device_definition(
        self, device_definition_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetDeviceDefinitionResponse:
        """Retrieves information about a device definition.

        Args:
            device_definition_id: The ID of the device definition.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ``error`` is ``BadRequestException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_device_definition(device_definition_id, request_options=request_options)
        )

    async def get_function_definition(
        self, function_definition_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetFunctionDefinitionResponse:
        """Retrieves information about a Lambda function definition, including its creation time and latest version.

        Args:
            function_definition_id: The ID of the Lambda function definition.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ``error`` is ``BadRequestException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_function_definition(
                function_definition_id, request_options=request_options
            ),
        )

    async def get_group(
        self, group_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetGroupResponse:
        """Retrieves information about a group.

        Args:
            group_id: The ID of the Greengrass group.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ``error`` is ``BadRequestException | RawError``."""
        return unwrap(await self._with_raw_response.get_group(group_id, request_options=request_options))

    async def get_logger_definition(
        self, logger_definition_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetLoggerDefinitionResponse:
        """Retrieves information about a logger definition.

        Args:
            logger_definition_id: The ID of the logger definition.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ``error`` is ``BadRequestException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_logger_definition(logger_definition_id, request_options=request_options)
        )

    async def get_resource_definition(
        self, resource_definition_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetResourceDefinitionResponse:
        """Retrieves information about a resource definition, including its creation time and latest version.

        Args:
            resource_definition_id: The ID of the resource definition.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ``error`` is ``BadRequestException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_resource_definition(
                resource_definition_id, request_options=request_options
            ),
        )

    async def get_service_role_for_account(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetServiceRoleForAccountResponse:
        """Gets the service role associated with IoT Greengrass for your Amazon Web Services account in this Amazon Web
        Services Region. IoT Greengrass uses this role to verify the identity of client devices and manage core device
        connectivity information. For more information, see Greengrass service role in the IoT Greengrass Version 2
        Developer Guide.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ``error`` is ``InternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.get_service_role_for_account(request_options=request_options))

    async def get_subscription_definition(
        self, subscription_definition_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetSubscriptionDefinitionResponse:
        """Retrieves information about a subscription definition.

        Args:
            subscription_definition_id: The ID of the subscription definition.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ``error`` is ``BadRequestException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_subscription_definition(
                subscription_definition_id, request_options=request_options
            ),
        )

    async def list_bulk_deployments(
        self,
        *,
        max_results: str | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListBulkDeploymentsResponse:
        """Returns a list of bulk deployments.

        Args:
            max_results: The maximum number of results to be returned per request.
            next_token: The token for the next set of results, or ''null'' if there are no additional results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ``error`` is ``BadRequestException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_bulk_deployments(
                max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    async def list_client_devices_associated_with_core_device(
        self,
        core_device_thing_name: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListClientDevicesAssociatedWithCoreDeviceResponse:
        """Retrieves a paginated list of client devices that are associated with a core device.

        Args:
            core_device_thing_name: The name of the core device. This is also the name of the IoT thing.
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
            await self._with_raw_response.list_client_devices_associated_with_core_device(
                core_device_thing_name, max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    async def list_component_versions(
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
            await self._with_raw_response.list_component_versions(
                arn, max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    async def list_components(
        self,
        *,
        scope: ScopeOrStr | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListComponentsResponse:
        """Retrieves a paginated list of component summaries. This list includes components that you have permission to
        view.

        Args:
            scope: The scope of the components to list. Default: PRIVATE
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
            await self._with_raw_response.list_components(
                scope=scope, max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    async def list_connector_definitions(
        self,
        *,
        max_results: str | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListConnectorDefinitionsResponse:
        """Retrieves a list of connector definitions.

        Args:
            max_results: The maximum number of results to be returned per request.
            next_token: The token for the next set of results, or ''null'' if there are no additional results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.list_connector_definitions(
                max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    async def list_core_definitions(
        self,
        *,
        max_results: str | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListCoreDefinitionsResponse:
        """Retrieves a list of core definitions.

        Args:
            max_results: The maximum number of results to be returned per request.
            next_token: The token for the next set of results, or ''null'' if there are no additional results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.list_core_definitions(
                max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    async def list_core_devices(
        self,
        *,
        thing_group_arn: str | None = None,
        status: StatusListCoreDevicesOrStr | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        runtime: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListCoreDevicesResponse:
        """Retrieves a paginated list of Greengrass core devices. IoT Greengrass relies on individual devices to send
        status updates to the Amazon Web Services Cloud. If the IoT Greengrass Core software isn't running on the
        device, or if device isn't connected to the Amazon Web Services Cloud, then the reported status of that device
        might not reflect its current status. The status timestamp indicates when the device status was last updated.
        Core devices send status updates at the following times: When the IoT Greengrass Core software starts When the
        core device receives a deployment from the Amazon Web Services Cloud For Greengrass nucleus 2.12.2 and earlier,
        the core device sends status updates when the status of any component on the core device becomes ERRORED or
        BROKEN. For Greengrass nucleus 2.12.3 and later, the core device sends status updates when the status of any
        component on the core device becomes ERRORED, BROKEN, RUNNING, or FINISHED. At a regular interval that you can
        configure, which defaults to 24 hours For IoT Greengrass Core v2.7.0, the core device sends status updates upon
        local deployment and cloud deployment

        Args:
            thing_group_arn: The ARN of the IoT thing group by which to filter. If you specify this parameter, the list
                includes only core devices that have successfully deployed a deployment that targets the thing group.
                When you remove a core device from a thing group, the list continues to include that core device.
            status: The core device status by which to filter. If you specify this parameter, the list includes only
                core devices that have this status. Choose one of the following options: HEALTHY – The IoT Greengrass
                Core software and all components run on the core device without issue. UNHEALTHY – The IoT Greengrass
                Core software or a component is in a failed state on the core device.
            max_results: The maximum number of results to be returned per paginated request.
            next_token: The token to be used for the next set of paginated results.
            runtime: The runtime to be used by the core device. The runtime can be: aws_nucleus_classic aws_nucleus_lite
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.list_core_devices(
                thing_group_arn=thing_group_arn,
                status=status,
                max_results=max_results,
                next_token=next_token,
                runtime=runtime,
                request_options=request_options,
            ),
        )

    async def list_deployments(
        self,
        *,
        target_arn: str | None = None,
        history_filter: HistoryFilterOrStr | None = None,
        parent_target_arn: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListDeploymentsResponse:
        """Retrieves a paginated list of deployments.

        Args:
            target_arn: The ARN of the target IoT thing or thing group.
            history_filter: The filter for the list of deployments. Choose one of the following options: ALL – The list
                includes all deployments. LATEST_ONLY – The list includes only the latest revision of each deployment.
                Default: LATEST_ONLY
            parent_target_arn: The parent deployment's target ARN within a subdeployment.
            max_results: The maximum number of results to be returned per paginated request. Default: 50
            next_token: The token to be used for the next set of paginated results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``ValidationException | AccessDeniedException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.list_deployments(
                target_arn=target_arn,
                history_filter=history_filter,
                parent_target_arn=parent_target_arn,
                max_results=max_results,
                next_token=next_token,
                request_options=request_options,
            ),
        )

    async def list_device_definitions(
        self,
        *,
        max_results: str | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListDeviceDefinitionsResponse:
        """Retrieves a list of device definitions.

        Args:
            max_results: The maximum number of results to be returned per request.
            next_token: The token for the next set of results, or ''null'' if there are no additional results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.list_device_definitions(
                max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    async def list_effective_deployments(
        self,
        core_device_thing_name: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListEffectiveDeploymentsResponse:
        """Retrieves a paginated list of deployment jobs that IoT Greengrass sends to Greengrass core devices.

        Args:
            core_device_thing_name: The name of the core device. This is also the name of the IoT thing.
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
            await self._with_raw_response.list_effective_deployments(
                core_device_thing_name, max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    async def list_function_definitions(
        self,
        *,
        max_results: str | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListFunctionDefinitionsResponse:
        """Retrieves a list of Lambda function definitions.

        Args:
            max_results: The maximum number of results to be returned per request.
            next_token: The token for the next set of results, or ''null'' if there are no additional results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.list_function_definitions(
                max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    async def list_groups(
        self,
        *,
        max_results: str | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListGroupsResponse:
        """Retrieves a list of groups.

        Args:
            max_results: The maximum number of results to be returned per request.
            next_token: The token for the next set of results, or ''null'' if there are no additional results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.list_groups(
                max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    async def list_installed_components(
        self,
        core_device_thing_name: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        topology_filter: TopologyFilterOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListInstalledComponentsResponse:
        """Retrieves a paginated list of the components that a Greengrass core device runs. By default, this list
        doesn't include components that are deployed as dependencies of other components. To include dependencies in the
        response, set the topologyFilter parameter to ALL. IoT Greengrass relies on individual devices to send status
        updates to the Amazon Web Services Cloud. If the IoT Greengrass Core software isn't running on the device, or if
        device isn't connected to the Amazon Web Services Cloud, then the reported status of that device might not
        reflect its current status. The status timestamp indicates when the device status was last updated. Core devices
        send status updates at the following times: When the IoT Greengrass Core software starts When the core device
        receives a deployment from the Amazon Web Services Cloud When the status of any component on the core device
        becomes BROKEN At a regular interval that you can configure, which defaults to 24 hours For IoT Greengrass Core
        v2.7.0, the core device sends status updates upon local deployment and cloud deployment

        Args:
            core_device_thing_name: The name of the core device. This is also the name of the IoT thing.
            max_results: The maximum number of results to be returned per paginated request.
            next_token: The token to be used for the next set of paginated results.
            topology_filter: The filter for the list of components. Choose from the following options: ALL – The list
                includes all components installed on the core device. ROOT – The list includes only root components,
                which are components that you specify in a deployment. When you choose this option, the list doesn't
                include components that the core device installs as dependencies of other components. Default: ROOT
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ThrottlingException | InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_installed_components(
                core_device_thing_name,
                max_results=max_results,
                next_token=next_token,
                topology_filter=topology_filter,
                request_options=request_options,
            ),
        )

    async def list_logger_definitions(
        self,
        *,
        max_results: str | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListLoggerDefinitionsResponse:
        """Retrieves a list of logger definitions.

        Args:
            max_results: The maximum number of results to be returned per request.
            next_token: The token for the next set of results, or ''null'' if there are no additional results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.list_logger_definitions(
                max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    async def list_resource_definitions(
        self,
        *,
        max_results: str | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListResourceDefinitionsResponse:
        """Retrieves a list of resource definitions.

        Args:
            max_results: The maximum number of results to be returned per request.
            next_token: The token for the next set of results, or ''null'' if there are no additional results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.list_resource_definitions(
                max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    async def list_subscription_definitions(
        self,
        *,
        max_results: str | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListSubscriptionDefinitionsResponse:
        """Retrieves a list of subscription definitions.

        Args:
            max_results: The maximum number of results to be returned per request.
            next_token: The token for the next set of results, or ''null'' if there are no additional results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.list_subscription_definitions(
                max_results=max_results, next_token=next_token, request_options=request_options
            ),
        )

    async def resolve_component_candidates(
        self,
        *,
        body: (
            GreengrassV2ResolveComponentCandidatesRequest | GreengrassV2ResolveComponentCandidatesRequestDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ResolveComponentCandidatesResponse:
        """Retrieves a list of components that meet the component, version, and platform requirements of a deployment.
        Greengrass core devices call this operation when they receive a deployment to identify the components to
        install. This operation identifies components that meet all dependency requirements for a deployment. If the
        requirements conflict, then this operation returns an error and the deployment fails. For example, this occurs
        if component A requires version >2.0.0 and component B requires version of a component dependency. When you
        specify the component candidates to resolve, IoT Greengrass compares each component's digest from the core
        device with the component's digest in the Amazon Web Services Cloud. If the digests don't match, then IoT
        Greengrass specifies to use the version from the Amazon Web Services Cloud. To use this operation, you must use
        the data plane API endpoint and authenticate with an IoT device certificate. For more information, see IoT
        Greengrass endpoints and quotas.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``ValidationException | AccessDeniedException |
                ResourceNotFoundException | ConflictException | ThrottlingException | InternalServerException |
                RawError``."""
        return unwrap(
            await self._with_raw_response.resolve_component_candidates(body=body, request_options=request_options)
        )

    async def start_bulk_deployment(
        self,
        *,
        x_amzn_client_token: str | None = None,
        body: GreengrassBulkDeploymentsRequest | GreengrassBulkDeploymentsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> StartBulkDeploymentResponse:
        """Deploys multiple groups in one operation. This action starts the bulk deployment of a specified set of group
        versions. Each group version deployment will be triggered with an adaptive rate that has a fixed upper limit. We
        recommend that you include an ''X-Amzn-Client-Token'' token in every ''StartBulkDeployment'' request. These
        requests are idempotent with respect to the token and the request parameters.

        Args:
            x_amzn_client_token: A client token used to correlate requests and responses.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ``error`` is ``BadRequestException | RawError``."""
        return unwrap(
            await self._with_raw_response.start_bulk_deployment(
                x_amzn_client_token=x_amzn_client_token, body=body, request_options=request_options
            ),
        )

    async def update_connectivity_info(
        self,
        thing_name: str,
        *,
        body: GreengrassThingsConnectivityInfoRequest | GreengrassThingsConnectivityInfoRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> UpdateConnectivityInfoResponse:
        """Updates connectivity information for a Greengrass core device. Connectivity information includes endpoints
        and ports where client devices can connect to an MQTT broker on the core device. When a client device calls the
        IoT Greengrass discovery API, IoT Greengrass returns connectivity information for all of the core devices where
        the client device can connect. For more information, see Connect client devices to core devices in the IoT
        Greengrass Version 2 Developer Guide.

        Args:
            thing_name: The name of the core device. This is also the name of the IoT thing.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ValidationException ``error`` is ``ValidationException |
                InternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.update_connectivity_info(
                thing_name, body=body, request_options=request_options
            ),
        )

    async def update_connectivity_info1(
        self,
        thing_name: str,
        *,
        body: (
            GreengrassThingsConnectivityInfoRequestUpdateConnectivityInfo
            | GreengrassThingsConnectivityInfoRequestUpdateConnectivityInfoDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GreengrassUpdateConnectivityInfoResponse:
        """Updates the connectivity information for the core. Any devices that belong to the group which has this core
        will receive this information in order to find the location of the core and connect to it.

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
            await self._with_raw_response.update_connectivity_info1(
                thing_name, body=body, request_options=request_options
            ),
        )

    async def update_connector_definition(
        self,
        connector_definition_id: str,
        *,
        body: (
            GreengrassDefinitionConnectorsRequestUpdateConnectorDefinition
            | GreengrassDefinitionConnectorsRequestUpdateConnectorDefinitionDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates a connector definition.

        Args:
            connector_definition_id: The ID of the connector definition.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ``error`` is ``BadRequestException | RawError``."""
        return unwrap(
            await self._with_raw_response.update_connector_definition(
                connector_definition_id, body=body, request_options=request_options
            ),
        )

    async def update_core_definition(
        self,
        core_definition_id: str,
        *,
        body: (
            GreengrassDefinitionCoresRequestUpdateCoreDefinition
            | GreengrassDefinitionCoresRequestUpdateCoreDefinitionDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates a core definition.

        Args:
            core_definition_id: The ID of the core definition.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ``error`` is ``BadRequestException | RawError``."""
        return unwrap(
            await self._with_raw_response.update_core_definition(
                core_definition_id, body=body, request_options=request_options
            ),
        )

    async def update_device_definition(
        self,
        device_definition_id: str,
        *,
        body: (
            GreengrassDefinitionDevicesRequestUpdateDeviceDefinition
            | GreengrassDefinitionDevicesRequestUpdateDeviceDefinitionDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates a device definition.

        Args:
            device_definition_id: The ID of the device definition.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ``error`` is ``BadRequestException | RawError``."""
        return unwrap(
            await self._with_raw_response.update_device_definition(
                device_definition_id, body=body, request_options=request_options
            ),
        )

    async def update_function_definition(
        self,
        function_definition_id: str,
        *,
        body: (
            GreengrassDefinitionFunctionsRequestUpdateFunctionDefinition
            | GreengrassDefinitionFunctionsRequestUpdateFunctionDefinitionDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates a Lambda function definition.

        Args:
            function_definition_id: The ID of the Lambda function definition.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ``error`` is ``BadRequestException | RawError``."""
        return unwrap(
            await self._with_raw_response.update_function_definition(
                function_definition_id, body=body, request_options=request_options
            ),
        )

    async def update_group(
        self,
        group_id: str,
        *,
        body: GreengrassGroupsRequestUpdateGroup | GreengrassGroupsRequestUpdateGroupDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates a group.

        Args:
            group_id: The ID of the Greengrass group.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ``error`` is ``BadRequestException | RawError``."""
        return unwrap(await self._with_raw_response.update_group(group_id, body=body, request_options=request_options))

    async def update_logger_definition(
        self,
        logger_definition_id: str,
        *,
        body: (
            GreengrassDefinitionLoggersRequestUpdateLoggerDefinition
            | GreengrassDefinitionLoggersRequestUpdateLoggerDefinitionDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates a logger definition.

        Args:
            logger_definition_id: The ID of the logger definition.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ``error`` is ``BadRequestException | RawError``."""
        return unwrap(
            await self._with_raw_response.update_logger_definition(
                logger_definition_id, body=body, request_options=request_options
            ),
        )

    async def update_resource_definition(
        self,
        resource_definition_id: str,
        *,
        body: (
            GreengrassDefinitionResourcesRequestUpdateResourceDefinition
            | GreengrassDefinitionResourcesRequestUpdateResourceDefinitionDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates a resource definition.

        Args:
            resource_definition_id: The ID of the resource definition.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ``error`` is ``BadRequestException | RawError``."""
        return unwrap(
            await self._with_raw_response.update_resource_definition(
                resource_definition_id, body=body, request_options=request_options
            ),
        )

    async def update_subscription_definition(
        self,
        subscription_definition_id: str,
        *,
        body: (
            GreengrassDefinitionSubscriptionsRequestUpdateSubscriptionDefinition
            | GreengrassDefinitionSubscriptionsRequestUpdateSubscriptionDefinitionDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Updates a subscription definition.

        Args:
            subscription_definition_id: The ID of the subscription definition.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: BadRequestException ``error`` is ``BadRequestException | RawError``."""
        return unwrap(
            await self._with_raw_response.update_subscription_definition(
                subscription_definition_id, body=body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncGreengrassWithRawResponse:
        return self._with_raw_response


class GreengrassWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def associate_service_role_to_account(
        self,
        *,
        body: GreengrassServiceroleRequest | GreengrassServiceroleRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[AssociateServiceRoleToAccountResponse, AssociateServiceRoleToAccountErrorBody]:
        """Associates a Greengrass service role with IoT Greengrass for your Amazon Web Services account in this Amazon
        Web Services Region. IoT Greengrass uses this role to verify the identity of client devices and manage core
        device connectivity information. The role must include the AWSGreengrassResourceAccessRolePolicy managed policy
        or a custom policy that defines equivalent permissions for the IoT Greengrass features that you use. For more
        information, see Greengrass service role in the IoT Greengrass Version 2 Developer Guide.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/greengrass/servicerole"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GreengrassServiceroleRequest | GreengrassServiceroleRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[AssociateServiceRoleToAccountResponse],
            error_mapper=associate_service_role_to_account_error_mapper,
            request_options=request_options,
        )

    def batch_associate_client_device_with_core_device(
        self,
        core_device_thing_name: str,
        *,
        body: (
            GreengrassV2CoreDevicesAssociateClientDevicesRequest
            | GreengrassV2CoreDevicesAssociateClientDevicesRequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[BatchAssociateClientDeviceWithCoreDeviceResponse, BatchAssociateClientDeviceWithCoreDeviceErrorBody]:
        """Associates a list of client devices with a core device. Use this API operation to specify which client
        devices can discover a core device through cloud discovery. With cloud discovery, client devices connect to IoT
        Greengrass to retrieve associated core devices' connectivity information and certificates. For more information,
        see Configure cloud discovery in the IoT Greengrass V2 Developer Guide. Client devices are local IoT devices
        that connect to and communicate with an IoT Greengrass core device over MQTT. You can connect client devices to
        a core device to sync MQTT messages and data to Amazon Web Services IoT Core and interact with client devices in
        Greengrass components. For more information, see Interact with local IoT devices in the IoT Greengrass V2
        Developer Guide.

        Args:
            core_device_thing_name: The name of the core device. This is also the name of the IoT thing.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default(
                "/greengrass/v2/coreDevices/{coreDeviceThingName}/associateClientDevices"
            ),
            path_params=[param[str]("coreDeviceThingName", core_device_thing_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    GreengrassV2CoreDevicesAssociateClientDevicesRequest
                    | GreengrassV2CoreDevicesAssociateClientDevicesRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[BatchAssociateClientDeviceWithCoreDeviceResponse],
            error_mapper=batch_associate_client_device_with_core_device_error_mapper,
            request_options=request_options,
        )

    def batch_disassociate_client_device_from_core_device(
        self,
        core_device_thing_name: str,
        *,
        body: (
            GreengrassV2CoreDevicesDisassociateClientDevicesRequest
            | GreengrassV2CoreDevicesDisassociateClientDevicesRequestDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[
        BatchDisassociateClientDeviceFromCoreDeviceResponse, BatchDisassociateClientDeviceFromCoreDeviceErrorBody
    ]:
        """Disassociates a list of client devices from a core device. After you disassociate a client device from a core
        device, the client device won't be able to use cloud discovery to retrieve the core device's connectivity
        information and certificates.

        Args:
            core_device_thing_name: The name of the core device. This is also the name of the IoT thing.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default(
                "/greengrass/v2/coreDevices/{coreDeviceThingName}/disassociateClientDevices"
            ),
            path_params=[param[str]("coreDeviceThingName", core_device_thing_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    GreengrassV2CoreDevicesDisassociateClientDevicesRequest
                    | GreengrassV2CoreDevicesDisassociateClientDevicesRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[BatchDisassociateClientDeviceFromCoreDeviceResponse],
            error_mapper=batch_disassociate_client_device_from_core_device_error_mapper,
            request_options=request_options,
        )

    def cancel_deployment(
        self, deployment_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[CancelDeploymentResponse, CancelDeploymentErrorBody]:
        """Cancels a deployment. This operation cancels the deployment for devices that haven't yet received it. If a
        device already received the deployment, this operation doesn't change anything for that device.

        Args:
            deployment_id: The ID of the deployment.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/greengrass/v2/deployments/{deploymentId}/cancel"),
            path_params=[param[str]("deploymentId", deployment_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CancelDeploymentResponse],
            error_mapper=cancel_deployment_error_mapper,
            request_options=request_options,
        )

    def create_component_version(
        self,
        *,
        body: GreengrassV2CreateComponentVersionRequest | GreengrassV2CreateComponentVersionRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateComponentVersionResponse, CreateComponentVersionErrorBody]:
        """Creates a component. Components are software that run on Greengrass core devices. After you develop and test
        a component on your core device, you can use this operation to upload your component to IoT Greengrass. Then,
        you can deploy the component to other core devices. You can use this operation to do the following: Create
        components from recipes Create a component from a recipe, which is a file that defines the component's metadata,
        parameters, dependencies, lifecycle, artifacts, and platform capability. For more information, see IoT
        Greengrass component recipe reference in the IoT Greengrass V2 Developer Guide. To create a component from a
        recipe, specify inlineRecipe when you call this operation. Create components from Lambda functions Create a
        component from an Lambda function that runs on IoT Greengrass. This creates a recipe and artifacts from the
        Lambda function's deployment package. You can use this operation to migrate Lambda functions from IoT Greengrass
        V1 to IoT Greengrass V2. This function accepts Lambda functions in all supported versions of Python, Node.js,
        and Java runtimes. IoT Greengrass doesn't apply any additional restrictions on deprecated Lambda runtime versi

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/greengrass/v2/createComponentVersion"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                GreengrassV2CreateComponentVersionRequest | GreengrassV2CreateComponentVersionRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateComponentVersionResponse],
            error_mapper=create_component_version_error_mapper,
            request_options=request_options,
        )

    def create_connector_definition(
        self,
        *,
        x_amzn_client_token: str | None = None,
        body: GreengrassDefinitionConnectorsRequest | GreengrassDefinitionConnectorsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateConnectorDefinitionResponse, CreateConnectorDefinitionErrorBody]:
        """Creates a connector definition. You may provide the initial version of the connector definition now or use
        ''CreateConnectorDefinitionVersion'' at a later time.

        Args:
            x_amzn_client_token: A client token used to correlate requests and responses.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/greengrass/definition/connectors"),
            headers=[
                param[str | None]("X-Amzn-Client-Token", x_amzn_client_token),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[GreengrassDefinitionConnectorsRequest | GreengrassDefinitionConnectorsRequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateConnectorDefinitionResponse],
            error_mapper=create_connector_definition_error_mapper,
            request_options=request_options,
        )

    def create_core_definition(
        self,
        *,
        x_amzn_client_token: str | None = None,
        body: GreengrassDefinitionCoresRequest | GreengrassDefinitionCoresRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateCoreDefinitionResponse, CreateCoreDefinitionErrorBody]:
        """Creates a core definition. You may provide the initial version of the core definition now or use
        ''CreateCoreDefinitionVersion'' at a later time. Greengrass groups must each contain exactly one Greengrass
        core.

        Args:
            x_amzn_client_token: A client token used to correlate requests and responses.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/greengrass/definition/cores"),
            headers=[
                param[str | None]("X-Amzn-Client-Token", x_amzn_client_token),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[GreengrassDefinitionCoresRequest | GreengrassDefinitionCoresRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateCoreDefinitionResponse],
            error_mapper=create_core_definition_error_mapper,
            request_options=request_options,
        )

    def create_deployment(
        self,
        *,
        body: GreengrassV2DeploymentsRequest | GreengrassV2DeploymentsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateDeploymentResponse, CreateDeploymentErrorBody]:
        """Creates a continuous deployment for a target, which is a Greengrass core device or group of core devices.
        When you add a new core device to a group of core devices that has a deployment, IoT Greengrass deploys that
        group's deployment to the new device. You can define one deployment for each target. When you create a new
        deployment for a target that has an existing deployment, you replace the previous deployment. IoT Greengrass
        applies the new deployment to the target devices. Every deployment has a revision number that indicates how many
        deployment revisions you define for a target. Use this operation to create a new revision of an existing
        deployment. For more information, see the Create deployments in the IoT Greengrass V2 Developer Guide.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/greengrass/v2/deployments"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GreengrassV2DeploymentsRequest | GreengrassV2DeploymentsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateDeploymentResponse],
            error_mapper=create_deployment_error_mapper,
            request_options=request_options,
        )

    def create_device_definition(
        self,
        *,
        x_amzn_client_token: str | None = None,
        body: GreengrassDefinitionDevicesRequest | GreengrassDefinitionDevicesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateDeviceDefinitionResponse, CreateDeviceDefinitionErrorBody]:
        """Creates a device definition. You may provide the initial version of the device definition now or use
        ''CreateDeviceDefinitionVersion'' at a later time.

        Args:
            x_amzn_client_token: A client token used to correlate requests and responses.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/greengrass/definition/devices"),
            headers=[
                param[str | None]("X-Amzn-Client-Token", x_amzn_client_token),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[GreengrassDefinitionDevicesRequest | GreengrassDefinitionDevicesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateDeviceDefinitionResponse],
            error_mapper=create_device_definition_error_mapper,
            request_options=request_options,
        )

    def create_function_definition(
        self,
        *,
        x_amzn_client_token: str | None = None,
        body: GreengrassDefinitionFunctionsRequest | GreengrassDefinitionFunctionsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateFunctionDefinitionResponse, CreateFunctionDefinitionErrorBody]:
        """Creates a Lambda function definition which contains a list of Lambda functions and their configurations to be
        used in a group. You can create an initial version of the definition by providing a list of Lambda functions and
        their configurations now, or use ''CreateFunctionDefinitionVersion'' later.

        Args:
            x_amzn_client_token: A client token used to correlate requests and responses.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/greengrass/definition/functions"),
            headers=[
                param[str | None]("X-Amzn-Client-Token", x_amzn_client_token),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[GreengrassDefinitionFunctionsRequest | GreengrassDefinitionFunctionsRequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateFunctionDefinitionResponse],
            error_mapper=create_function_definition_error_mapper,
            request_options=request_options,
        )

    def create_group(
        self,
        *,
        x_amzn_client_token: str | None = None,
        body: GreengrassGroupsRequest | GreengrassGroupsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateGroupResponse, CreateGroupErrorBody]:
        """Creates a group. You may provide the initial version of the group or use ''CreateGroupVersion'' at a later
        time. Tip: You can use the ''gg_group_setup'' package (https://github.com/awslabs/aws-greengrass-group-setup) as
        a library or command-line application to create and deploy Greengrass groups.

        Args:
            x_amzn_client_token: A client token used to correlate requests and responses.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/greengrass/groups"),
            headers=[
                param[str | None]("X-Amzn-Client-Token", x_amzn_client_token),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[GreengrassGroupsRequest | GreengrassGroupsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateGroupResponse],
            error_mapper=create_group_error_mapper,
            request_options=request_options,
        )

    def create_logger_definition(
        self,
        *,
        x_amzn_client_token: str | None = None,
        body: GreengrassDefinitionLoggersRequest | GreengrassDefinitionLoggersRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateLoggerDefinitionResponse, CreateLoggerDefinitionErrorBody]:
        """Creates a logger definition. You may provide the initial version of the logger definition now or use
        ''CreateLoggerDefinitionVersion'' at a later time.

        Args:
            x_amzn_client_token: A client token used to correlate requests and responses.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/greengrass/definition/loggers"),
            headers=[
                param[str | None]("X-Amzn-Client-Token", x_amzn_client_token),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[GreengrassDefinitionLoggersRequest | GreengrassDefinitionLoggersRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateLoggerDefinitionResponse],
            error_mapper=create_logger_definition_error_mapper,
            request_options=request_options,
        )

    def create_resource_definition(
        self,
        *,
        x_amzn_client_token: str | None = None,
        body: GreengrassDefinitionResourcesRequest | GreengrassDefinitionResourcesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateResourceDefinitionResponse, CreateResourceDefinitionErrorBody]:
        """Creates a resource definition which contains a list of resources to be used in a group. You can create an
        initial version of the definition by providing a list of resources now, or use
        ''CreateResourceDefinitionVersion'' later.

        Args:
            x_amzn_client_token: A client token used to correlate requests and responses.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/greengrass/definition/resources"),
            headers=[
                param[str | None]("X-Amzn-Client-Token", x_amzn_client_token),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[GreengrassDefinitionResourcesRequest | GreengrassDefinitionResourcesRequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateResourceDefinitionResponse],
            error_mapper=create_resource_definition_error_mapper,
            request_options=request_options,
        )

    def create_software_update_job(
        self,
        *,
        x_amzn_client_token: str | None = None,
        body: GreengrassUpdatesRequest | GreengrassUpdatesRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateSoftwareUpdateJobResponse, CreateSoftwareUpdateJobErrorBody]:
        """Creates a software update for a core or group of cores (specified as an IoT thing group.) Use this to update
        the OTA Agent as well as the Greengrass core software. It makes use of the IoT Jobs feature which provides
        additional commands to manage a Greengrass core software update job.

        Args:
            x_amzn_client_token: A client token used to correlate requests and responses.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/greengrass/updates"),
            headers=[
                param[str | None]("X-Amzn-Client-Token", x_amzn_client_token),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[GreengrassUpdatesRequest | GreengrassUpdatesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateSoftwareUpdateJobResponse],
            error_mapper=create_software_update_job_error_mapper,
            request_options=request_options,
        )

    def create_subscription_definition(
        self,
        *,
        x_amzn_client_token: str | None = None,
        body: GreengrassDefinitionSubscriptionsRequest | GreengrassDefinitionSubscriptionsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateSubscriptionDefinitionResponse, CreateSubscriptionDefinitionErrorBody]:
        """Creates a subscription definition. You may provide the initial version of the subscription definition now or
        use ''CreateSubscriptionDefinitionVersion'' at a later time.

        Args:
            x_amzn_client_token: A client token used to correlate requests and responses.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/greengrass/definition/subscriptions"),
            headers=[
                param[str | None]("X-Amzn-Client-Token", x_amzn_client_token),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[
                GreengrassDefinitionSubscriptionsRequest | GreengrassDefinitionSubscriptionsRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateSubscriptionDefinitionResponse],
            error_mapper=create_subscription_definition_error_mapper,
            request_options=request_options,
        )

    def delete_component(
        self, arn: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[str, DeleteComponentErrorBody]:
        """Deletes a version of a component from IoT Greengrass. This operation deletes the component's recipe and
        artifacts. As a result, deployments that refer to this component version will fail. If you have deployments that
        use this component version, you can remove the component from the deployment or update the deployment to use a
        valid version.

        Args:
            arn: The ARN of the component version.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/greengrass/v2/components/{arn}"),
            path_params=[param[str]("arn", arn)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=delete_component_error_mapper,
            request_options=request_options,
        )

    def delete_connector_definition(
        self, connector_definition_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteConnectorDefinitionErrorBody]:
        """Deletes a connector definition.

        Args:
            connector_definition_id: The ID of the connector definition.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/greengrass/definition/connectors/{ConnectorDefinitionId}"),
            path_params=[param[str]("ConnectorDefinitionId", connector_definition_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_connector_definition_error_mapper,
            request_options=request_options,
        )

    def delete_core_definition(
        self, core_definition_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteCoreDefinitionErrorBody]:
        """Deletes a core definition.

        Args:
            core_definition_id: The ID of the core definition.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/greengrass/definition/cores/{CoreDefinitionId}"),
            path_params=[param[str]("CoreDefinitionId", core_definition_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_core_definition_error_mapper,
            request_options=request_options,
        )

    def delete_core_device(
        self, core_device_thing_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[str, DeleteCoreDeviceErrorBody]:
        """Deletes a Greengrass core device, which is an IoT thing. This operation removes the core device from the list
        of core devices. This operation doesn't delete the IoT thing. For more information about how to delete the IoT
        thing, see DeleteThing in the IoT API Reference.

        Args:
            core_device_thing_name: The name of the core device. This is also the name of the IoT thing.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/greengrass/v2/coreDevices/{coreDeviceThingName}"),
            path_params=[param[str]("coreDeviceThingName", core_device_thing_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=delete_core_device_error_mapper,
            request_options=request_options,
        )

    def delete_deployment(
        self, deployment_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[str, DeleteDeploymentErrorBody]:
        """Deletes a deployment. To delete an active deployment, you must first cancel it. For more information, see
        CancelDeployment. Deleting a deployment doesn't affect core devices that run that deployment, because core
        devices store the deployment's configuration on the device. Additionally, core devices can roll back to a
        previous deployment that has been deleted.

        Args:
            deployment_id: The ID of the deployment.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/greengrass/v2/deployments/{deploymentId}"),
            path_params=[param[str]("deploymentId", deployment_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=delete_deployment_error_mapper,
            request_options=request_options,
        )

    def delete_device_definition(
        self, device_definition_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteDeviceDefinitionErrorBody]:
        """Deletes a device definition.

        Args:
            device_definition_id: The ID of the device definition.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/greengrass/definition/devices/{DeviceDefinitionId}"),
            path_params=[param[str]("DeviceDefinitionId", device_definition_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_device_definition_error_mapper,
            request_options=request_options,
        )

    def delete_function_definition(
        self, function_definition_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteFunctionDefinitionErrorBody]:
        """Deletes a Lambda function definition.

        Args:
            function_definition_id: The ID of the Lambda function definition.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/greengrass/definition/functions/{FunctionDefinitionId}"),
            path_params=[param[str]("FunctionDefinitionId", function_definition_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_function_definition_error_mapper,
            request_options=request_options,
        )

    def delete_group(
        self, group_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteGroupErrorBody]:
        """Deletes a group.

        Args:
            group_id: The ID of the Greengrass group.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/greengrass/groups/{GroupId}"),
            path_params=[param[str]("GroupId", group_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_group_error_mapper,
            request_options=request_options,
        )

    def delete_logger_definition(
        self, logger_definition_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteLoggerDefinitionErrorBody]:
        """Deletes a logger definition.

        Args:
            logger_definition_id: The ID of the logger definition.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/greengrass/definition/loggers/{LoggerDefinitionId}"),
            path_params=[param[str]("LoggerDefinitionId", logger_definition_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_logger_definition_error_mapper,
            request_options=request_options,
        )

    def delete_resource_definition(
        self, resource_definition_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteResourceDefinitionErrorBody]:
        """Deletes a resource definition.

        Args:
            resource_definition_id: The ID of the resource definition.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/greengrass/definition/resources/{ResourceDefinitionId}"),
            path_params=[param[str]("ResourceDefinitionId", resource_definition_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_resource_definition_error_mapper,
            request_options=request_options,
        )

    def delete_subscription_definition(
        self, subscription_definition_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteSubscriptionDefinitionErrorBody]:
        """Deletes a subscription definition.

        Args:
            subscription_definition_id: The ID of the subscription definition.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/greengrass/definition/subscriptions/{SubscriptionDefinitionId}"),
            path_params=[param[str]("SubscriptionDefinitionId", subscription_definition_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=delete_subscription_definition_error_mapper,
            request_options=request_options,
        )

    def describe_component(
        self, arn: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DescribeComponentResponse, DescribeComponentErrorBody]:
        """Retrieves metadata for a version of a component.

        Args:
            arn: The ARN of the component version.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/greengrass/v2/components/{arn}/metadata"),
            path_params=[param[str]("arn", arn)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DescribeComponentResponse],
            error_mapper=describe_component_error_mapper,
            request_options=request_options,
        )

    def disassociate_service_role_from_account(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DisassociateServiceRoleFromAccountResponse, DisassociateServiceRoleFromAccountErrorBody]:
        """Disassociates the Greengrass service role from IoT Greengrass for your Amazon Web Services account in this
        Amazon Web Services Region. Without a service role, IoT Greengrass can't verify the identity of client devices
        or manage core device connectivity information. For more information, see Greengrass service role in the IoT
        Greengrass Version 2 Developer Guide.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/greengrass/servicerole"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[DisassociateServiceRoleFromAccountResponse],
            error_mapper=disassociate_service_role_from_account_error_mapper,
            request_options=request_options,
        )

    def get_component(
        self,
        arn: str,
        *,
        recipe_output_format: RecipeOutputFormatGetComponentOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetComponentResponse, GetComponentErrorBody]:
        """Gets the recipe for a version of a component.

        Args:
            arn: The ARN of the component version.
            recipe_output_format: The format of the recipe.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/greengrass/v2/components/{arn}"),
            path_params=[param[str]("arn", arn)],
            query_params=[
                param[RecipeOutputFormatGetComponentOrStr | None]("recipeOutputFormat", recipe_output_format),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetComponentResponse],
            error_mapper=get_component_error_mapper,
            request_options=request_options,
        )

    def get_component_version_artifact(
        self,
        arn: str,
        artifact_name: str,
        *,
        s3_endpoint_type: S3EndpointTypeOrStr | None = None,
        x_amz_iot_endpoint_type: XAmzIotEndpointTypeOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetComponentVersionArtifactResponse, GetComponentVersionArtifactErrorBody]:
        """Gets the pre-signed URL to download a public or a Lambda component artifact. Core devices call this operation
        to identify the URL that they can use to download an artifact to install.

        Args:
            arn: The ARN of the component version. Specify the ARN of a public or a Lambda component version.
            artifact_name: The name of the artifact. You can use the GetComponent operation to download the component
                recipe, which includes the URI of the artifact. The artifact name is the section of the URI after the
                scheme. For example, in the artifact URI greengrass:SomeArtifact.zip, the artifact name is
                SomeArtifact.zip.
            s3_endpoint_type: Specifies the endpoint to use when getting Amazon S3 pre-signed URLs. All Amazon Web
                Services Regions except US East (N. Virginia) use REGIONAL in all cases. In the US East (N. Virginia)
                Region the default is GLOBAL, but you can change it to REGIONAL with this parameter.
            x_amz_iot_endpoint_type: Determines if the Amazon S3 URL returned is a FIPS pre-signed URL endpoint. Specify
                fips if you want the returned Amazon S3 pre-signed URL to point to an Amazon S3 FIPS endpoint. If you
                don't specify a value, the default is standard.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/greengrass/v2/components/{arn}/artifacts/{artifactName+}"),
            path_params=[param[str]("arn", arn), param[str]("artifactName", artifact_name)],
            query_params=[param[S3EndpointTypeOrStr | None]("s3EndpointType", s3_endpoint_type)],
            headers=[param[XAmzIotEndpointTypeOrStr | None]("x-amz-iot-endpoint-type", x_amz_iot_endpoint_type)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetComponentVersionArtifactResponse],
            error_mapper=get_component_version_artifact_error_mapper,
            request_options=request_options,
        )

    def get_connectivity_info(
        self, thing_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetConnectivityInfoResponse, GetConnectivityInfoErrorBody]:
        """Retrieves connectivity information for a Greengrass core device. Connectivity information includes endpoints
        and ports where client devices can connect to an MQTT broker on the core device. When a client device calls the
        IoT Greengrass discovery API, IoT Greengrass returns connectivity information for all of the core devices where
        the client device can connect. For more information, see Connect client devices to core devices in the IoT
        Greengrass Version 2 Developer Guide.

        Args:
            thing_name: The name of the core device. This is also the name of the IoT thing.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/greengrass/things/{thingName}/connectivityInfo"),
            path_params=[param[str]("thingName", thing_name)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetConnectivityInfoResponse],
            error_mapper=get_connectivity_info_error_mapper,
            request_options=request_options,
        )

    def get_connectivity_info1(
        self, thing_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GreengrassGetConnectivityInfoResponse, GetConnectivityInfo1ErrorBody]:
        """Retrieves the connectivity information for a core.

        Args:
            thing_name: The thing name.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/greengrass/things/{ThingName}/connectivityInfo"),
            path_params=[param[str]("ThingName", thing_name)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GreengrassGetConnectivityInfoResponse],
            error_mapper=get_connectivity_info1_error_mapper,
            request_options=request_options,
        )

    def get_connector_definition(
        self, connector_definition_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetConnectorDefinitionResponse, GetConnectorDefinitionErrorBody]:
        """Retrieves information about a connector definition.

        Args:
            connector_definition_id: The ID of the connector definition.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/greengrass/definition/connectors/{ConnectorDefinitionId}"),
            path_params=[param[str]("ConnectorDefinitionId", connector_definition_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetConnectorDefinitionResponse],
            error_mapper=get_connector_definition_error_mapper,
            request_options=request_options,
        )

    def get_core_definition(
        self, core_definition_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetCoreDefinitionResponse, GetCoreDefinitionErrorBody]:
        """Retrieves information about a core definition version.

        Args:
            core_definition_id: The ID of the core definition.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/greengrass/definition/cores/{CoreDefinitionId}"),
            path_params=[param[str]("CoreDefinitionId", core_definition_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetCoreDefinitionResponse],
            error_mapper=get_core_definition_error_mapper,
            request_options=request_options,
        )

    def get_core_device(
        self, core_device_thing_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetCoreDeviceResponse, GetCoreDeviceErrorBody]:
        """Retrieves metadata for a Greengrass core device. IoT Greengrass relies on individual devices to send status
        updates to the Amazon Web Services Cloud. If the IoT Greengrass Core software isn't running on the device, or if
        device isn't connected to the Amazon Web Services Cloud, then the reported status of that device might not
        reflect its current status. The status timestamp indicates when the device status was last updated. Core devices
        send status updates at the following times: When the IoT Greengrass Core software starts When the core device
        receives a deployment from the Amazon Web Services Cloud When the status of any component on the core device
        becomes BROKEN At a regular interval that you can configure, which defaults to 24 hours For IoT Greengrass Core
        v2.7.0, the core device sends status updates upon local deployment and cloud deployment

        Args:
            core_device_thing_name: The name of the core device. This is also the name of the IoT thing.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/greengrass/v2/coreDevices/{coreDeviceThingName}"),
            path_params=[param[str]("coreDeviceThingName", core_device_thing_name)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetCoreDeviceResponse],
            error_mapper=get_core_device_error_mapper,
            request_options=request_options,
        )

    def get_deployment(
        self, deployment_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetDeploymentResponse, GetDeploymentErrorBody]:
        """Gets a deployment. Deployments define the components that run on Greengrass core devices.

        Args:
            deployment_id: The ID of the deployment.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/greengrass/v2/deployments/{deploymentId}"),
            path_params=[param[str]("deploymentId", deployment_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetDeploymentResponse],
            error_mapper=get_deployment_error_mapper,
            request_options=request_options,
        )

    def get_device_definition(
        self, device_definition_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetDeviceDefinitionResponse, GetDeviceDefinitionErrorBody]:
        """Retrieves information about a device definition.

        Args:
            device_definition_id: The ID of the device definition.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/greengrass/definition/devices/{DeviceDefinitionId}"),
            path_params=[param[str]("DeviceDefinitionId", device_definition_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetDeviceDefinitionResponse],
            error_mapper=get_device_definition_error_mapper,
            request_options=request_options,
        )

    def get_function_definition(
        self, function_definition_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetFunctionDefinitionResponse, GetFunctionDefinitionErrorBody]:
        """Retrieves information about a Lambda function definition, including its creation time and latest version.

        Args:
            function_definition_id: The ID of the Lambda function definition.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/greengrass/definition/functions/{FunctionDefinitionId}"),
            path_params=[param[str]("FunctionDefinitionId", function_definition_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetFunctionDefinitionResponse],
            error_mapper=get_function_definition_error_mapper,
            request_options=request_options,
        )

    def get_group(
        self, group_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetGroupResponse, GetGroupErrorBody]:
        """Retrieves information about a group.

        Args:
            group_id: The ID of the Greengrass group.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/greengrass/groups/{GroupId}"),
            path_params=[param[str]("GroupId", group_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetGroupResponse],
            error_mapper=get_group_error_mapper,
            request_options=request_options,
        )

    def get_logger_definition(
        self, logger_definition_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetLoggerDefinitionResponse, GetLoggerDefinitionErrorBody]:
        """Retrieves information about a logger definition.

        Args:
            logger_definition_id: The ID of the logger definition.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/greengrass/definition/loggers/{LoggerDefinitionId}"),
            path_params=[param[str]("LoggerDefinitionId", logger_definition_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetLoggerDefinitionResponse],
            error_mapper=get_logger_definition_error_mapper,
            request_options=request_options,
        )

    def get_resource_definition(
        self, resource_definition_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetResourceDefinitionResponse, GetResourceDefinitionErrorBody]:
        """Retrieves information about a resource definition, including its creation time and latest version.

        Args:
            resource_definition_id: The ID of the resource definition.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/greengrass/definition/resources/{ResourceDefinitionId}"),
            path_params=[param[str]("ResourceDefinitionId", resource_definition_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetResourceDefinitionResponse],
            error_mapper=get_resource_definition_error_mapper,
            request_options=request_options,
        )

    def get_service_role_for_account(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetServiceRoleForAccountResponse, GetServiceRoleForAccountErrorBody]:
        """Gets the service role associated with IoT Greengrass for your Amazon Web Services account in this Amazon Web
        Services Region. IoT Greengrass uses this role to verify the identity of client devices and manage core device
        connectivity information. For more information, see Greengrass service role in the IoT Greengrass Version 2
        Developer Guide.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/greengrass/servicerole"),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetServiceRoleForAccountResponse],
            error_mapper=get_service_role_for_account_error_mapper,
            request_options=request_options,
        )

    def get_subscription_definition(
        self, subscription_definition_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetSubscriptionDefinitionResponse, GetSubscriptionDefinitionErrorBody]:
        """Retrieves information about a subscription definition.

        Args:
            subscription_definition_id: The ID of the subscription definition.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/greengrass/definition/subscriptions/{SubscriptionDefinitionId}"),
            path_params=[param[str]("SubscriptionDefinitionId", subscription_definition_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetSubscriptionDefinitionResponse],
            error_mapper=get_subscription_definition_error_mapper,
            request_options=request_options,
        )

    def list_bulk_deployments(
        self,
        *,
        max_results: str | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListBulkDeploymentsResponse, ListBulkDeploymentsErrorBody]:
        """Returns a list of bulk deployments.

        Args:
            max_results: The maximum number of results to be returned per request.
            next_token: The token for the next set of results, or ''null'' if there are no additional results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/greengrass/bulk/deployments"),
            query_params=[param[str | None]("MaxResults", max_results), param[str | None]("NextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListBulkDeploymentsResponse],
            error_mapper=list_bulk_deployments_error_mapper,
            request_options=request_options,
        )

    def list_client_devices_associated_with_core_device(
        self,
        core_device_thing_name: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[
        ListClientDevicesAssociatedWithCoreDeviceResponse, ListClientDevicesAssociatedWithCoreDeviceErrorBody
    ]:
        """Retrieves a paginated list of client devices that are associated with a core device.

        Args:
            core_device_thing_name: The name of the core device. This is also the name of the IoT thing.
            max_results: The maximum number of results to be returned per paginated request.
            next_token: The token to be used for the next set of paginated results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/greengrass/v2/coreDevices/{coreDeviceThingName}/associatedClientDevices"
            ),
            path_params=[param[str]("coreDeviceThingName", core_device_thing_name)],
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListClientDevicesAssociatedWithCoreDeviceResponse],
            error_mapper=list_client_devices_associated_with_core_device_error_mapper,
            request_options=request_options,
        )

    def list_component_versions(
        self,
        arn: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListComponentVersionsResponse, ListComponentVersionsErrorBody]:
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
            error_mapper=list_component_versions_error_mapper,
            request_options=request_options,
        )

    def list_components(
        self,
        *,
        scope: ScopeOrStr | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListComponentsResponse, ListComponentsErrorBody]:
        """Retrieves a paginated list of component summaries. This list includes components that you have permission to
        view.

        Args:
            scope: The scope of the components to list. Default: PRIVATE
            max_results: The maximum number of results to be returned per paginated request.
            next_token: The token to be used for the next set of paginated results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/greengrass/v2/components"),
            query_params=[
                param[ScopeOrStr | None]("scope", scope),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListComponentsResponse],
            error_mapper=list_components_error_mapper,
            request_options=request_options,
        )

    def list_connector_definitions(
        self,
        *,
        max_results: str | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListConnectorDefinitionsResponse, RawError]:
        """Retrieves a list of connector definitions.

        Args:
            max_results: The maximum number of results to be returned per request.
            next_token: The token for the next set of results, or ''null'' if there are no additional results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/greengrass/definition/connectors"),
            query_params=[param[str | None]("MaxResults", max_results), param[str | None]("NextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListConnectorDefinitionsResponse],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def list_core_definitions(
        self,
        *,
        max_results: str | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListCoreDefinitionsResponse, RawError]:
        """Retrieves a list of core definitions.

        Args:
            max_results: The maximum number of results to be returned per request.
            next_token: The token for the next set of results, or ''null'' if there are no additional results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/greengrass/definition/cores"),
            query_params=[param[str | None]("MaxResults", max_results), param[str | None]("NextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListCoreDefinitionsResponse],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def list_core_devices(
        self,
        *,
        thing_group_arn: str | None = None,
        status: StatusListCoreDevicesOrStr | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        runtime: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListCoreDevicesResponse, ListCoreDevicesErrorBody]:
        """Retrieves a paginated list of Greengrass core devices. IoT Greengrass relies on individual devices to send
        status updates to the Amazon Web Services Cloud. If the IoT Greengrass Core software isn't running on the
        device, or if device isn't connected to the Amazon Web Services Cloud, then the reported status of that device
        might not reflect its current status. The status timestamp indicates when the device status was last updated.
        Core devices send status updates at the following times: When the IoT Greengrass Core software starts When the
        core device receives a deployment from the Amazon Web Services Cloud For Greengrass nucleus 2.12.2 and earlier,
        the core device sends status updates when the status of any component on the core device becomes ERRORED or
        BROKEN. For Greengrass nucleus 2.12.3 and later, the core device sends status updates when the status of any
        component on the core device becomes ERRORED, BROKEN, RUNNING, or FINISHED. At a regular interval that you can
        configure, which defaults to 24 hours For IoT Greengrass Core v2.7.0, the core device sends status updates upon
        local deployment and cloud deployment

        Args:
            thing_group_arn: The ARN of the IoT thing group by which to filter. If you specify this parameter, the list
                includes only core devices that have successfully deployed a deployment that targets the thing group.
                When you remove a core device from a thing group, the list continues to include that core device.
            status: The core device status by which to filter. If you specify this parameter, the list includes only
                core devices that have this status. Choose one of the following options: HEALTHY – The IoT Greengrass
                Core software and all components run on the core device without issue. UNHEALTHY – The IoT Greengrass
                Core software or a component is in a failed state on the core device.
            max_results: The maximum number of results to be returned per paginated request.
            next_token: The token to be used for the next set of paginated results.
            runtime: The runtime to be used by the core device. The runtime can be: aws_nucleus_classic aws_nucleus_lite
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/greengrass/v2/coreDevices"),
            query_params=[
                param[str | None]("thingGroupArn", thing_group_arn),
                param[StatusListCoreDevicesOrStr | None]("status", status),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
                param[str | None]("runtime", runtime),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListCoreDevicesResponse],
            error_mapper=list_core_devices_error_mapper,
            request_options=request_options,
        )

    def list_deployments(
        self,
        *,
        target_arn: str | None = None,
        history_filter: HistoryFilterOrStr | None = None,
        parent_target_arn: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListDeploymentsResponse, ListDeploymentsErrorBody]:
        """Retrieves a paginated list of deployments.

        Args:
            target_arn: The ARN of the target IoT thing or thing group.
            history_filter: The filter for the list of deployments. Choose one of the following options: ALL – The list
                includes all deployments. LATEST_ONLY – The list includes only the latest revision of each deployment.
                Default: LATEST_ONLY
            parent_target_arn: The parent deployment's target ARN within a subdeployment.
            max_results: The maximum number of results to be returned per paginated request. Default: 50
            next_token: The token to be used for the next set of paginated results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/greengrass/v2/deployments"),
            query_params=[
                param[str | None]("targetArn", target_arn),
                param[HistoryFilterOrStr | None]("historyFilter", history_filter),
                param[str | None]("parentTargetArn", parent_target_arn),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListDeploymentsResponse],
            error_mapper=list_deployments_error_mapper,
            request_options=request_options,
        )

    def list_device_definitions(
        self,
        *,
        max_results: str | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListDeviceDefinitionsResponse, RawError]:
        """Retrieves a list of device definitions.

        Args:
            max_results: The maximum number of results to be returned per request.
            next_token: The token for the next set of results, or ''null'' if there are no additional results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/greengrass/definition/devices"),
            query_params=[param[str | None]("MaxResults", max_results), param[str | None]("NextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListDeviceDefinitionsResponse],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def list_effective_deployments(
        self,
        core_device_thing_name: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListEffectiveDeploymentsResponse, ListEffectiveDeploymentsErrorBody]:
        """Retrieves a paginated list of deployment jobs that IoT Greengrass sends to Greengrass core devices.

        Args:
            core_device_thing_name: The name of the core device. This is also the name of the IoT thing.
            max_results: The maximum number of results to be returned per paginated request.
            next_token: The token to be used for the next set of paginated results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/greengrass/v2/coreDevices/{coreDeviceThingName}/effectiveDeployments"),
            path_params=[param[str]("coreDeviceThingName", core_device_thing_name)],
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListEffectiveDeploymentsResponse],
            error_mapper=list_effective_deployments_error_mapper,
            request_options=request_options,
        )

    def list_function_definitions(
        self,
        *,
        max_results: str | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListFunctionDefinitionsResponse, RawError]:
        """Retrieves a list of Lambda function definitions.

        Args:
            max_results: The maximum number of results to be returned per request.
            next_token: The token for the next set of results, or ''null'' if there are no additional results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/greengrass/definition/functions"),
            query_params=[param[str | None]("MaxResults", max_results), param[str | None]("NextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListFunctionDefinitionsResponse],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def list_groups(
        self,
        *,
        max_results: str | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListGroupsResponse, RawError]:
        """Retrieves a list of groups.

        Args:
            max_results: The maximum number of results to be returned per request.
            next_token: The token for the next set of results, or ''null'' if there are no additional results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/greengrass/groups"),
            query_params=[param[str | None]("MaxResults", max_results), param[str | None]("NextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListGroupsResponse],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def list_installed_components(
        self,
        core_device_thing_name: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        topology_filter: TopologyFilterOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListInstalledComponentsResponse, ListInstalledComponentsErrorBody]:
        """Retrieves a paginated list of the components that a Greengrass core device runs. By default, this list
        doesn't include components that are deployed as dependencies of other components. To include dependencies in the
        response, set the topologyFilter parameter to ALL. IoT Greengrass relies on individual devices to send status
        updates to the Amazon Web Services Cloud. If the IoT Greengrass Core software isn't running on the device, or if
        device isn't connected to the Amazon Web Services Cloud, then the reported status of that device might not
        reflect its current status. The status timestamp indicates when the device status was last updated. Core devices
        send status updates at the following times: When the IoT Greengrass Core software starts When the core device
        receives a deployment from the Amazon Web Services Cloud When the status of any component on the core device
        becomes BROKEN At a regular interval that you can configure, which defaults to 24 hours For IoT Greengrass Core
        v2.7.0, the core device sends status updates upon local deployment and cloud deployment

        Args:
            core_device_thing_name: The name of the core device. This is also the name of the IoT thing.
            max_results: The maximum number of results to be returned per paginated request.
            next_token: The token to be used for the next set of paginated results.
            topology_filter: The filter for the list of components. Choose from the following options: ALL – The list
                includes all components installed on the core device. ROOT – The list includes only root components,
                which are components that you specify in a deployment. When you choose this option, the list doesn't
                include components that the core device installs as dependencies of other components. Default: ROOT
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/greengrass/v2/coreDevices/{coreDeviceThingName}/installedComponents"),
            path_params=[param[str]("coreDeviceThingName", core_device_thing_name)],
            query_params=[
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
                param[TopologyFilterOrStr | None]("topologyFilter", topology_filter),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListInstalledComponentsResponse],
            error_mapper=list_installed_components_error_mapper,
            request_options=request_options,
        )

    def list_logger_definitions(
        self,
        *,
        max_results: str | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListLoggerDefinitionsResponse, RawError]:
        """Retrieves a list of logger definitions.

        Args:
            max_results: The maximum number of results to be returned per request.
            next_token: The token for the next set of results, or ''null'' if there are no additional results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/greengrass/definition/loggers"),
            query_params=[param[str | None]("MaxResults", max_results), param[str | None]("NextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListLoggerDefinitionsResponse],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def list_resource_definitions(
        self,
        *,
        max_results: str | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListResourceDefinitionsResponse, RawError]:
        """Retrieves a list of resource definitions.

        Args:
            max_results: The maximum number of results to be returned per request.
            next_token: The token for the next set of results, or ''null'' if there are no additional results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/greengrass/definition/resources"),
            query_params=[param[str | None]("MaxResults", max_results), param[str | None]("NextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListResourceDefinitionsResponse],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def list_subscription_definitions(
        self,
        *,
        max_results: str | None = None,
        next_token: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListSubscriptionDefinitionsResponse, RawError]:
        """Retrieves a list of subscription definitions.

        Args:
            max_results: The maximum number of results to be returned per request.
            next_token: The token for the next set of results, or ''null'' if there are no additional results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/greengrass/definition/subscriptions"),
            query_params=[param[str | None]("MaxResults", max_results), param[str | None]("NextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListSubscriptionDefinitionsResponse],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def resolve_component_candidates(
        self,
        *,
        body: (
            GreengrassV2ResolveComponentCandidatesRequest | GreengrassV2ResolveComponentCandidatesRequestDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ResolveComponentCandidatesResponse, ResolveComponentCandidatesErrorBody]:
        """Retrieves a list of components that meet the component, version, and platform requirements of a deployment.
        Greengrass core devices call this operation when they receive a deployment to identify the components to
        install. This operation identifies components that meet all dependency requirements for a deployment. If the
        requirements conflict, then this operation returns an error and the deployment fails. For example, this occurs
        if component A requires version >2.0.0 and component B requires version of a component dependency. When you
        specify the component candidates to resolve, IoT Greengrass compares each component's digest from the core
        device with the component's digest in the Amazon Web Services Cloud. If the digests don't match, then IoT
        Greengrass specifies to use the version from the Amazon Web Services Cloud. To use this operation, you must use
        the data plane API endpoint and authenticate with an IoT device certificate. For more information, see IoT
        Greengrass endpoints and quotas.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/greengrass/v2/resolveComponentCandidates"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                GreengrassV2ResolveComponentCandidatesRequest | GreengrassV2ResolveComponentCandidatesRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ResolveComponentCandidatesResponse],
            error_mapper=resolve_component_candidates_error_mapper,
            request_options=request_options,
        )

    def start_bulk_deployment(
        self,
        *,
        x_amzn_client_token: str | None = None,
        body: GreengrassBulkDeploymentsRequest | GreengrassBulkDeploymentsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[StartBulkDeploymentResponse, StartBulkDeploymentErrorBody]:
        """Deploys multiple groups in one operation. This action starts the bulk deployment of a specified set of group
        versions. Each group version deployment will be triggered with an adaptive rate that has a fixed upper limit. We
        recommend that you include an ''X-Amzn-Client-Token'' token in every ''StartBulkDeployment'' request. These
        requests are idempotent with respect to the token and the request parameters.

        Args:
            x_amzn_client_token: A client token used to correlate requests and responses.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/greengrass/bulk/deployments"),
            headers=[
                param[str | None]("X-Amzn-Client-Token", x_amzn_client_token),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[GreengrassBulkDeploymentsRequest | GreengrassBulkDeploymentsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[StartBulkDeploymentResponse],
            error_mapper=start_bulk_deployment_error_mapper,
            request_options=request_options,
        )

    def update_connectivity_info(
        self,
        thing_name: str,
        *,
        body: GreengrassThingsConnectivityInfoRequest | GreengrassThingsConnectivityInfoRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateConnectivityInfoResponse, UpdateConnectivityInfoErrorBody]:
        """Updates connectivity information for a Greengrass core device. Connectivity information includes endpoints
        and ports where client devices can connect to an MQTT broker on the core device. When a client device calls the
        IoT Greengrass discovery API, IoT Greengrass returns connectivity information for all of the core devices where
        the client device can connect. For more information, see Connect client devices to core devices in the IoT
        Greengrass Version 2 Developer Guide.

        Args:
            thing_name: The name of the core device. This is also the name of the IoT thing.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/greengrass/things/{thingName}/connectivityInfo"),
            path_params=[param[str]("thingName", thing_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                GreengrassThingsConnectivityInfoRequest | GreengrassThingsConnectivityInfoRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[UpdateConnectivityInfoResponse],
            error_mapper=update_connectivity_info_error_mapper,
            request_options=request_options,
        )

    def update_connectivity_info1(
        self,
        thing_name: str,
        *,
        body: (
            GreengrassThingsConnectivityInfoRequestUpdateConnectivityInfo
            | GreengrassThingsConnectivityInfoRequestUpdateConnectivityInfoDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GreengrassUpdateConnectivityInfoResponse, UpdateConnectivityInfo1ErrorBody]:
        """Updates the connectivity information for the core. Any devices that belong to the group which has this core
        will receive this information in order to find the location of the core and connect to it.

        Args:
            thing_name: The thing name.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/greengrass/things/{ThingName}/connectivityInfo"),
            path_params=[param[str]("ThingName", thing_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    GreengrassThingsConnectivityInfoRequestUpdateConnectivityInfo
                    | GreengrassThingsConnectivityInfoRequestUpdateConnectivityInfoDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GreengrassUpdateConnectivityInfoResponse],
            error_mapper=update_connectivity_info1_error_mapper,
            request_options=request_options,
        )

    def update_connector_definition(
        self,
        connector_definition_id: str,
        *,
        body: (
            GreengrassDefinitionConnectorsRequestUpdateConnectorDefinition
            | GreengrassDefinitionConnectorsRequestUpdateConnectorDefinitionDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateConnectorDefinitionErrorBody]:
        """Updates a connector definition.

        Args:
            connector_definition_id: The ID of the connector definition.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/greengrass/definition/connectors/{ConnectorDefinitionId}"),
            path_params=[param[str]("ConnectorDefinitionId", connector_definition_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    GreengrassDefinitionConnectorsRequestUpdateConnectorDefinition
                    | GreengrassDefinitionConnectorsRequestUpdateConnectorDefinitionDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=update_connector_definition_error_mapper,
            request_options=request_options,
        )

    def update_core_definition(
        self,
        core_definition_id: str,
        *,
        body: (
            GreengrassDefinitionCoresRequestUpdateCoreDefinition
            | GreengrassDefinitionCoresRequestUpdateCoreDefinitionDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateCoreDefinitionErrorBody]:
        """Updates a core definition.

        Args:
            core_definition_id: The ID of the core definition.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/greengrass/definition/cores/{CoreDefinitionId}"),
            path_params=[param[str]("CoreDefinitionId", core_definition_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    GreengrassDefinitionCoresRequestUpdateCoreDefinition
                    | GreengrassDefinitionCoresRequestUpdateCoreDefinitionDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=update_core_definition_error_mapper,
            request_options=request_options,
        )

    def update_device_definition(
        self,
        device_definition_id: str,
        *,
        body: (
            GreengrassDefinitionDevicesRequestUpdateDeviceDefinition
            | GreengrassDefinitionDevicesRequestUpdateDeviceDefinitionDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateDeviceDefinitionErrorBody]:
        """Updates a device definition.

        Args:
            device_definition_id: The ID of the device definition.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/greengrass/definition/devices/{DeviceDefinitionId}"),
            path_params=[param[str]("DeviceDefinitionId", device_definition_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    GreengrassDefinitionDevicesRequestUpdateDeviceDefinition
                    | GreengrassDefinitionDevicesRequestUpdateDeviceDefinitionDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=update_device_definition_error_mapper,
            request_options=request_options,
        )

    def update_function_definition(
        self,
        function_definition_id: str,
        *,
        body: (
            GreengrassDefinitionFunctionsRequestUpdateFunctionDefinition
            | GreengrassDefinitionFunctionsRequestUpdateFunctionDefinitionDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateFunctionDefinitionErrorBody]:
        """Updates a Lambda function definition.

        Args:
            function_definition_id: The ID of the Lambda function definition.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/greengrass/definition/functions/{FunctionDefinitionId}"),
            path_params=[param[str]("FunctionDefinitionId", function_definition_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    GreengrassDefinitionFunctionsRequestUpdateFunctionDefinition
                    | GreengrassDefinitionFunctionsRequestUpdateFunctionDefinitionDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=update_function_definition_error_mapper,
            request_options=request_options,
        )

    def update_group(
        self,
        group_id: str,
        *,
        body: GreengrassGroupsRequestUpdateGroup | GreengrassGroupsRequestUpdateGroupDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateGroupErrorBody]:
        """Updates a group.

        Args:
            group_id: The ID of the Greengrass group.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/greengrass/groups/{GroupId}"),
            path_params=[param[str]("GroupId", group_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GreengrassGroupsRequestUpdateGroup | GreengrassGroupsRequestUpdateGroupDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=update_group_error_mapper,
            request_options=request_options,
        )

    def update_logger_definition(
        self,
        logger_definition_id: str,
        *,
        body: (
            GreengrassDefinitionLoggersRequestUpdateLoggerDefinition
            | GreengrassDefinitionLoggersRequestUpdateLoggerDefinitionDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateLoggerDefinitionErrorBody]:
        """Updates a logger definition.

        Args:
            logger_definition_id: The ID of the logger definition.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/greengrass/definition/loggers/{LoggerDefinitionId}"),
            path_params=[param[str]("LoggerDefinitionId", logger_definition_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    GreengrassDefinitionLoggersRequestUpdateLoggerDefinition
                    | GreengrassDefinitionLoggersRequestUpdateLoggerDefinitionDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=update_logger_definition_error_mapper,
            request_options=request_options,
        )

    def update_resource_definition(
        self,
        resource_definition_id: str,
        *,
        body: (
            GreengrassDefinitionResourcesRequestUpdateResourceDefinition
            | GreengrassDefinitionResourcesRequestUpdateResourceDefinitionDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateResourceDefinitionErrorBody]:
        """Updates a resource definition.

        Args:
            resource_definition_id: The ID of the resource definition.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/greengrass/definition/resources/{ResourceDefinitionId}"),
            path_params=[param[str]("ResourceDefinitionId", resource_definition_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    GreengrassDefinitionResourcesRequestUpdateResourceDefinition
                    | GreengrassDefinitionResourcesRequestUpdateResourceDefinitionDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=update_resource_definition_error_mapper,
            request_options=request_options,
        )

    def update_subscription_definition(
        self,
        subscription_definition_id: str,
        *,
        body: (
            GreengrassDefinitionSubscriptionsRequestUpdateSubscriptionDefinition
            | GreengrassDefinitionSubscriptionsRequestUpdateSubscriptionDefinitionDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateSubscriptionDefinitionErrorBody]:
        """Updates a subscription definition.

        Args:
            subscription_definition_id: The ID of the subscription definition.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/greengrass/definition/subscriptions/{SubscriptionDefinitionId}"),
            path_params=[param[str]("SubscriptionDefinitionId", subscription_definition_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    GreengrassDefinitionSubscriptionsRequestUpdateSubscriptionDefinition
                    | GreengrassDefinitionSubscriptionsRequestUpdateSubscriptionDefinitionDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=update_subscription_definition_error_mapper,
            request_options=request_options,
        )


class AsyncGreengrassWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def associate_service_role_to_account(
        self,
        *,
        body: GreengrassServiceroleRequest | GreengrassServiceroleRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[AssociateServiceRoleToAccountResponse, AssociateServiceRoleToAccountErrorBody]:
        """Associates a Greengrass service role with IoT Greengrass for your Amazon Web Services account in this Amazon
        Web Services Region. IoT Greengrass uses this role to verify the identity of client devices and manage core
        device connectivity information. The role must include the AWSGreengrassResourceAccessRolePolicy managed policy
        or a custom policy that defines equivalent permissions for the IoT Greengrass features that you use. For more
        information, see Greengrass service role in the IoT Greengrass Version 2 Developer Guide.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/greengrass/servicerole"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GreengrassServiceroleRequest | GreengrassServiceroleRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[AssociateServiceRoleToAccountResponse],
            error_mapper=associate_service_role_to_account_error_mapper,
            request_options=request_options,
        )

    async def batch_associate_client_device_with_core_device(
        self,
        core_device_thing_name: str,
        *,
        body: (
            GreengrassV2CoreDevicesAssociateClientDevicesRequest
            | GreengrassV2CoreDevicesAssociateClientDevicesRequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[BatchAssociateClientDeviceWithCoreDeviceResponse, BatchAssociateClientDeviceWithCoreDeviceErrorBody]:
        """Associates a list of client devices with a core device. Use this API operation to specify which client
        devices can discover a core device through cloud discovery. With cloud discovery, client devices connect to IoT
        Greengrass to retrieve associated core devices' connectivity information and certificates. For more information,
        see Configure cloud discovery in the IoT Greengrass V2 Developer Guide. Client devices are local IoT devices
        that connect to and communicate with an IoT Greengrass core device over MQTT. You can connect client devices to
        a core device to sync MQTT messages and data to Amazon Web Services IoT Core and interact with client devices in
        Greengrass components. For more information, see Interact with local IoT devices in the IoT Greengrass V2
        Developer Guide.

        Args:
            core_device_thing_name: The name of the core device. This is also the name of the IoT thing.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default(
                "/greengrass/v2/coreDevices/{coreDeviceThingName}/associateClientDevices"
            ),
            path_params=[param[str]("coreDeviceThingName", core_device_thing_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    GreengrassV2CoreDevicesAssociateClientDevicesRequest
                    | GreengrassV2CoreDevicesAssociateClientDevicesRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[BatchAssociateClientDeviceWithCoreDeviceResponse],
            error_mapper=batch_associate_client_device_with_core_device_error_mapper,
            request_options=request_options,
        )

    async def batch_disassociate_client_device_from_core_device(
        self,
        core_device_thing_name: str,
        *,
        body: (
            GreengrassV2CoreDevicesDisassociateClientDevicesRequest
            | GreengrassV2CoreDevicesDisassociateClientDevicesRequestDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[
        BatchDisassociateClientDeviceFromCoreDeviceResponse, BatchDisassociateClientDeviceFromCoreDeviceErrorBody
    ]:
        """Disassociates a list of client devices from a core device. After you disassociate a client device from a core
        device, the client device won't be able to use cloud discovery to retrieve the core device's connectivity
        information and certificates.

        Args:
            core_device_thing_name: The name of the core device. This is also the name of the IoT thing.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default(
                "/greengrass/v2/coreDevices/{coreDeviceThingName}/disassociateClientDevices"
            ),
            path_params=[param[str]("coreDeviceThingName", core_device_thing_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    GreengrassV2CoreDevicesDisassociateClientDevicesRequest
                    | GreengrassV2CoreDevicesDisassociateClientDevicesRequestDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[BatchDisassociateClientDeviceFromCoreDeviceResponse],
            error_mapper=batch_disassociate_client_device_from_core_device_error_mapper,
            request_options=request_options,
        )

    async def cancel_deployment(
        self, deployment_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[CancelDeploymentResponse, CancelDeploymentErrorBody]:
        """Cancels a deployment. This operation cancels the deployment for devices that haven't yet received it. If a
        device already received the deployment, this operation doesn't change anything for that device.

        Args:
            deployment_id: The ID of the deployment.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/greengrass/v2/deployments/{deploymentId}/cancel"),
            path_params=[param[str]("deploymentId", deployment_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CancelDeploymentResponse],
            error_mapper=cancel_deployment_error_mapper,
            request_options=request_options,
        )

    async def create_component_version(
        self,
        *,
        body: GreengrassV2CreateComponentVersionRequest | GreengrassV2CreateComponentVersionRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateComponentVersionResponse, CreateComponentVersionErrorBody]:
        """Creates a component. Components are software that run on Greengrass core devices. After you develop and test
        a component on your core device, you can use this operation to upload your component to IoT Greengrass. Then,
        you can deploy the component to other core devices. You can use this operation to do the following: Create
        components from recipes Create a component from a recipe, which is a file that defines the component's metadata,
        parameters, dependencies, lifecycle, artifacts, and platform capability. For more information, see IoT
        Greengrass component recipe reference in the IoT Greengrass V2 Developer Guide. To create a component from a
        recipe, specify inlineRecipe when you call this operation. Create components from Lambda functions Create a
        component from an Lambda function that runs on IoT Greengrass. This creates a recipe and artifacts from the
        Lambda function's deployment package. You can use this operation to migrate Lambda functions from IoT Greengrass
        V1 to IoT Greengrass V2. This function accepts Lambda functions in all supported versions of Python, Node.js,
        and Java runtimes. IoT Greengrass doesn't apply any additional restrictions on deprecated Lambda runtime versi

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/greengrass/v2/createComponentVersion"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                GreengrassV2CreateComponentVersionRequest | GreengrassV2CreateComponentVersionRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateComponentVersionResponse],
            error_mapper=create_component_version_error_mapper,
            request_options=request_options,
        )

    async def create_connector_definition(
        self,
        *,
        x_amzn_client_token: str | None = None,
        body: GreengrassDefinitionConnectorsRequest | GreengrassDefinitionConnectorsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateConnectorDefinitionResponse, CreateConnectorDefinitionErrorBody]:
        """Creates a connector definition. You may provide the initial version of the connector definition now or use
        ''CreateConnectorDefinitionVersion'' at a later time.

        Args:
            x_amzn_client_token: A client token used to correlate requests and responses.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/greengrass/definition/connectors"),
            headers=[
                param[str | None]("X-Amzn-Client-Token", x_amzn_client_token),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[GreengrassDefinitionConnectorsRequest | GreengrassDefinitionConnectorsRequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateConnectorDefinitionResponse],
            error_mapper=create_connector_definition_error_mapper,
            request_options=request_options,
        )

    async def create_core_definition(
        self,
        *,
        x_amzn_client_token: str | None = None,
        body: GreengrassDefinitionCoresRequest | GreengrassDefinitionCoresRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateCoreDefinitionResponse, CreateCoreDefinitionErrorBody]:
        """Creates a core definition. You may provide the initial version of the core definition now or use
        ''CreateCoreDefinitionVersion'' at a later time. Greengrass groups must each contain exactly one Greengrass
        core.

        Args:
            x_amzn_client_token: A client token used to correlate requests and responses.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/greengrass/definition/cores"),
            headers=[
                param[str | None]("X-Amzn-Client-Token", x_amzn_client_token),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[GreengrassDefinitionCoresRequest | GreengrassDefinitionCoresRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateCoreDefinitionResponse],
            error_mapper=create_core_definition_error_mapper,
            request_options=request_options,
        )

    async def create_deployment(
        self,
        *,
        body: GreengrassV2DeploymentsRequest | GreengrassV2DeploymentsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateDeploymentResponse, CreateDeploymentErrorBody]:
        """Creates a continuous deployment for a target, which is a Greengrass core device or group of core devices.
        When you add a new core device to a group of core devices that has a deployment, IoT Greengrass deploys that
        group's deployment to the new device. You can define one deployment for each target. When you create a new
        deployment for a target that has an existing deployment, you replace the previous deployment. IoT Greengrass
        applies the new deployment to the target devices. Every deployment has a revision number that indicates how many
        deployment revisions you define for a target. Use this operation to create a new revision of an existing
        deployment. For more information, see the Create deployments in the IoT Greengrass V2 Developer Guide.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/greengrass/v2/deployments"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GreengrassV2DeploymentsRequest | GreengrassV2DeploymentsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateDeploymentResponse],
            error_mapper=create_deployment_error_mapper,
            request_options=request_options,
        )

    async def create_device_definition(
        self,
        *,
        x_amzn_client_token: str | None = None,
        body: GreengrassDefinitionDevicesRequest | GreengrassDefinitionDevicesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateDeviceDefinitionResponse, CreateDeviceDefinitionErrorBody]:
        """Creates a device definition. You may provide the initial version of the device definition now or use
        ''CreateDeviceDefinitionVersion'' at a later time.

        Args:
            x_amzn_client_token: A client token used to correlate requests and responses.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/greengrass/definition/devices"),
            headers=[
                param[str | None]("X-Amzn-Client-Token", x_amzn_client_token),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[GreengrassDefinitionDevicesRequest | GreengrassDefinitionDevicesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateDeviceDefinitionResponse],
            error_mapper=create_device_definition_error_mapper,
            request_options=request_options,
        )

    async def create_function_definition(
        self,
        *,
        x_amzn_client_token: str | None = None,
        body: GreengrassDefinitionFunctionsRequest | GreengrassDefinitionFunctionsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateFunctionDefinitionResponse, CreateFunctionDefinitionErrorBody]:
        """Creates a Lambda function definition which contains a list of Lambda functions and their configurations to be
        used in a group. You can create an initial version of the definition by providing a list of Lambda functions and
        their configurations now, or use ''CreateFunctionDefinitionVersion'' later.

        Args:
            x_amzn_client_token: A client token used to correlate requests and responses.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/greengrass/definition/functions"),
            headers=[
                param[str | None]("X-Amzn-Client-Token", x_amzn_client_token),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[GreengrassDefinitionFunctionsRequest | GreengrassDefinitionFunctionsRequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateFunctionDefinitionResponse],
            error_mapper=create_function_definition_error_mapper,
            request_options=request_options,
        )

    async def create_group(
        self,
        *,
        x_amzn_client_token: str | None = None,
        body: GreengrassGroupsRequest | GreengrassGroupsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateGroupResponse, CreateGroupErrorBody]:
        """Creates a group. You may provide the initial version of the group or use ''CreateGroupVersion'' at a later
        time. Tip: You can use the ''gg_group_setup'' package (https://github.com/awslabs/aws-greengrass-group-setup) as
        a library or command-line application to create and deploy Greengrass groups.

        Args:
            x_amzn_client_token: A client token used to correlate requests and responses.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/greengrass/groups"),
            headers=[
                param[str | None]("X-Amzn-Client-Token", x_amzn_client_token),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[GreengrassGroupsRequest | GreengrassGroupsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateGroupResponse],
            error_mapper=create_group_error_mapper,
            request_options=request_options,
        )

    async def create_logger_definition(
        self,
        *,
        x_amzn_client_token: str | None = None,
        body: GreengrassDefinitionLoggersRequest | GreengrassDefinitionLoggersRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateLoggerDefinitionResponse, CreateLoggerDefinitionErrorBody]:
        """Creates a logger definition. You may provide the initial version of the logger definition now or use
        ''CreateLoggerDefinitionVersion'' at a later time.

        Args:
            x_amzn_client_token: A client token used to correlate requests and responses.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/greengrass/definition/loggers"),
            headers=[
                param[str | None]("X-Amzn-Client-Token", x_amzn_client_token),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[GreengrassDefinitionLoggersRequest | GreengrassDefinitionLoggersRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateLoggerDefinitionResponse],
            error_mapper=create_logger_definition_error_mapper,
            request_options=request_options,
        )

    async def create_resource_definition(
        self,
        *,
        x_amzn_client_token: str | None = None,
        body: GreengrassDefinitionResourcesRequest | GreengrassDefinitionResourcesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateResourceDefinitionResponse, CreateResourceDefinitionErrorBody]:
        """Creates a resource definition which contains a list of resources to be used in a group. You can create an
        initial version of the definition by providing a list of resources now, or use
        ''CreateResourceDefinitionVersion'' later.

        Args:
            x_amzn_client_token: A client token used to correlate requests and responses.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/greengrass/definition/resources"),
            headers=[
                param[str | None]("X-Amzn-Client-Token", x_amzn_client_token),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[GreengrassDefinitionResourcesRequest | GreengrassDefinitionResourcesRequestDict | None](
                body
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateResourceDefinitionResponse],
            error_mapper=create_resource_definition_error_mapper,
            request_options=request_options,
        )

    async def create_software_update_job(
        self,
        *,
        x_amzn_client_token: str | None = None,
        body: GreengrassUpdatesRequest | GreengrassUpdatesRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateSoftwareUpdateJobResponse, CreateSoftwareUpdateJobErrorBody]:
        """Creates a software update for a core or group of cores (specified as an IoT thing group.) Use this to update
        the OTA Agent as well as the Greengrass core software. It makes use of the IoT Jobs feature which provides
        additional commands to manage a Greengrass core software update job.

        Args:
            x_amzn_client_token: A client token used to correlate requests and responses.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/greengrass/updates"),
            headers=[
                param[str | None]("X-Amzn-Client-Token", x_amzn_client_token),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[GreengrassUpdatesRequest | GreengrassUpdatesRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateSoftwareUpdateJobResponse],
            error_mapper=create_software_update_job_error_mapper,
            request_options=request_options,
        )

    async def create_subscription_definition(
        self,
        *,
        x_amzn_client_token: str | None = None,
        body: GreengrassDefinitionSubscriptionsRequest | GreengrassDefinitionSubscriptionsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateSubscriptionDefinitionResponse, CreateSubscriptionDefinitionErrorBody]:
        """Creates a subscription definition. You may provide the initial version of the subscription definition now or
        use ''CreateSubscriptionDefinitionVersion'' at a later time.

        Args:
            x_amzn_client_token: A client token used to correlate requests and responses.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/greengrass/definition/subscriptions"),
            headers=[
                param[str | None]("X-Amzn-Client-Token", x_amzn_client_token),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[
                GreengrassDefinitionSubscriptionsRequest | GreengrassDefinitionSubscriptionsRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateSubscriptionDefinitionResponse],
            error_mapper=create_subscription_definition_error_mapper,
            request_options=request_options,
        )

    async def delete_component(
        self, arn: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[str, DeleteComponentErrorBody]:
        """Deletes a version of a component from IoT Greengrass. This operation deletes the component's recipe and
        artifacts. As a result, deployments that refer to this component version will fail. If you have deployments that
        use this component version, you can remove the component from the deployment or update the deployment to use a
        valid version.

        Args:
            arn: The ARN of the component version.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/greengrass/v2/components/{arn}"),
            path_params=[param[str]("arn", arn)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=delete_component_error_mapper,
            request_options=request_options,
        )

    async def delete_connector_definition(
        self, connector_definition_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteConnectorDefinitionErrorBody]:
        """Deletes a connector definition.

        Args:
            connector_definition_id: The ID of the connector definition.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/greengrass/definition/connectors/{ConnectorDefinitionId}"),
            path_params=[param[str]("ConnectorDefinitionId", connector_definition_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_connector_definition_error_mapper,
            request_options=request_options,
        )

    async def delete_core_definition(
        self, core_definition_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteCoreDefinitionErrorBody]:
        """Deletes a core definition.

        Args:
            core_definition_id: The ID of the core definition.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/greengrass/definition/cores/{CoreDefinitionId}"),
            path_params=[param[str]("CoreDefinitionId", core_definition_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_core_definition_error_mapper,
            request_options=request_options,
        )

    async def delete_core_device(
        self, core_device_thing_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[str, DeleteCoreDeviceErrorBody]:
        """Deletes a Greengrass core device, which is an IoT thing. This operation removes the core device from the list
        of core devices. This operation doesn't delete the IoT thing. For more information about how to delete the IoT
        thing, see DeleteThing in the IoT API Reference.

        Args:
            core_device_thing_name: The name of the core device. This is also the name of the IoT thing.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/greengrass/v2/coreDevices/{coreDeviceThingName}"),
            path_params=[param[str]("coreDeviceThingName", core_device_thing_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=delete_core_device_error_mapper,
            request_options=request_options,
        )

    async def delete_deployment(
        self, deployment_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[str, DeleteDeploymentErrorBody]:
        """Deletes a deployment. To delete an active deployment, you must first cancel it. For more information, see
        CancelDeployment. Deleting a deployment doesn't affect core devices that run that deployment, because core
        devices store the deployment's configuration on the device. Additionally, core devices can roll back to a
        previous deployment that has been deleted.

        Args:
            deployment_id: The ID of the deployment.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/greengrass/v2/deployments/{deploymentId}"),
            path_params=[param[str]("deploymentId", deployment_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=delete_deployment_error_mapper,
            request_options=request_options,
        )

    async def delete_device_definition(
        self, device_definition_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteDeviceDefinitionErrorBody]:
        """Deletes a device definition.

        Args:
            device_definition_id: The ID of the device definition.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/greengrass/definition/devices/{DeviceDefinitionId}"),
            path_params=[param[str]("DeviceDefinitionId", device_definition_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_device_definition_error_mapper,
            request_options=request_options,
        )

    async def delete_function_definition(
        self, function_definition_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteFunctionDefinitionErrorBody]:
        """Deletes a Lambda function definition.

        Args:
            function_definition_id: The ID of the Lambda function definition.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/greengrass/definition/functions/{FunctionDefinitionId}"),
            path_params=[param[str]("FunctionDefinitionId", function_definition_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_function_definition_error_mapper,
            request_options=request_options,
        )

    async def delete_group(
        self, group_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteGroupErrorBody]:
        """Deletes a group.

        Args:
            group_id: The ID of the Greengrass group.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/greengrass/groups/{GroupId}"),
            path_params=[param[str]("GroupId", group_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_group_error_mapper,
            request_options=request_options,
        )

    async def delete_logger_definition(
        self, logger_definition_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteLoggerDefinitionErrorBody]:
        """Deletes a logger definition.

        Args:
            logger_definition_id: The ID of the logger definition.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/greengrass/definition/loggers/{LoggerDefinitionId}"),
            path_params=[param[str]("LoggerDefinitionId", logger_definition_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_logger_definition_error_mapper,
            request_options=request_options,
        )

    async def delete_resource_definition(
        self, resource_definition_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteResourceDefinitionErrorBody]:
        """Deletes a resource definition.

        Args:
            resource_definition_id: The ID of the resource definition.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/greengrass/definition/resources/{ResourceDefinitionId}"),
            path_params=[param[str]("ResourceDefinitionId", resource_definition_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_resource_definition_error_mapper,
            request_options=request_options,
        )

    async def delete_subscription_definition(
        self, subscription_definition_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DeleteSubscriptionDefinitionErrorBody]:
        """Deletes a subscription definition.

        Args:
            subscription_definition_id: The ID of the subscription definition.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/greengrass/definition/subscriptions/{SubscriptionDefinitionId}"),
            path_params=[param[str]("SubscriptionDefinitionId", subscription_definition_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=delete_subscription_definition_error_mapper,
            request_options=request_options,
        )

    async def describe_component(
        self, arn: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DescribeComponentResponse, DescribeComponentErrorBody]:
        """Retrieves metadata for a version of a component.

        Args:
            arn: The ARN of the component version.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/greengrass/v2/components/{arn}/metadata"),
            path_params=[param[str]("arn", arn)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DescribeComponentResponse],
            error_mapper=describe_component_error_mapper,
            request_options=request_options,
        )

    async def disassociate_service_role_from_account(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DisassociateServiceRoleFromAccountResponse, DisassociateServiceRoleFromAccountErrorBody]:
        """Disassociates the Greengrass service role from IoT Greengrass for your Amazon Web Services account in this
        Amazon Web Services Region. Without a service role, IoT Greengrass can't verify the identity of client devices
        or manage core device connectivity information. For more information, see Greengrass service role in the IoT
        Greengrass Version 2 Developer Guide.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/greengrass/servicerole"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[DisassociateServiceRoleFromAccountResponse],
            error_mapper=disassociate_service_role_from_account_error_mapper,
            request_options=request_options,
        )

    async def get_component(
        self,
        arn: str,
        *,
        recipe_output_format: RecipeOutputFormatGetComponentOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetComponentResponse, GetComponentErrorBody]:
        """Gets the recipe for a version of a component.

        Args:
            arn: The ARN of the component version.
            recipe_output_format: The format of the recipe.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/greengrass/v2/components/{arn}"),
            path_params=[param[str]("arn", arn)],
            query_params=[
                param[RecipeOutputFormatGetComponentOrStr | None]("recipeOutputFormat", recipe_output_format),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetComponentResponse],
            error_mapper=get_component_error_mapper,
            request_options=request_options,
        )

    async def get_component_version_artifact(
        self,
        arn: str,
        artifact_name: str,
        *,
        s3_endpoint_type: S3EndpointTypeOrStr | None = None,
        x_amz_iot_endpoint_type: XAmzIotEndpointTypeOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetComponentVersionArtifactResponse, GetComponentVersionArtifactErrorBody]:
        """Gets the pre-signed URL to download a public or a Lambda component artifact. Core devices call this operation
        to identify the URL that they can use to download an artifact to install.

        Args:
            arn: The ARN of the component version. Specify the ARN of a public or a Lambda component version.
            artifact_name: The name of the artifact. You can use the GetComponent operation to download the component
                recipe, which includes the URI of the artifact. The artifact name is the section of the URI after the
                scheme. For example, in the artifact URI greengrass:SomeArtifact.zip, the artifact name is
                SomeArtifact.zip.
            s3_endpoint_type: Specifies the endpoint to use when getting Amazon S3 pre-signed URLs. All Amazon Web
                Services Regions except US East (N. Virginia) use REGIONAL in all cases. In the US East (N. Virginia)
                Region the default is GLOBAL, but you can change it to REGIONAL with this parameter.
            x_amz_iot_endpoint_type: Determines if the Amazon S3 URL returned is a FIPS pre-signed URL endpoint. Specify
                fips if you want the returned Amazon S3 pre-signed URL to point to an Amazon S3 FIPS endpoint. If you
                don't specify a value, the default is standard.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/greengrass/v2/components/{arn}/artifacts/{artifactName+}"),
            path_params=[param[str]("arn", arn), param[str]("artifactName", artifact_name)],
            query_params=[param[S3EndpointTypeOrStr | None]("s3EndpointType", s3_endpoint_type)],
            headers=[param[XAmzIotEndpointTypeOrStr | None]("x-amz-iot-endpoint-type", x_amz_iot_endpoint_type)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetComponentVersionArtifactResponse],
            error_mapper=get_component_version_artifact_error_mapper,
            request_options=request_options,
        )

    async def get_connectivity_info(
        self, thing_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetConnectivityInfoResponse, GetConnectivityInfoErrorBody]:
        """Retrieves connectivity information for a Greengrass core device. Connectivity information includes endpoints
        and ports where client devices can connect to an MQTT broker on the core device. When a client device calls the
        IoT Greengrass discovery API, IoT Greengrass returns connectivity information for all of the core devices where
        the client device can connect. For more information, see Connect client devices to core devices in the IoT
        Greengrass Version 2 Developer Guide.

        Args:
            thing_name: The name of the core device. This is also the name of the IoT thing.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/greengrass/things/{thingName}/connectivityInfo"),
            path_params=[param[str]("thingName", thing_name)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetConnectivityInfoResponse],
            error_mapper=get_connectivity_info_error_mapper,
            request_options=request_options,
        )

    async def get_connectivity_info1(
        self, thing_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GreengrassGetConnectivityInfoResponse, GetConnectivityInfo1ErrorBody]:
        """Retrieves the connectivity information for a core.

        Args:
            thing_name: The thing name.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/greengrass/things/{ThingName}/connectivityInfo"),
            path_params=[param[str]("ThingName", thing_name)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GreengrassGetConnectivityInfoResponse],
            error_mapper=get_connectivity_info1_error_mapper,
            request_options=request_options,
        )

    async def get_connector_definition(
        self, connector_definition_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetConnectorDefinitionResponse, GetConnectorDefinitionErrorBody]:
        """Retrieves information about a connector definition.

        Args:
            connector_definition_id: The ID of the connector definition.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/greengrass/definition/connectors/{ConnectorDefinitionId}"),
            path_params=[param[str]("ConnectorDefinitionId", connector_definition_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetConnectorDefinitionResponse],
            error_mapper=get_connector_definition_error_mapper,
            request_options=request_options,
        )

    async def get_core_definition(
        self, core_definition_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetCoreDefinitionResponse, GetCoreDefinitionErrorBody]:
        """Retrieves information about a core definition version.

        Args:
            core_definition_id: The ID of the core definition.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/greengrass/definition/cores/{CoreDefinitionId}"),
            path_params=[param[str]("CoreDefinitionId", core_definition_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetCoreDefinitionResponse],
            error_mapper=get_core_definition_error_mapper,
            request_options=request_options,
        )

    async def get_core_device(
        self, core_device_thing_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetCoreDeviceResponse, GetCoreDeviceErrorBody]:
        """Retrieves metadata for a Greengrass core device. IoT Greengrass relies on individual devices to send status
        updates to the Amazon Web Services Cloud. If the IoT Greengrass Core software isn't running on the device, or if
        device isn't connected to the Amazon Web Services Cloud, then the reported status of that device might not
        reflect its current status. The status timestamp indicates when the device status was last updated. Core devices
        send status updates at the following times: When the IoT Greengrass Core software starts When the core device
        receives a deployment from the Amazon Web Services Cloud When the status of any component on the core device
        becomes BROKEN At a regular interval that you can configure, which defaults to 24 hours For IoT Greengrass Core
        v2.7.0, the core device sends status updates upon local deployment and cloud deployment

        Args:
            core_device_thing_name: The name of the core device. This is also the name of the IoT thing.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/greengrass/v2/coreDevices/{coreDeviceThingName}"),
            path_params=[param[str]("coreDeviceThingName", core_device_thing_name)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetCoreDeviceResponse],
            error_mapper=get_core_device_error_mapper,
            request_options=request_options,
        )

    async def get_deployment(
        self, deployment_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetDeploymentResponse, GetDeploymentErrorBody]:
        """Gets a deployment. Deployments define the components that run on Greengrass core devices.

        Args:
            deployment_id: The ID of the deployment.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/greengrass/v2/deployments/{deploymentId}"),
            path_params=[param[str]("deploymentId", deployment_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetDeploymentResponse],
            error_mapper=get_deployment_error_mapper,
            request_options=request_options,
        )

    async def get_device_definition(
        self, device_definition_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetDeviceDefinitionResponse, GetDeviceDefinitionErrorBody]:
        """Retrieves information about a device definition.

        Args:
            device_definition_id: The ID of the device definition.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/greengrass/definition/devices/{DeviceDefinitionId}"),
            path_params=[param[str]("DeviceDefinitionId", device_definition_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetDeviceDefinitionResponse],
            error_mapper=get_device_definition_error_mapper,
            request_options=request_options,
        )

    async def get_function_definition(
        self, function_definition_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetFunctionDefinitionResponse, GetFunctionDefinitionErrorBody]:
        """Retrieves information about a Lambda function definition, including its creation time and latest version.

        Args:
            function_definition_id: The ID of the Lambda function definition.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/greengrass/definition/functions/{FunctionDefinitionId}"),
            path_params=[param[str]("FunctionDefinitionId", function_definition_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetFunctionDefinitionResponse],
            error_mapper=get_function_definition_error_mapper,
            request_options=request_options,
        )

    async def get_group(
        self, group_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetGroupResponse, GetGroupErrorBody]:
        """Retrieves information about a group.

        Args:
            group_id: The ID of the Greengrass group.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/greengrass/groups/{GroupId}"),
            path_params=[param[str]("GroupId", group_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetGroupResponse],
            error_mapper=get_group_error_mapper,
            request_options=request_options,
        )

    async def get_logger_definition(
        self, logger_definition_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetLoggerDefinitionResponse, GetLoggerDefinitionErrorBody]:
        """Retrieves information about a logger definition.

        Args:
            logger_definition_id: The ID of the logger definition.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/greengrass/definition/loggers/{LoggerDefinitionId}"),
            path_params=[param[str]("LoggerDefinitionId", logger_definition_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetLoggerDefinitionResponse],
            error_mapper=get_logger_definition_error_mapper,
            request_options=request_options,
        )

    async def get_resource_definition(
        self, resource_definition_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetResourceDefinitionResponse, GetResourceDefinitionErrorBody]:
        """Retrieves information about a resource definition, including its creation time and latest version.

        Args:
            resource_definition_id: The ID of the resource definition.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/greengrass/definition/resources/{ResourceDefinitionId}"),
            path_params=[param[str]("ResourceDefinitionId", resource_definition_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetResourceDefinitionResponse],
            error_mapper=get_resource_definition_error_mapper,
            request_options=request_options,
        )

    async def get_service_role_for_account(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetServiceRoleForAccountResponse, GetServiceRoleForAccountErrorBody]:
        """Gets the service role associated with IoT Greengrass for your Amazon Web Services account in this Amazon Web
        Services Region. IoT Greengrass uses this role to verify the identity of client devices and manage core device
        connectivity information. For more information, see Greengrass service role in the IoT Greengrass Version 2
        Developer Guide.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/greengrass/servicerole"),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetServiceRoleForAccountResponse],
            error_mapper=get_service_role_for_account_error_mapper,
            request_options=request_options,
        )

    async def get_subscription_definition(
        self, subscription_definition_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetSubscriptionDefinitionResponse, GetSubscriptionDefinitionErrorBody]:
        """Retrieves information about a subscription definition.

        Args:
            subscription_definition_id: The ID of the subscription definition.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/greengrass/definition/subscriptions/{SubscriptionDefinitionId}"),
            path_params=[param[str]("SubscriptionDefinitionId", subscription_definition_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetSubscriptionDefinitionResponse],
            error_mapper=get_subscription_definition_error_mapper,
            request_options=request_options,
        )

    async def list_bulk_deployments(
        self,
        *,
        max_results: str | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListBulkDeploymentsResponse, ListBulkDeploymentsErrorBody]:
        """Returns a list of bulk deployments.

        Args:
            max_results: The maximum number of results to be returned per request.
            next_token: The token for the next set of results, or ''null'' if there are no additional results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/greengrass/bulk/deployments"),
            query_params=[param[str | None]("MaxResults", max_results), param[str | None]("NextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListBulkDeploymentsResponse],
            error_mapper=list_bulk_deployments_error_mapper,
            request_options=request_options,
        )

    async def list_client_devices_associated_with_core_device(
        self,
        core_device_thing_name: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[
        ListClientDevicesAssociatedWithCoreDeviceResponse, ListClientDevicesAssociatedWithCoreDeviceErrorBody
    ]:
        """Retrieves a paginated list of client devices that are associated with a core device.

        Args:
            core_device_thing_name: The name of the core device. This is also the name of the IoT thing.
            max_results: The maximum number of results to be returned per paginated request.
            next_token: The token to be used for the next set of paginated results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default(
                "/greengrass/v2/coreDevices/{coreDeviceThingName}/associatedClientDevices"
            ),
            path_params=[param[str]("coreDeviceThingName", core_device_thing_name)],
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListClientDevicesAssociatedWithCoreDeviceResponse],
            error_mapper=list_client_devices_associated_with_core_device_error_mapper,
            request_options=request_options,
        )

    async def list_component_versions(
        self,
        arn: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListComponentVersionsResponse, ListComponentVersionsErrorBody]:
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
            error_mapper=list_component_versions_error_mapper,
            request_options=request_options,
        )

    async def list_components(
        self,
        *,
        scope: ScopeOrStr | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListComponentsResponse, ListComponentsErrorBody]:
        """Retrieves a paginated list of component summaries. This list includes components that you have permission to
        view.

        Args:
            scope: The scope of the components to list. Default: PRIVATE
            max_results: The maximum number of results to be returned per paginated request.
            next_token: The token to be used for the next set of paginated results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/greengrass/v2/components"),
            query_params=[
                param[ScopeOrStr | None]("scope", scope),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListComponentsResponse],
            error_mapper=list_components_error_mapper,
            request_options=request_options,
        )

    async def list_connector_definitions(
        self,
        *,
        max_results: str | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListConnectorDefinitionsResponse, RawError]:
        """Retrieves a list of connector definitions.

        Args:
            max_results: The maximum number of results to be returned per request.
            next_token: The token for the next set of results, or ''null'' if there are no additional results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/greengrass/definition/connectors"),
            query_params=[param[str | None]("MaxResults", max_results), param[str | None]("NextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListConnectorDefinitionsResponse],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def list_core_definitions(
        self,
        *,
        max_results: str | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListCoreDefinitionsResponse, RawError]:
        """Retrieves a list of core definitions.

        Args:
            max_results: The maximum number of results to be returned per request.
            next_token: The token for the next set of results, or ''null'' if there are no additional results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/greengrass/definition/cores"),
            query_params=[param[str | None]("MaxResults", max_results), param[str | None]("NextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListCoreDefinitionsResponse],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def list_core_devices(
        self,
        *,
        thing_group_arn: str | None = None,
        status: StatusListCoreDevicesOrStr | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        runtime: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListCoreDevicesResponse, ListCoreDevicesErrorBody]:
        """Retrieves a paginated list of Greengrass core devices. IoT Greengrass relies on individual devices to send
        status updates to the Amazon Web Services Cloud. If the IoT Greengrass Core software isn't running on the
        device, or if device isn't connected to the Amazon Web Services Cloud, then the reported status of that device
        might not reflect its current status. The status timestamp indicates when the device status was last updated.
        Core devices send status updates at the following times: When the IoT Greengrass Core software starts When the
        core device receives a deployment from the Amazon Web Services Cloud For Greengrass nucleus 2.12.2 and earlier,
        the core device sends status updates when the status of any component on the core device becomes ERRORED or
        BROKEN. For Greengrass nucleus 2.12.3 and later, the core device sends status updates when the status of any
        component on the core device becomes ERRORED, BROKEN, RUNNING, or FINISHED. At a regular interval that you can
        configure, which defaults to 24 hours For IoT Greengrass Core v2.7.0, the core device sends status updates upon
        local deployment and cloud deployment

        Args:
            thing_group_arn: The ARN of the IoT thing group by which to filter. If you specify this parameter, the list
                includes only core devices that have successfully deployed a deployment that targets the thing group.
                When you remove a core device from a thing group, the list continues to include that core device.
            status: The core device status by which to filter. If you specify this parameter, the list includes only
                core devices that have this status. Choose one of the following options: HEALTHY – The IoT Greengrass
                Core software and all components run on the core device without issue. UNHEALTHY – The IoT Greengrass
                Core software or a component is in a failed state on the core device.
            max_results: The maximum number of results to be returned per paginated request.
            next_token: The token to be used for the next set of paginated results.
            runtime: The runtime to be used by the core device. The runtime can be: aws_nucleus_classic aws_nucleus_lite
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/greengrass/v2/coreDevices"),
            query_params=[
                param[str | None]("thingGroupArn", thing_group_arn),
                param[StatusListCoreDevicesOrStr | None]("status", status),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
                param[str | None]("runtime", runtime),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListCoreDevicesResponse],
            error_mapper=list_core_devices_error_mapper,
            request_options=request_options,
        )

    async def list_deployments(
        self,
        *,
        target_arn: str | None = None,
        history_filter: HistoryFilterOrStr | None = None,
        parent_target_arn: str | None = None,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListDeploymentsResponse, ListDeploymentsErrorBody]:
        """Retrieves a paginated list of deployments.

        Args:
            target_arn: The ARN of the target IoT thing or thing group.
            history_filter: The filter for the list of deployments. Choose one of the following options: ALL – The list
                includes all deployments. LATEST_ONLY – The list includes only the latest revision of each deployment.
                Default: LATEST_ONLY
            parent_target_arn: The parent deployment's target ARN within a subdeployment.
            max_results: The maximum number of results to be returned per paginated request. Default: 50
            next_token: The token to be used for the next set of paginated results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/greengrass/v2/deployments"),
            query_params=[
                param[str | None]("targetArn", target_arn),
                param[HistoryFilterOrStr | None]("historyFilter", history_filter),
                param[str | None]("parentTargetArn", parent_target_arn),
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListDeploymentsResponse],
            error_mapper=list_deployments_error_mapper,
            request_options=request_options,
        )

    async def list_device_definitions(
        self,
        *,
        max_results: str | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListDeviceDefinitionsResponse, RawError]:
        """Retrieves a list of device definitions.

        Args:
            max_results: The maximum number of results to be returned per request.
            next_token: The token for the next set of results, or ''null'' if there are no additional results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/greengrass/definition/devices"),
            query_params=[param[str | None]("MaxResults", max_results), param[str | None]("NextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListDeviceDefinitionsResponse],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def list_effective_deployments(
        self,
        core_device_thing_name: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListEffectiveDeploymentsResponse, ListEffectiveDeploymentsErrorBody]:
        """Retrieves a paginated list of deployment jobs that IoT Greengrass sends to Greengrass core devices.

        Args:
            core_device_thing_name: The name of the core device. This is also the name of the IoT thing.
            max_results: The maximum number of results to be returned per paginated request.
            next_token: The token to be used for the next set of paginated results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/greengrass/v2/coreDevices/{coreDeviceThingName}/effectiveDeployments"),
            path_params=[param[str]("coreDeviceThingName", core_device_thing_name)],
            query_params=[param[int | None]("maxResults", max_results), param[str | None]("nextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListEffectiveDeploymentsResponse],
            error_mapper=list_effective_deployments_error_mapper,
            request_options=request_options,
        )

    async def list_function_definitions(
        self,
        *,
        max_results: str | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListFunctionDefinitionsResponse, RawError]:
        """Retrieves a list of Lambda function definitions.

        Args:
            max_results: The maximum number of results to be returned per request.
            next_token: The token for the next set of results, or ''null'' if there are no additional results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/greengrass/definition/functions"),
            query_params=[param[str | None]("MaxResults", max_results), param[str | None]("NextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListFunctionDefinitionsResponse],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def list_groups(
        self,
        *,
        max_results: str | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListGroupsResponse, RawError]:
        """Retrieves a list of groups.

        Args:
            max_results: The maximum number of results to be returned per request.
            next_token: The token for the next set of results, or ''null'' if there are no additional results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/greengrass/groups"),
            query_params=[param[str | None]("MaxResults", max_results), param[str | None]("NextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListGroupsResponse],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def list_installed_components(
        self,
        core_device_thing_name: str,
        *,
        max_results: int | None = None,
        next_token: str | None = None,
        topology_filter: TopologyFilterOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListInstalledComponentsResponse, ListInstalledComponentsErrorBody]:
        """Retrieves a paginated list of the components that a Greengrass core device runs. By default, this list
        doesn't include components that are deployed as dependencies of other components. To include dependencies in the
        response, set the topologyFilter parameter to ALL. IoT Greengrass relies on individual devices to send status
        updates to the Amazon Web Services Cloud. If the IoT Greengrass Core software isn't running on the device, or if
        device isn't connected to the Amazon Web Services Cloud, then the reported status of that device might not
        reflect its current status. The status timestamp indicates when the device status was last updated. Core devices
        send status updates at the following times: When the IoT Greengrass Core software starts When the core device
        receives a deployment from the Amazon Web Services Cloud When the status of any component on the core device
        becomes BROKEN At a regular interval that you can configure, which defaults to 24 hours For IoT Greengrass Core
        v2.7.0, the core device sends status updates upon local deployment and cloud deployment

        Args:
            core_device_thing_name: The name of the core device. This is also the name of the IoT thing.
            max_results: The maximum number of results to be returned per paginated request.
            next_token: The token to be used for the next set of paginated results.
            topology_filter: The filter for the list of components. Choose from the following options: ALL – The list
                includes all components installed on the core device. ROOT – The list includes only root components,
                which are components that you specify in a deployment. When you choose this option, the list doesn't
                include components that the core device installs as dependencies of other components. Default: ROOT
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/greengrass/v2/coreDevices/{coreDeviceThingName}/installedComponents"),
            path_params=[param[str]("coreDeviceThingName", core_device_thing_name)],
            query_params=[
                param[int | None]("maxResults", max_results),
                param[str | None]("nextToken", next_token),
                param[TopologyFilterOrStr | None]("topologyFilter", topology_filter),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListInstalledComponentsResponse],
            error_mapper=list_installed_components_error_mapper,
            request_options=request_options,
        )

    async def list_logger_definitions(
        self,
        *,
        max_results: str | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListLoggerDefinitionsResponse, RawError]:
        """Retrieves a list of logger definitions.

        Args:
            max_results: The maximum number of results to be returned per request.
            next_token: The token for the next set of results, or ''null'' if there are no additional results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/greengrass/definition/loggers"),
            query_params=[param[str | None]("MaxResults", max_results), param[str | None]("NextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListLoggerDefinitionsResponse],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def list_resource_definitions(
        self,
        *,
        max_results: str | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListResourceDefinitionsResponse, RawError]:
        """Retrieves a list of resource definitions.

        Args:
            max_results: The maximum number of results to be returned per request.
            next_token: The token for the next set of results, or ''null'' if there are no additional results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/greengrass/definition/resources"),
            query_params=[param[str | None]("MaxResults", max_results), param[str | None]("NextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListResourceDefinitionsResponse],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def list_subscription_definitions(
        self,
        *,
        max_results: str | None = None,
        next_token: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListSubscriptionDefinitionsResponse, RawError]:
        """Retrieves a list of subscription definitions.

        Args:
            max_results: The maximum number of results to be returned per request.
            next_token: The token for the next set of results, or ''null'' if there are no additional results.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/greengrass/definition/subscriptions"),
            query_params=[param[str | None]("MaxResults", max_results), param[str | None]("NextToken", next_token)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListSubscriptionDefinitionsResponse],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def resolve_component_candidates(
        self,
        *,
        body: (
            GreengrassV2ResolveComponentCandidatesRequest | GreengrassV2ResolveComponentCandidatesRequestDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ResolveComponentCandidatesResponse, ResolveComponentCandidatesErrorBody]:
        """Retrieves a list of components that meet the component, version, and platform requirements of a deployment.
        Greengrass core devices call this operation when they receive a deployment to identify the components to
        install. This operation identifies components that meet all dependency requirements for a deployment. If the
        requirements conflict, then this operation returns an error and the deployment fails. For example, this occurs
        if component A requires version >2.0.0 and component B requires version of a component dependency. When you
        specify the component candidates to resolve, IoT Greengrass compares each component's digest from the core
        device with the component's digest in the Amazon Web Services Cloud. If the digests don't match, then IoT
        Greengrass specifies to use the version from the Amazon Web Services Cloud. To use this operation, you must use
        the data plane API endpoint and authenticate with an IoT device certificate. For more information, see IoT
        Greengrass endpoints and quotas.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/greengrass/v2/resolveComponentCandidates"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                GreengrassV2ResolveComponentCandidatesRequest | GreengrassV2ResolveComponentCandidatesRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ResolveComponentCandidatesResponse],
            error_mapper=resolve_component_candidates_error_mapper,
            request_options=request_options,
        )

    async def start_bulk_deployment(
        self,
        *,
        x_amzn_client_token: str | None = None,
        body: GreengrassBulkDeploymentsRequest | GreengrassBulkDeploymentsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[StartBulkDeploymentResponse, StartBulkDeploymentErrorBody]:
        """Deploys multiple groups in one operation. This action starts the bulk deployment of a specified set of group
        versions. Each group version deployment will be triggered with an adaptive rate that has a fixed upper limit. We
        recommend that you include an ''X-Amzn-Client-Token'' token in every ''StartBulkDeployment'' request. These
        requests are idempotent with respect to the token and the request parameters.

        Args:
            x_amzn_client_token: A client token used to correlate requests and responses.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/greengrass/bulk/deployments"),
            headers=[
                param[str | None]("X-Amzn-Client-Token", x_amzn_client_token),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=json_body[GreengrassBulkDeploymentsRequest | GreengrassBulkDeploymentsRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[StartBulkDeploymentResponse],
            error_mapper=start_bulk_deployment_error_mapper,
            request_options=request_options,
        )

    async def update_connectivity_info(
        self,
        thing_name: str,
        *,
        body: GreengrassThingsConnectivityInfoRequest | GreengrassThingsConnectivityInfoRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[UpdateConnectivityInfoResponse, UpdateConnectivityInfoErrorBody]:
        """Updates connectivity information for a Greengrass core device. Connectivity information includes endpoints
        and ports where client devices can connect to an MQTT broker on the core device. When a client device calls the
        IoT Greengrass discovery API, IoT Greengrass returns connectivity information for all of the core devices where
        the client device can connect. For more information, see Connect client devices to core devices in the IoT
        Greengrass Version 2 Developer Guide.

        Args:
            thing_name: The name of the core device. This is also the name of the IoT thing.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/greengrass/things/{thingName}/connectivityInfo"),
            path_params=[param[str]("thingName", thing_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                GreengrassThingsConnectivityInfoRequest | GreengrassThingsConnectivityInfoRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[UpdateConnectivityInfoResponse],
            error_mapper=update_connectivity_info_error_mapper,
            request_options=request_options,
        )

    async def update_connectivity_info1(
        self,
        thing_name: str,
        *,
        body: (
            GreengrassThingsConnectivityInfoRequestUpdateConnectivityInfo
            | GreengrassThingsConnectivityInfoRequestUpdateConnectivityInfoDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GreengrassUpdateConnectivityInfoResponse, UpdateConnectivityInfo1ErrorBody]:
        """Updates the connectivity information for the core. Any devices that belong to the group which has this core
        will receive this information in order to find the location of the core and connect to it.

        Args:
            thing_name: The thing name.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/greengrass/things/{ThingName}/connectivityInfo"),
            path_params=[param[str]("ThingName", thing_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    GreengrassThingsConnectivityInfoRequestUpdateConnectivityInfo
                    | GreengrassThingsConnectivityInfoRequestUpdateConnectivityInfoDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GreengrassUpdateConnectivityInfoResponse],
            error_mapper=update_connectivity_info1_error_mapper,
            request_options=request_options,
        )

    async def update_connector_definition(
        self,
        connector_definition_id: str,
        *,
        body: (
            GreengrassDefinitionConnectorsRequestUpdateConnectorDefinition
            | GreengrassDefinitionConnectorsRequestUpdateConnectorDefinitionDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateConnectorDefinitionErrorBody]:
        """Updates a connector definition.

        Args:
            connector_definition_id: The ID of the connector definition.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/greengrass/definition/connectors/{ConnectorDefinitionId}"),
            path_params=[param[str]("ConnectorDefinitionId", connector_definition_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    GreengrassDefinitionConnectorsRequestUpdateConnectorDefinition
                    | GreengrassDefinitionConnectorsRequestUpdateConnectorDefinitionDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=update_connector_definition_error_mapper,
            request_options=request_options,
        )

    async def update_core_definition(
        self,
        core_definition_id: str,
        *,
        body: (
            GreengrassDefinitionCoresRequestUpdateCoreDefinition
            | GreengrassDefinitionCoresRequestUpdateCoreDefinitionDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateCoreDefinitionErrorBody]:
        """Updates a core definition.

        Args:
            core_definition_id: The ID of the core definition.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/greengrass/definition/cores/{CoreDefinitionId}"),
            path_params=[param[str]("CoreDefinitionId", core_definition_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    GreengrassDefinitionCoresRequestUpdateCoreDefinition
                    | GreengrassDefinitionCoresRequestUpdateCoreDefinitionDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=update_core_definition_error_mapper,
            request_options=request_options,
        )

    async def update_device_definition(
        self,
        device_definition_id: str,
        *,
        body: (
            GreengrassDefinitionDevicesRequestUpdateDeviceDefinition
            | GreengrassDefinitionDevicesRequestUpdateDeviceDefinitionDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateDeviceDefinitionErrorBody]:
        """Updates a device definition.

        Args:
            device_definition_id: The ID of the device definition.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/greengrass/definition/devices/{DeviceDefinitionId}"),
            path_params=[param[str]("DeviceDefinitionId", device_definition_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    GreengrassDefinitionDevicesRequestUpdateDeviceDefinition
                    | GreengrassDefinitionDevicesRequestUpdateDeviceDefinitionDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=update_device_definition_error_mapper,
            request_options=request_options,
        )

    async def update_function_definition(
        self,
        function_definition_id: str,
        *,
        body: (
            GreengrassDefinitionFunctionsRequestUpdateFunctionDefinition
            | GreengrassDefinitionFunctionsRequestUpdateFunctionDefinitionDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateFunctionDefinitionErrorBody]:
        """Updates a Lambda function definition.

        Args:
            function_definition_id: The ID of the Lambda function definition.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/greengrass/definition/functions/{FunctionDefinitionId}"),
            path_params=[param[str]("FunctionDefinitionId", function_definition_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    GreengrassDefinitionFunctionsRequestUpdateFunctionDefinition
                    | GreengrassDefinitionFunctionsRequestUpdateFunctionDefinitionDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=update_function_definition_error_mapper,
            request_options=request_options,
        )

    async def update_group(
        self,
        group_id: str,
        *,
        body: GreengrassGroupsRequestUpdateGroup | GreengrassGroupsRequestUpdateGroupDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateGroupErrorBody]:
        """Updates a group.

        Args:
            group_id: The ID of the Greengrass group.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/greengrass/groups/{GroupId}"),
            path_params=[param[str]("GroupId", group_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[GreengrassGroupsRequestUpdateGroup | GreengrassGroupsRequestUpdateGroupDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=update_group_error_mapper,
            request_options=request_options,
        )

    async def update_logger_definition(
        self,
        logger_definition_id: str,
        *,
        body: (
            GreengrassDefinitionLoggersRequestUpdateLoggerDefinition
            | GreengrassDefinitionLoggersRequestUpdateLoggerDefinitionDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateLoggerDefinitionErrorBody]:
        """Updates a logger definition.

        Args:
            logger_definition_id: The ID of the logger definition.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/greengrass/definition/loggers/{LoggerDefinitionId}"),
            path_params=[param[str]("LoggerDefinitionId", logger_definition_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    GreengrassDefinitionLoggersRequestUpdateLoggerDefinition
                    | GreengrassDefinitionLoggersRequestUpdateLoggerDefinitionDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=update_logger_definition_error_mapper,
            request_options=request_options,
        )

    async def update_resource_definition(
        self,
        resource_definition_id: str,
        *,
        body: (
            GreengrassDefinitionResourcesRequestUpdateResourceDefinition
            | GreengrassDefinitionResourcesRequestUpdateResourceDefinitionDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateResourceDefinitionErrorBody]:
        """Updates a resource definition.

        Args:
            resource_definition_id: The ID of the resource definition.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/greengrass/definition/resources/{ResourceDefinitionId}"),
            path_params=[param[str]("ResourceDefinitionId", resource_definition_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    GreengrassDefinitionResourcesRequestUpdateResourceDefinition
                    | GreengrassDefinitionResourcesRequestUpdateResourceDefinitionDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=update_resource_definition_error_mapper,
            request_options=request_options,
        )

    async def update_subscription_definition(
        self,
        subscription_definition_id: str,
        *,
        body: (
            GreengrassDefinitionSubscriptionsRequestUpdateSubscriptionDefinition
            | GreengrassDefinitionSubscriptionsRequestUpdateSubscriptionDefinitionDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UpdateSubscriptionDefinitionErrorBody]:
        """Updates a subscription definition.

        Args:
            subscription_definition_id: The ID of the subscription definition.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/greengrass/definition/subscriptions/{SubscriptionDefinitionId}"),
            path_params=[param[str]("SubscriptionDefinitionId", subscription_definition_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                (
                    GreengrassDefinitionSubscriptionsRequestUpdateSubscriptionDefinition
                    | GreengrassDefinitionSubscriptionsRequestUpdateSubscriptionDefinitionDict
                    | None
                )
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=update_subscription_definition_error_mapper,
            request_options=request_options,
        )
