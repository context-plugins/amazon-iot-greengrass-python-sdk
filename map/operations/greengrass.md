<!-- Generated file — do not edit; regenerated with the SDK. -->

# Greengrass — operations

Accessor: `client.greengrass` · Source: `amazon_iot_greengrass/apis/greengrass.py` · 71 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.greengrass.associate_service_role_to_account

- **Route**: `PUT /greengrass/servicerole`
- **Auth**: `sigv4`
- **Signature**: `def associate_service_role_to_account(*, body: GreengrassServiceroleRequest | GreengrassServiceroleRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `AssociateServiceRoleToAccountResponse`
- **Returns (raw)**: `ApiResult[AssociateServiceRoleToAccountResponse, AssociateServiceRoleToAccountErrorBody]`
- **Error**: `AssociateServiceRoleToAccountErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GreengrassServiceroleRequest` | `amazon_iot_greengrass/models/greengrass_servicerole_request.py` |
| `GreengrassServiceroleRequestDict` | `amazon_iot_greengrass/models/greengrass_servicerole_request.py` |
| `AssociateServiceRoleToAccountResponse` | `amazon_iot_greengrass/models/associate_service_role_to_account_response.py` |
| `AssociateServiceRoleToAccountErrorBody` | `amazon_iot_greengrass/errors/associate_service_role_to_account_error.py` |
| `ValidationException` | `amazon_iot_greengrass/models/validation_exception.py` |
| `InternalServerException` | `amazon_iot_greengrass/models/internal_server_exception.py` |

### client.greengrass.batch_associate_client_device_with_core_device

- **Route**: `POST /greengrass/v2/coreDevices/{coreDeviceThingName}/associateClientDevices`
- **Auth**: `sigv4`
- **Signature**: `def batch_associate_client_device_with_core_device(core_device_thing_name: str, *, body: GreengrassV2CoreDevicesAssociateClientDevicesRequest | GreengrassV2CoreDevicesAssociateClientDevicesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `core_device_thing_name`
- **Params**: `core_device_thing_name` — path `coreDeviceThingName` · `body` — JSON body
- **Returns (parsed)**: `BatchAssociateClientDeviceWithCoreDeviceResponse`
- **Returns (raw)**: `ApiResult[BatchAssociateClientDeviceWithCoreDeviceResponse, BatchAssociateClientDeviceWithCoreDeviceErrorBody]`
- **Error**: `BatchAssociateClientDeviceWithCoreDeviceErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GreengrassV2CoreDevicesAssociateClientDevicesRequest` | `amazon_iot_greengrass/models/greengrass_v2_core_devices_associate_client_devices_request.py` |
| `GreengrassV2CoreDevicesAssociateClientDevicesRequestDict` | `amazon_iot_greengrass/models/greengrass_v2_core_devices_associate_client_devices_request.py` |
| `BatchAssociateClientDeviceWithCoreDeviceResponse` | `amazon_iot_greengrass/models/batch_associate_client_device_with_core_device_response.py` |
| `BatchAssociateClientDeviceWithCoreDeviceErrorBody` | `amazon_iot_greengrass/errors/batch_associate_client_device_with_core_device_error.py` |
| `ValidationException` | `amazon_iot_greengrass/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_iot_greengrass/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_iot_greengrass/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_iot_greengrass/models/throttling_exception.py` |
| `InternalServerException` | `amazon_iot_greengrass/models/internal_server_exception.py` |

### client.greengrass.batch_disassociate_client_device_from_core_device

- **Route**: `POST /greengrass/v2/coreDevices/{coreDeviceThingName}/disassociateClientDevices`
- **Auth**: `sigv4`
- **Signature**: `def batch_disassociate_client_device_from_core_device(core_device_thing_name: str, *, body: GreengrassV2CoreDevicesDisassociateClientDevicesRequest | GreengrassV2CoreDevicesDisassociateClientDevicesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `core_device_thing_name`
- **Params**: `core_device_thing_name` — path `coreDeviceThingName` · `body` — JSON body
- **Returns (parsed)**: `BatchDisassociateClientDeviceFromCoreDeviceResponse`
- **Returns (raw)**: `ApiResult[BatchDisassociateClientDeviceFromCoreDeviceResponse, BatchDisassociateClientDeviceFromCoreDeviceErrorBody]`
- **Error**: `BatchDisassociateClientDeviceFromCoreDeviceErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GreengrassV2CoreDevicesDisassociateClientDevicesRequest` | `amazon_iot_greengrass/models/greengrass_v2_core_devices_disassociate_client_devices_request.py` |
| `GreengrassV2CoreDevicesDisassociateClientDevicesRequestDict` | `amazon_iot_greengrass/models/greengrass_v2_core_devices_disassociate_client_devices_request.py` |
| `BatchDisassociateClientDeviceFromCoreDeviceResponse` | `amazon_iot_greengrass/models/batch_disassociate_client_device_from_core_device_response.py` |
| `BatchDisassociateClientDeviceFromCoreDeviceErrorBody` | `amazon_iot_greengrass/errors/batch_disassociate_client_device_from_core_device_error.py` |
| `ValidationException` | `amazon_iot_greengrass/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_iot_greengrass/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_iot_greengrass/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_iot_greengrass/models/throttling_exception.py` |
| `InternalServerException` | `amazon_iot_greengrass/models/internal_server_exception.py` |

### client.greengrass.cancel_deployment

- **Route**: `POST /greengrass/v2/deployments/{deploymentId}/cancel`
- **Auth**: `sigv4`
- **Signature**: `def cancel_deployment(deployment_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `deployment_id`
- **Params**: `deployment_id` — path `deploymentId`
- **Returns (parsed)**: `CancelDeploymentResponse`
- **Returns (raw)**: `ApiResult[CancelDeploymentResponse, CancelDeploymentErrorBody]`
- **Error**: `CancelDeploymentErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CancelDeploymentResponse` | `amazon_iot_greengrass/models/cancel_deployment_response.py` |
| `CancelDeploymentErrorBody` | `amazon_iot_greengrass/errors/cancel_deployment_error.py` |
| `ValidationException` | `amazon_iot_greengrass/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_iot_greengrass/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_iot_greengrass/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_iot_greengrass/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_iot_greengrass/models/throttling_exception.py` |
| `InternalServerException` | `amazon_iot_greengrass/models/internal_server_exception.py` |

### client.greengrass.create_component_version

- **Route**: `POST /greengrass/v2/createComponentVersion`
- **Auth**: `sigv4`
- **Signature**: `def create_component_version(*, body: GreengrassV2CreateComponentVersionRequest | GreengrassV2CreateComponentVersionRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreateComponentVersionResponse`
- **Returns (raw)**: `ApiResult[CreateComponentVersionResponse, CreateComponentVersionErrorBody]`
- **Error**: `CreateComponentVersionErrorBody` — **Case A (typed)**
- **Error arms**: `RequestAlreadyInProgressException` [400] · `ServiceQuotaExceededException` [402] · `AccessDeniedException` [403] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GreengrassV2CreateComponentVersionRequest` | `amazon_iot_greengrass/models/greengrass_v2_create_component_version_request.py` |
| `GreengrassV2CreateComponentVersionRequestDict` | `amazon_iot_greengrass/models/greengrass_v2_create_component_version_request.py` |
| `CreateComponentVersionResponse` | `amazon_iot_greengrass/models/create_component_version_response.py` |
| `CreateComponentVersionErrorBody` | `amazon_iot_greengrass/errors/create_component_version_error.py` |
| `RequestAlreadyInProgressException` | `amazon_iot_greengrass/models/request_already_in_progress_exception.py` |
| `ServiceQuotaExceededException` | `amazon_iot_greengrass/models/service_quota_exceeded_exception.py` |
| `AccessDeniedException` | `amazon_iot_greengrass/models/access_denied_exception.py` |
| `ConflictException` | `amazon_iot_greengrass/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_iot_greengrass/models/throttling_exception.py` |
| `InternalServerException` | `amazon_iot_greengrass/models/internal_server_exception.py` |

### client.greengrass.create_connector_definition

- **Route**: `POST /greengrass/definition/connectors`
- **Auth**: `sigv4`
- **Signature**: `def create_connector_definition(*, x_amzn_client_token: str | None = None, body: GreengrassDefinitionConnectorsRequest | GreengrassDefinitionConnectorsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `x_amzn_client_token` — header `X-Amzn-Client-Token` · `body` — JSON body
- **Returns (parsed)**: `CreateConnectorDefinitionResponse`
- **Returns (raw)**: `ApiResult[CreateConnectorDefinitionResponse, CreateConnectorDefinitionErrorBody]`
- **Error**: `CreateConnectorDefinitionErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GreengrassDefinitionConnectorsRequest` | `amazon_iot_greengrass/models/greengrass_definition_connectors_request.py` |
| `GreengrassDefinitionConnectorsRequestDict` | `amazon_iot_greengrass/models/greengrass_definition_connectors_request.py` |
| `CreateConnectorDefinitionResponse` | `amazon_iot_greengrass/models/create_connector_definition_response.py` |
| `CreateConnectorDefinitionErrorBody` | `amazon_iot_greengrass/errors/create_connector_definition_error.py` |
| `BadRequestException` | `amazon_iot_greengrass/models/bad_request_exception.py` |

### client.greengrass.create_core_definition

- **Route**: `POST /greengrass/definition/cores`
- **Auth**: `sigv4`
- **Signature**: `def create_core_definition(*, x_amzn_client_token: str | None = None, body: GreengrassDefinitionCoresRequest | GreengrassDefinitionCoresRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `x_amzn_client_token` — header `X-Amzn-Client-Token` · `body` — JSON body
- **Returns (parsed)**: `CreateCoreDefinitionResponse`
- **Returns (raw)**: `ApiResult[CreateCoreDefinitionResponse, CreateCoreDefinitionErrorBody]`
- **Error**: `CreateCoreDefinitionErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GreengrassDefinitionCoresRequest` | `amazon_iot_greengrass/models/greengrass_definition_cores_request.py` |
| `GreengrassDefinitionCoresRequestDict` | `amazon_iot_greengrass/models/greengrass_definition_cores_request.py` |
| `CreateCoreDefinitionResponse` | `amazon_iot_greengrass/models/create_core_definition_response.py` |
| `CreateCoreDefinitionErrorBody` | `amazon_iot_greengrass/errors/create_core_definition_error.py` |
| `BadRequestException` | `amazon_iot_greengrass/models/bad_request_exception.py` |

### client.greengrass.create_deployment

- **Route**: `POST /greengrass/v2/deployments`
- **Auth**: `sigv4`
- **Signature**: `def create_deployment(*, body: GreengrassV2DeploymentsRequest | GreengrassV2DeploymentsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreateDeploymentResponse`
- **Returns (raw)**: `ApiResult[CreateDeploymentResponse, CreateDeploymentErrorBody]`
- **Error**: `CreateDeploymentErrorBody` — **Case A (typed)**
- **Error arms**: `RequestAlreadyInProgressException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GreengrassV2DeploymentsRequest` | `amazon_iot_greengrass/models/greengrass_v2_deployments_request.py` |
| `GreengrassV2DeploymentsRequestDict` | `amazon_iot_greengrass/models/greengrass_v2_deployments_request.py` |
| `CreateDeploymentResponse` | `amazon_iot_greengrass/models/create_deployment_response.py` |
| `CreateDeploymentErrorBody` | `amazon_iot_greengrass/errors/create_deployment_error.py` |
| `RequestAlreadyInProgressException` | `amazon_iot_greengrass/models/request_already_in_progress_exception.py` |
| `AccessDeniedException` | `amazon_iot_greengrass/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_iot_greengrass/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_iot_greengrass/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_iot_greengrass/models/throttling_exception.py` |
| `InternalServerException` | `amazon_iot_greengrass/models/internal_server_exception.py` |

### client.greengrass.create_device_definition

- **Route**: `POST /greengrass/definition/devices`
- **Auth**: `sigv4`
- **Signature**: `def create_device_definition(*, x_amzn_client_token: str | None = None, body: GreengrassDefinitionDevicesRequest | GreengrassDefinitionDevicesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `x_amzn_client_token` — header `X-Amzn-Client-Token` · `body` — JSON body
- **Returns (parsed)**: `CreateDeviceDefinitionResponse`
- **Returns (raw)**: `ApiResult[CreateDeviceDefinitionResponse, CreateDeviceDefinitionErrorBody]`
- **Error**: `CreateDeviceDefinitionErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GreengrassDefinitionDevicesRequest` | `amazon_iot_greengrass/models/greengrass_definition_devices_request.py` |
| `GreengrassDefinitionDevicesRequestDict` | `amazon_iot_greengrass/models/greengrass_definition_devices_request.py` |
| `CreateDeviceDefinitionResponse` | `amazon_iot_greengrass/models/create_device_definition_response.py` |
| `CreateDeviceDefinitionErrorBody` | `amazon_iot_greengrass/errors/create_device_definition_error.py` |
| `BadRequestException` | `amazon_iot_greengrass/models/bad_request_exception.py` |

### client.greengrass.create_function_definition

- **Route**: `POST /greengrass/definition/functions`
- **Auth**: `sigv4`
- **Signature**: `def create_function_definition(*, x_amzn_client_token: str | None = None, body: GreengrassDefinitionFunctionsRequest | GreengrassDefinitionFunctionsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `x_amzn_client_token` — header `X-Amzn-Client-Token` · `body` — JSON body
- **Returns (parsed)**: `CreateFunctionDefinitionResponse`
- **Returns (raw)**: `ApiResult[CreateFunctionDefinitionResponse, CreateFunctionDefinitionErrorBody]`
- **Error**: `CreateFunctionDefinitionErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GreengrassDefinitionFunctionsRequest` | `amazon_iot_greengrass/models/greengrass_definition_functions_request.py` |
| `GreengrassDefinitionFunctionsRequestDict` | `amazon_iot_greengrass/models/greengrass_definition_functions_request.py` |
| `CreateFunctionDefinitionResponse` | `amazon_iot_greengrass/models/create_function_definition_response.py` |
| `CreateFunctionDefinitionErrorBody` | `amazon_iot_greengrass/errors/create_function_definition_error.py` |
| `BadRequestException` | `amazon_iot_greengrass/models/bad_request_exception.py` |

### client.greengrass.create_group

- **Route**: `POST /greengrass/groups`
- **Auth**: `sigv4`
- **Signature**: `def create_group(*, x_amzn_client_token: str | None = None, body: GreengrassGroupsRequest | GreengrassGroupsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `x_amzn_client_token` — header `X-Amzn-Client-Token` · `body` — JSON body
- **Returns (parsed)**: `CreateGroupResponse`
- **Returns (raw)**: `ApiResult[CreateGroupResponse, CreateGroupErrorBody]`
- **Error**: `CreateGroupErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GreengrassGroupsRequest` | `amazon_iot_greengrass/models/greengrass_groups_request.py` |
| `GreengrassGroupsRequestDict` | `amazon_iot_greengrass/models/greengrass_groups_request.py` |
| `CreateGroupResponse` | `amazon_iot_greengrass/models/create_group_response.py` |
| `CreateGroupErrorBody` | `amazon_iot_greengrass/errors/create_group_error.py` |
| `BadRequestException` | `amazon_iot_greengrass/models/bad_request_exception.py` |

### client.greengrass.create_logger_definition

- **Route**: `POST /greengrass/definition/loggers`
- **Auth**: `sigv4`
- **Signature**: `def create_logger_definition(*, x_amzn_client_token: str | None = None, body: GreengrassDefinitionLoggersRequest | GreengrassDefinitionLoggersRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `x_amzn_client_token` — header `X-Amzn-Client-Token` · `body` — JSON body
- **Returns (parsed)**: `CreateLoggerDefinitionResponse`
- **Returns (raw)**: `ApiResult[CreateLoggerDefinitionResponse, CreateLoggerDefinitionErrorBody]`
- **Error**: `CreateLoggerDefinitionErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GreengrassDefinitionLoggersRequest` | `amazon_iot_greengrass/models/greengrass_definition_loggers_request.py` |
| `GreengrassDefinitionLoggersRequestDict` | `amazon_iot_greengrass/models/greengrass_definition_loggers_request.py` |
| `CreateLoggerDefinitionResponse` | `amazon_iot_greengrass/models/create_logger_definition_response.py` |
| `CreateLoggerDefinitionErrorBody` | `amazon_iot_greengrass/errors/create_logger_definition_error.py` |
| `BadRequestException` | `amazon_iot_greengrass/models/bad_request_exception.py` |

### client.greengrass.create_resource_definition

- **Route**: `POST /greengrass/definition/resources`
- **Auth**: `sigv4`
- **Signature**: `def create_resource_definition(*, x_amzn_client_token: str | None = None, body: GreengrassDefinitionResourcesRequest | GreengrassDefinitionResourcesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `x_amzn_client_token` — header `X-Amzn-Client-Token` · `body` — JSON body
- **Returns (parsed)**: `CreateResourceDefinitionResponse`
- **Returns (raw)**: `ApiResult[CreateResourceDefinitionResponse, CreateResourceDefinitionErrorBody]`
- **Error**: `CreateResourceDefinitionErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GreengrassDefinitionResourcesRequest` | `amazon_iot_greengrass/models/greengrass_definition_resources_request.py` |
| `GreengrassDefinitionResourcesRequestDict` | `amazon_iot_greengrass/models/greengrass_definition_resources_request.py` |
| `CreateResourceDefinitionResponse` | `amazon_iot_greengrass/models/create_resource_definition_response.py` |
| `CreateResourceDefinitionErrorBody` | `amazon_iot_greengrass/errors/create_resource_definition_error.py` |
| `BadRequestException` | `amazon_iot_greengrass/models/bad_request_exception.py` |

### client.greengrass.create_software_update_job

- **Route**: `POST /greengrass/updates`
- **Auth**: `sigv4`
- **Signature**: `def create_software_update_job(*, x_amzn_client_token: str | None = None, body: GreengrassUpdatesRequest | GreengrassUpdatesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `x_amzn_client_token` — header `X-Amzn-Client-Token` · `body` — JSON body
- **Returns (parsed)**: `CreateSoftwareUpdateJobResponse`
- **Returns (raw)**: `ApiResult[CreateSoftwareUpdateJobResponse, CreateSoftwareUpdateJobErrorBody]`
- **Error**: `CreateSoftwareUpdateJobErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GreengrassUpdatesRequest` | `amazon_iot_greengrass/models/greengrass_updates_request.py` |
| `GreengrassUpdatesRequestDict` | `amazon_iot_greengrass/models/greengrass_updates_request.py` |
| `CreateSoftwareUpdateJobResponse` | `amazon_iot_greengrass/models/create_software_update_job_response.py` |
| `CreateSoftwareUpdateJobErrorBody` | `amazon_iot_greengrass/errors/create_software_update_job_error.py` |
| `BadRequestException` | `amazon_iot_greengrass/models/bad_request_exception.py` |
| `InternalServerErrorException` | `amazon_iot_greengrass/models/internal_server_error_exception.py` |

### client.greengrass.create_subscription_definition

- **Route**: `POST /greengrass/definition/subscriptions`
- **Auth**: `sigv4`
- **Signature**: `def create_subscription_definition(*, x_amzn_client_token: str | None = None, body: GreengrassDefinitionSubscriptionsRequest | GreengrassDefinitionSubscriptionsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `x_amzn_client_token` — header `X-Amzn-Client-Token` · `body` — JSON body
- **Returns (parsed)**: `CreateSubscriptionDefinitionResponse`
- **Returns (raw)**: `ApiResult[CreateSubscriptionDefinitionResponse, CreateSubscriptionDefinitionErrorBody]`
- **Error**: `CreateSubscriptionDefinitionErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GreengrassDefinitionSubscriptionsRequest` | `amazon_iot_greengrass/models/greengrass_definition_subscriptions_request.py` |
| `GreengrassDefinitionSubscriptionsRequestDict` | `amazon_iot_greengrass/models/greengrass_definition_subscriptions_request.py` |
| `CreateSubscriptionDefinitionResponse` | `amazon_iot_greengrass/models/create_subscription_definition_response.py` |
| `CreateSubscriptionDefinitionErrorBody` | `amazon_iot_greengrass/errors/create_subscription_definition_error.py` |
| `BadRequestException` | `amazon_iot_greengrass/models/bad_request_exception.py` |

### client.greengrass.delete_component

- **Route**: `DELETE /greengrass/v2/components/{arn}`
- **Auth**: `sigv4`
- **Signature**: `def delete_component(arn: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `arn`
- **Params**: `arn` — path
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, DeleteComponentErrorBody]`
- **Error**: `DeleteComponentErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteComponentErrorBody` | `amazon_iot_greengrass/errors/delete_component_error.py` |
| `ValidationException` | `amazon_iot_greengrass/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_iot_greengrass/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_iot_greengrass/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_iot_greengrass/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_iot_greengrass/models/throttling_exception.py` |
| `InternalServerException` | `amazon_iot_greengrass/models/internal_server_exception.py` |

### client.greengrass.delete_connector_definition

- **Route**: `DELETE /greengrass/definition/connectors/{ConnectorDefinitionId}`
- **Auth**: `sigv4`
- **Signature**: `def delete_connector_definition(connector_definition_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `connector_definition_id`
- **Params**: `connector_definition_id` — path `ConnectorDefinitionId`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteConnectorDefinitionErrorBody]`
- **Error**: `DeleteConnectorDefinitionErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteConnectorDefinitionErrorBody` | `amazon_iot_greengrass/errors/delete_connector_definition_error.py` |
| `BadRequestException` | `amazon_iot_greengrass/models/bad_request_exception.py` |

### client.greengrass.delete_core_definition

- **Route**: `DELETE /greengrass/definition/cores/{CoreDefinitionId}`
- **Auth**: `sigv4`
- **Signature**: `def delete_core_definition(core_definition_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `core_definition_id`
- **Params**: `core_definition_id` — path `CoreDefinitionId`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteCoreDefinitionErrorBody]`
- **Error**: `DeleteCoreDefinitionErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteCoreDefinitionErrorBody` | `amazon_iot_greengrass/errors/delete_core_definition_error.py` |
| `BadRequestException` | `amazon_iot_greengrass/models/bad_request_exception.py` |

### client.greengrass.delete_core_device

- **Route**: `DELETE /greengrass/v2/coreDevices/{coreDeviceThingName}`
- **Auth**: `sigv4`
- **Signature**: `def delete_core_device(core_device_thing_name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `core_device_thing_name`
- **Params**: `core_device_thing_name` — path `coreDeviceThingName`
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, DeleteCoreDeviceErrorBody]`
- **Error**: `DeleteCoreDeviceErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteCoreDeviceErrorBody` | `amazon_iot_greengrass/errors/delete_core_device_error.py` |
| `ValidationException` | `amazon_iot_greengrass/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_iot_greengrass/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_iot_greengrass/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_iot_greengrass/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_iot_greengrass/models/throttling_exception.py` |
| `InternalServerException` | `amazon_iot_greengrass/models/internal_server_exception.py` |

### client.greengrass.delete_deployment

- **Route**: `DELETE /greengrass/v2/deployments/{deploymentId}`
- **Auth**: `sigv4`
- **Signature**: `def delete_deployment(deployment_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `deployment_id`
- **Params**: `deployment_id` — path `deploymentId`
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, DeleteDeploymentErrorBody]`
- **Error**: `DeleteDeploymentErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteDeploymentErrorBody` | `amazon_iot_greengrass/errors/delete_deployment_error.py` |
| `ValidationException` | `amazon_iot_greengrass/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_iot_greengrass/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_iot_greengrass/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_iot_greengrass/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_iot_greengrass/models/throttling_exception.py` |
| `InternalServerException` | `amazon_iot_greengrass/models/internal_server_exception.py` |

### client.greengrass.delete_device_definition

- **Route**: `DELETE /greengrass/definition/devices/{DeviceDefinitionId}`
- **Auth**: `sigv4`
- **Signature**: `def delete_device_definition(device_definition_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `device_definition_id`
- **Params**: `device_definition_id` — path `DeviceDefinitionId`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteDeviceDefinitionErrorBody]`
- **Error**: `DeleteDeviceDefinitionErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteDeviceDefinitionErrorBody` | `amazon_iot_greengrass/errors/delete_device_definition_error.py` |
| `BadRequestException` | `amazon_iot_greengrass/models/bad_request_exception.py` |

### client.greengrass.delete_function_definition

- **Route**: `DELETE /greengrass/definition/functions/{FunctionDefinitionId}`
- **Auth**: `sigv4`
- **Signature**: `def delete_function_definition(function_definition_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `function_definition_id`
- **Params**: `function_definition_id` — path `FunctionDefinitionId`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteFunctionDefinitionErrorBody]`
- **Error**: `DeleteFunctionDefinitionErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteFunctionDefinitionErrorBody` | `amazon_iot_greengrass/errors/delete_function_definition_error.py` |
| `BadRequestException` | `amazon_iot_greengrass/models/bad_request_exception.py` |

### client.greengrass.delete_group

- **Route**: `DELETE /greengrass/groups/{GroupId}`
- **Auth**: `sigv4`
- **Signature**: `def delete_group(group_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `group_id`
- **Params**: `group_id` — path `GroupId`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteGroupErrorBody]`
- **Error**: `DeleteGroupErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteGroupErrorBody` | `amazon_iot_greengrass/errors/delete_group_error.py` |
| `BadRequestException` | `amazon_iot_greengrass/models/bad_request_exception.py` |

### client.greengrass.delete_logger_definition

- **Route**: `DELETE /greengrass/definition/loggers/{LoggerDefinitionId}`
- **Auth**: `sigv4`
- **Signature**: `def delete_logger_definition(logger_definition_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `logger_definition_id`
- **Params**: `logger_definition_id` — path `LoggerDefinitionId`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteLoggerDefinitionErrorBody]`
- **Error**: `DeleteLoggerDefinitionErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteLoggerDefinitionErrorBody` | `amazon_iot_greengrass/errors/delete_logger_definition_error.py` |
| `BadRequestException` | `amazon_iot_greengrass/models/bad_request_exception.py` |

### client.greengrass.delete_resource_definition

- **Route**: `DELETE /greengrass/definition/resources/{ResourceDefinitionId}`
- **Auth**: `sigv4`
- **Signature**: `def delete_resource_definition(resource_definition_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `resource_definition_id`
- **Params**: `resource_definition_id` — path `ResourceDefinitionId`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteResourceDefinitionErrorBody]`
- **Error**: `DeleteResourceDefinitionErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteResourceDefinitionErrorBody` | `amazon_iot_greengrass/errors/delete_resource_definition_error.py` |
| `BadRequestException` | `amazon_iot_greengrass/models/bad_request_exception.py` |

### client.greengrass.delete_subscription_definition

- **Route**: `DELETE /greengrass/definition/subscriptions/{SubscriptionDefinitionId}`
- **Auth**: `sigv4`
- **Signature**: `def delete_subscription_definition(subscription_definition_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `subscription_definition_id`
- **Params**: `subscription_definition_id` — path `SubscriptionDefinitionId`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteSubscriptionDefinitionErrorBody]`
- **Error**: `DeleteSubscriptionDefinitionErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteSubscriptionDefinitionErrorBody` | `amazon_iot_greengrass/errors/delete_subscription_definition_error.py` |
| `BadRequestException` | `amazon_iot_greengrass/models/bad_request_exception.py` |

### client.greengrass.describe_component

- **Route**: `GET /greengrass/v2/components/{arn}/metadata`
- **Auth**: `sigv4`
- **Signature**: `def describe_component(arn: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `arn`
- **Params**: `arn` — path
- **Returns (parsed)**: `DescribeComponentResponse`
- **Returns (raw)**: `ApiResult[DescribeComponentResponse, DescribeComponentErrorBody]`
- **Error**: `DescribeComponentErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DescribeComponentResponse` | `amazon_iot_greengrass/models/describe_component_response.py` |
| `DescribeComponentErrorBody` | `amazon_iot_greengrass/errors/describe_component_error.py` |
| `ValidationException` | `amazon_iot_greengrass/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_iot_greengrass/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_iot_greengrass/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_iot_greengrass/models/throttling_exception.py` |
| `InternalServerException` | `amazon_iot_greengrass/models/internal_server_exception.py` |

### client.greengrass.disassociate_service_role_from_account

- **Route**: `DELETE /greengrass/servicerole`
- **Auth**: `sigv4`
- **Signature**: `def disassociate_service_role_from_account(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `DisassociateServiceRoleFromAccountResponse`
- **Returns (raw)**: `ApiResult[DisassociateServiceRoleFromAccountResponse, DisassociateServiceRoleFromAccountErrorBody]`
- **Error**: `DisassociateServiceRoleFromAccountErrorBody` — **Case A (typed)**
- **Error arms**: `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DisassociateServiceRoleFromAccountResponse` | `amazon_iot_greengrass/models/disassociate_service_role_from_account_response.py` |
| `DisassociateServiceRoleFromAccountErrorBody` | `amazon_iot_greengrass/errors/disassociate_service_role_from_account_error.py` |
| `InternalServerException` | `amazon_iot_greengrass/models/internal_server_exception.py` |

### client.greengrass.get_component

- **Route**: `GET /greengrass/v2/components/{arn}`
- **Auth**: `sigv4`
- **Signature**: `def get_component(arn: str, *, recipe_output_format: RecipeOutputFormatGetComponentOrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `arn`
- **Params**: `arn` — path · `recipe_output_format` — query `recipeOutputFormat`
- **Returns (parsed)**: `GetComponentResponse`
- **Returns (raw)**: `ApiResult[GetComponentResponse, GetComponentErrorBody]`
- **Error**: `GetComponentErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `RecipeOutputFormatGetComponentOrStr` | `amazon_iot_greengrass/models/enums/recipe_output_format_get_component.py` |
| `GetComponentResponse` | `amazon_iot_greengrass/models/get_component_response.py` |
| `GetComponentErrorBody` | `amazon_iot_greengrass/errors/get_component_error.py` |
| `ValidationException` | `amazon_iot_greengrass/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_iot_greengrass/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_iot_greengrass/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_iot_greengrass/models/throttling_exception.py` |
| `InternalServerException` | `amazon_iot_greengrass/models/internal_server_exception.py` |

### client.greengrass.get_component_version_artifact

- **Route**: `GET /greengrass/v2/components/{arn}/artifacts/{artifactName+}`
- **Auth**: `sigv4`
- **Signature**: `def get_component_version_artifact(arn: str, artifact_name: str, *, s3_endpoint_type: S3EndpointTypeOrStr | None = None, x_amz_iot_endpoint_type: XAmzIotEndpointTypeOrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `arn`, `artifact_name`
- **Params**: `arn` — path · `artifact_name` — path `artifactName` · `s3_endpoint_type` — query `s3EndpointType` · `x_amz_iot_endpoint_type` — header `x-amz-iot-endpoint-type`
- **Returns (parsed)**: `GetComponentVersionArtifactResponse`
- **Returns (raw)**: `ApiResult[GetComponentVersionArtifactResponse, GetComponentVersionArtifactErrorBody]`
- **Error**: `GetComponentVersionArtifactErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `S3EndpointTypeOrStr` | `amazon_iot_greengrass/models/enums/s3_endpoint_type.py` |
| `XAmzIotEndpointTypeOrStr` | `amazon_iot_greengrass/models/enums/x_amz_iot_endpoint_type.py` |
| `GetComponentVersionArtifactResponse` | `amazon_iot_greengrass/models/get_component_version_artifact_response.py` |
| `GetComponentVersionArtifactErrorBody` | `amazon_iot_greengrass/errors/get_component_version_artifact_error.py` |
| `ValidationException` | `amazon_iot_greengrass/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_iot_greengrass/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_iot_greengrass/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_iot_greengrass/models/throttling_exception.py` |
| `InternalServerException` | `amazon_iot_greengrass/models/internal_server_exception.py` |

### client.greengrass.get_connectivity_info

- **Route**: `GET /greengrass/things/{thingName}/connectivityInfo`
- **Auth**: `sigv4`
- **Signature**: `def get_connectivity_info(thing_name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `thing_name`
- **Params**: `thing_name` — path `thingName`
- **Returns (parsed)**: `GetConnectivityInfoResponse`
- **Returns (raw)**: `ApiResult[GetConnectivityInfoResponse, GetConnectivityInfoErrorBody]`
- **Error**: `GetConnectivityInfoErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetConnectivityInfoResponse` | `amazon_iot_greengrass/models/get_connectivity_info_response.py` |
| `GetConnectivityInfoErrorBody` | `amazon_iot_greengrass/errors/get_connectivity_info_error.py` |
| `ValidationException` | `amazon_iot_greengrass/models/validation_exception.py` |
| `InternalServerException` | `amazon_iot_greengrass/models/internal_server_exception.py` |

### client.greengrass.get_connectivity_info1

- **Route**: `GET /greengrass/things/{ThingName}/connectivityInfo`
- **Auth**: `sigv4`
- **Signature**: `def get_connectivity_info1(thing_name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `thing_name`
- **Params**: `thing_name` — path `ThingName`
- **Returns (parsed)**: `GreengrassGetConnectivityInfoResponse`
- **Returns (raw)**: `ApiResult[GreengrassGetConnectivityInfoResponse, GetConnectivityInfo1ErrorBody]`
- **Error**: `GetConnectivityInfo1ErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GreengrassGetConnectivityInfoResponse` | `amazon_iot_greengrass/models/greengrass_get_connectivity_info_response.py` |
| `GetConnectivityInfo1ErrorBody` | `amazon_iot_greengrass/errors/get_connectivity_info1_error.py` |
| `BadRequestException` | `amazon_iot_greengrass/models/bad_request_exception.py` |
| `InternalServerErrorException` | `amazon_iot_greengrass/models/internal_server_error_exception.py` |

### client.greengrass.get_connector_definition

- **Route**: `GET /greengrass/definition/connectors/{ConnectorDefinitionId}`
- **Auth**: `sigv4`
- **Signature**: `def get_connector_definition(connector_definition_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `connector_definition_id`
- **Params**: `connector_definition_id` — path `ConnectorDefinitionId`
- **Returns (parsed)**: `GetConnectorDefinitionResponse`
- **Returns (raw)**: `ApiResult[GetConnectorDefinitionResponse, GetConnectorDefinitionErrorBody]`
- **Error**: `GetConnectorDefinitionErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetConnectorDefinitionResponse` | `amazon_iot_greengrass/models/get_connector_definition_response.py` |
| `GetConnectorDefinitionErrorBody` | `amazon_iot_greengrass/errors/get_connector_definition_error.py` |
| `BadRequestException` | `amazon_iot_greengrass/models/bad_request_exception.py` |

### client.greengrass.get_core_definition

- **Route**: `GET /greengrass/definition/cores/{CoreDefinitionId}`
- **Auth**: `sigv4`
- **Signature**: `def get_core_definition(core_definition_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `core_definition_id`
- **Params**: `core_definition_id` — path `CoreDefinitionId`
- **Returns (parsed)**: `GetCoreDefinitionResponse`
- **Returns (raw)**: `ApiResult[GetCoreDefinitionResponse, GetCoreDefinitionErrorBody]`
- **Error**: `GetCoreDefinitionErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetCoreDefinitionResponse` | `amazon_iot_greengrass/models/get_core_definition_response.py` |
| `GetCoreDefinitionErrorBody` | `amazon_iot_greengrass/errors/get_core_definition_error.py` |
| `BadRequestException` | `amazon_iot_greengrass/models/bad_request_exception.py` |

### client.greengrass.get_core_device

- **Route**: `GET /greengrass/v2/coreDevices/{coreDeviceThingName}`
- **Auth**: `sigv4`
- **Signature**: `def get_core_device(core_device_thing_name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `core_device_thing_name`
- **Params**: `core_device_thing_name` — path `coreDeviceThingName`
- **Returns (parsed)**: `GetCoreDeviceResponse`
- **Returns (raw)**: `ApiResult[GetCoreDeviceResponse, GetCoreDeviceErrorBody]`
- **Error**: `GetCoreDeviceErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetCoreDeviceResponse` | `amazon_iot_greengrass/models/get_core_device_response.py` |
| `GetCoreDeviceErrorBody` | `amazon_iot_greengrass/errors/get_core_device_error.py` |
| `ValidationException` | `amazon_iot_greengrass/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_iot_greengrass/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_iot_greengrass/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_iot_greengrass/models/throttling_exception.py` |
| `InternalServerException` | `amazon_iot_greengrass/models/internal_server_exception.py` |

### client.greengrass.get_deployment

- **Route**: `GET /greengrass/v2/deployments/{deploymentId}`
- **Auth**: `sigv4`
- **Signature**: `def get_deployment(deployment_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `deployment_id`
- **Params**: `deployment_id` — path `deploymentId`
- **Returns (parsed)**: `GetDeploymentResponse`
- **Returns (raw)**: `ApiResult[GetDeploymentResponse, GetDeploymentErrorBody]`
- **Error**: `GetDeploymentErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetDeploymentResponse` | `amazon_iot_greengrass/models/get_deployment_response.py` |
| `GetDeploymentErrorBody` | `amazon_iot_greengrass/errors/get_deployment_error.py` |
| `ValidationException` | `amazon_iot_greengrass/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_iot_greengrass/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_iot_greengrass/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_iot_greengrass/models/throttling_exception.py` |
| `InternalServerException` | `amazon_iot_greengrass/models/internal_server_exception.py` |

### client.greengrass.get_device_definition

- **Route**: `GET /greengrass/definition/devices/{DeviceDefinitionId}`
- **Auth**: `sigv4`
- **Signature**: `def get_device_definition(device_definition_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `device_definition_id`
- **Params**: `device_definition_id` — path `DeviceDefinitionId`
- **Returns (parsed)**: `GetDeviceDefinitionResponse`
- **Returns (raw)**: `ApiResult[GetDeviceDefinitionResponse, GetDeviceDefinitionErrorBody]`
- **Error**: `GetDeviceDefinitionErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetDeviceDefinitionResponse` | `amazon_iot_greengrass/models/get_device_definition_response.py` |
| `GetDeviceDefinitionErrorBody` | `amazon_iot_greengrass/errors/get_device_definition_error.py` |
| `BadRequestException` | `amazon_iot_greengrass/models/bad_request_exception.py` |

### client.greengrass.get_function_definition

- **Route**: `GET /greengrass/definition/functions/{FunctionDefinitionId}`
- **Auth**: `sigv4`
- **Signature**: `def get_function_definition(function_definition_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `function_definition_id`
- **Params**: `function_definition_id` — path `FunctionDefinitionId`
- **Returns (parsed)**: `GetFunctionDefinitionResponse`
- **Returns (raw)**: `ApiResult[GetFunctionDefinitionResponse, GetFunctionDefinitionErrorBody]`
- **Error**: `GetFunctionDefinitionErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetFunctionDefinitionResponse` | `amazon_iot_greengrass/models/get_function_definition_response.py` |
| `GetFunctionDefinitionErrorBody` | `amazon_iot_greengrass/errors/get_function_definition_error.py` |
| `BadRequestException` | `amazon_iot_greengrass/models/bad_request_exception.py` |

### client.greengrass.get_group

- **Route**: `GET /greengrass/groups/{GroupId}`
- **Auth**: `sigv4`
- **Signature**: `def get_group(group_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `group_id`
- **Params**: `group_id` — path `GroupId`
- **Returns (parsed)**: `GetGroupResponse`
- **Returns (raw)**: `ApiResult[GetGroupResponse, GetGroupErrorBody]`
- **Error**: `GetGroupErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetGroupResponse` | `amazon_iot_greengrass/models/get_group_response.py` |
| `GetGroupErrorBody` | `amazon_iot_greengrass/errors/get_group_error.py` |
| `BadRequestException` | `amazon_iot_greengrass/models/bad_request_exception.py` |

### client.greengrass.get_logger_definition

- **Route**: `GET /greengrass/definition/loggers/{LoggerDefinitionId}`
- **Auth**: `sigv4`
- **Signature**: `def get_logger_definition(logger_definition_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `logger_definition_id`
- **Params**: `logger_definition_id` — path `LoggerDefinitionId`
- **Returns (parsed)**: `GetLoggerDefinitionResponse`
- **Returns (raw)**: `ApiResult[GetLoggerDefinitionResponse, GetLoggerDefinitionErrorBody]`
- **Error**: `GetLoggerDefinitionErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetLoggerDefinitionResponse` | `amazon_iot_greengrass/models/get_logger_definition_response.py` |
| `GetLoggerDefinitionErrorBody` | `amazon_iot_greengrass/errors/get_logger_definition_error.py` |
| `BadRequestException` | `amazon_iot_greengrass/models/bad_request_exception.py` |

### client.greengrass.get_resource_definition

- **Route**: `GET /greengrass/definition/resources/{ResourceDefinitionId}`
- **Auth**: `sigv4`
- **Signature**: `def get_resource_definition(resource_definition_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `resource_definition_id`
- **Params**: `resource_definition_id` — path `ResourceDefinitionId`
- **Returns (parsed)**: `GetResourceDefinitionResponse`
- **Returns (raw)**: `ApiResult[GetResourceDefinitionResponse, GetResourceDefinitionErrorBody]`
- **Error**: `GetResourceDefinitionErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetResourceDefinitionResponse` | `amazon_iot_greengrass/models/get_resource_definition_response.py` |
| `GetResourceDefinitionErrorBody` | `amazon_iot_greengrass/errors/get_resource_definition_error.py` |
| `BadRequestException` | `amazon_iot_greengrass/models/bad_request_exception.py` |

### client.greengrass.get_service_role_for_account

- **Route**: `GET /greengrass/servicerole`
- **Auth**: `sigv4`
- **Signature**: `def get_service_role_for_account(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `GetServiceRoleForAccountResponse`
- **Returns (raw)**: `ApiResult[GetServiceRoleForAccountResponse, GetServiceRoleForAccountErrorBody]`
- **Error**: `GetServiceRoleForAccountErrorBody` — **Case A (typed)**
- **Error arms**: `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetServiceRoleForAccountResponse` | `amazon_iot_greengrass/models/get_service_role_for_account_response.py` |
| `GetServiceRoleForAccountErrorBody` | `amazon_iot_greengrass/errors/get_service_role_for_account_error.py` |
| `InternalServerException` | `amazon_iot_greengrass/models/internal_server_exception.py` |

### client.greengrass.get_subscription_definition

- **Route**: `GET /greengrass/definition/subscriptions/{SubscriptionDefinitionId}`
- **Auth**: `sigv4`
- **Signature**: `def get_subscription_definition(subscription_definition_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `subscription_definition_id`
- **Params**: `subscription_definition_id` — path `SubscriptionDefinitionId`
- **Returns (parsed)**: `GetSubscriptionDefinitionResponse`
- **Returns (raw)**: `ApiResult[GetSubscriptionDefinitionResponse, GetSubscriptionDefinitionErrorBody]`
- **Error**: `GetSubscriptionDefinitionErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetSubscriptionDefinitionResponse` | `amazon_iot_greengrass/models/get_subscription_definition_response.py` |
| `GetSubscriptionDefinitionErrorBody` | `amazon_iot_greengrass/errors/get_subscription_definition_error.py` |
| `BadRequestException` | `amazon_iot_greengrass/models/bad_request_exception.py` |

### client.greengrass.list_bulk_deployments

- **Route**: `GET /greengrass/bulk/deployments`
- **Auth**: `sigv4`
- **Signature**: `def list_bulk_deployments(*, max_results: str | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `max_results` — query `MaxResults` · `next_token` — query `NextToken`
- **Returns (parsed)**: `ListBulkDeploymentsResponse`
- **Returns (raw)**: `ApiResult[ListBulkDeploymentsResponse, ListBulkDeploymentsErrorBody]`
- **Error**: `ListBulkDeploymentsErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListBulkDeploymentsResponse` | `amazon_iot_greengrass/models/list_bulk_deployments_response.py` |
| `ListBulkDeploymentsErrorBody` | `amazon_iot_greengrass/errors/list_bulk_deployments_error.py` |
| `BadRequestException` | `amazon_iot_greengrass/models/bad_request_exception.py` |

### client.greengrass.list_client_devices_associated_with_core_device

- **Route**: `GET /greengrass/v2/coreDevices/{coreDeviceThingName}/associatedClientDevices`
- **Auth**: `sigv4`
- **Signature**: `def list_client_devices_associated_with_core_device(core_device_thing_name: str, *, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `core_device_thing_name`
- **Params**: `core_device_thing_name` — path `coreDeviceThingName` · `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `ListClientDevicesAssociatedWithCoreDeviceResponse`
- **Returns (raw)**: `ApiResult[ListClientDevicesAssociatedWithCoreDeviceResponse, ListClientDevicesAssociatedWithCoreDeviceErrorBody]`
- **Error**: `ListClientDevicesAssociatedWithCoreDeviceErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListClientDevicesAssociatedWithCoreDeviceResponse` | `amazon_iot_greengrass/models/list_client_devices_associated_with_core_device_response.py` |
| `ListClientDevicesAssociatedWithCoreDeviceErrorBody` | `amazon_iot_greengrass/errors/list_client_devices_associated_with_core_device_error.py` |
| `ValidationException` | `amazon_iot_greengrass/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_iot_greengrass/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_iot_greengrass/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_iot_greengrass/models/throttling_exception.py` |
| `InternalServerException` | `amazon_iot_greengrass/models/internal_server_exception.py` |

### client.greengrass.list_component_versions

- **Route**: `GET /greengrass/v2/components/{arn}/versions`
- **Auth**: `sigv4`
- **Signature**: `def list_component_versions(arn: str, *, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `arn`
- **Params**: `arn` — path · `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `ListComponentVersionsResponse`
- **Returns (raw)**: `ApiResult[ListComponentVersionsResponse, ListComponentVersionsErrorBody]`
- **Error**: `ListComponentVersionsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListComponentVersionsResponse` | `amazon_iot_greengrass/models/list_component_versions_response.py` |
| `ListComponentVersionsErrorBody` | `amazon_iot_greengrass/errors/list_component_versions_error.py` |
| `ValidationException` | `amazon_iot_greengrass/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_iot_greengrass/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_iot_greengrass/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_iot_greengrass/models/throttling_exception.py` |
| `InternalServerException` | `amazon_iot_greengrass/models/internal_server_exception.py` |

### client.greengrass.list_components

- **Route**: `GET /greengrass/v2/components`
- **Auth**: `sigv4`
- **Signature**: `def list_components(*, scope: ScopeOrStr | None = None, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `scope` — query · `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `ListComponentsResponse`
- **Returns (raw)**: `ApiResult[ListComponentsResponse, ListComponentsErrorBody]`
- **Error**: `ListComponentsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ScopeOrStr` | `amazon_iot_greengrass/models/enums/scope.py` |
| `ListComponentsResponse` | `amazon_iot_greengrass/models/list_components_response.py` |
| `ListComponentsErrorBody` | `amazon_iot_greengrass/errors/list_components_error.py` |
| `ValidationException` | `amazon_iot_greengrass/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_iot_greengrass/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_iot_greengrass/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_iot_greengrass/models/throttling_exception.py` |
| `InternalServerException` | `amazon_iot_greengrass/models/internal_server_exception.py` |

### client.greengrass.list_connector_definitions

- **Route**: `GET /greengrass/definition/connectors`
- **Auth**: `sigv4`
- **Signature**: `def list_connector_definitions(*, max_results: str | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `max_results` — query `MaxResults` · `next_token` — query `NextToken`
- **Returns (parsed)**: `ListConnectorDefinitionsResponse`
- **Returns (raw)**: `ApiResult[ListConnectorDefinitionsResponse, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ListConnectorDefinitionsResponse` | `amazon_iot_greengrass/models/list_connector_definitions_response.py` |

### client.greengrass.list_core_definitions

- **Route**: `GET /greengrass/definition/cores`
- **Auth**: `sigv4`
- **Signature**: `def list_core_definitions(*, max_results: str | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `max_results` — query `MaxResults` · `next_token` — query `NextToken`
- **Returns (parsed)**: `ListCoreDefinitionsResponse`
- **Returns (raw)**: `ApiResult[ListCoreDefinitionsResponse, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ListCoreDefinitionsResponse` | `amazon_iot_greengrass/models/list_core_definitions_response.py` |

### client.greengrass.list_core_devices

- **Route**: `GET /greengrass/v2/coreDevices`
- **Auth**: `sigv4`
- **Signature**: `def list_core_devices(*, thing_group_arn: str | None = None, status: StatusListCoreDevicesOrStr | None = None, max_results: int | None = None, next_token: str | None = None, runtime: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `thing_group_arn` — query `thingGroupArn` · `status` — query · `max_results` — query `maxResults` · `next_token` — query `nextToken` · `runtime` — query
- **Returns (parsed)**: `ListCoreDevicesResponse`
- **Returns (raw)**: `ApiResult[ListCoreDevicesResponse, ListCoreDevicesErrorBody]`
- **Error**: `ListCoreDevicesErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `StatusListCoreDevicesOrStr` | `amazon_iot_greengrass/models/enums/status_list_core_devices.py` |
| `ListCoreDevicesResponse` | `amazon_iot_greengrass/models/list_core_devices_response.py` |
| `ListCoreDevicesErrorBody` | `amazon_iot_greengrass/errors/list_core_devices_error.py` |
| `ValidationException` | `amazon_iot_greengrass/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_iot_greengrass/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_iot_greengrass/models/throttling_exception.py` |
| `InternalServerException` | `amazon_iot_greengrass/models/internal_server_exception.py` |

### client.greengrass.list_deployments

- **Route**: `GET /greengrass/v2/deployments`
- **Auth**: `sigv4`
- **Signature**: `def list_deployments(*, target_arn: str | None = None, history_filter: HistoryFilterOrStr | None = None, parent_target_arn: str | None = None, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `target_arn` — query `targetArn` · `history_filter` — query `historyFilter` · `parent_target_arn` — query `parentTargetArn` · `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `ListDeploymentsResponse`
- **Returns (raw)**: `ApiResult[ListDeploymentsResponse, ListDeploymentsErrorBody]`
- **Error**: `ListDeploymentsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `HistoryFilterOrStr` | `amazon_iot_greengrass/models/enums/history_filter.py` |
| `ListDeploymentsResponse` | `amazon_iot_greengrass/models/list_deployments_response.py` |
| `ListDeploymentsErrorBody` | `amazon_iot_greengrass/errors/list_deployments_error.py` |
| `ValidationException` | `amazon_iot_greengrass/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_iot_greengrass/models/access_denied_exception.py` |
| `ThrottlingException` | `amazon_iot_greengrass/models/throttling_exception.py` |
| `InternalServerException` | `amazon_iot_greengrass/models/internal_server_exception.py` |

### client.greengrass.list_device_definitions

- **Route**: `GET /greengrass/definition/devices`
- **Auth**: `sigv4`
- **Signature**: `def list_device_definitions(*, max_results: str | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `max_results` — query `MaxResults` · `next_token` — query `NextToken`
- **Returns (parsed)**: `ListDeviceDefinitionsResponse`
- **Returns (raw)**: `ApiResult[ListDeviceDefinitionsResponse, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ListDeviceDefinitionsResponse` | `amazon_iot_greengrass/models/list_device_definitions_response.py` |

### client.greengrass.list_effective_deployments

- **Route**: `GET /greengrass/v2/coreDevices/{coreDeviceThingName}/effectiveDeployments`
- **Auth**: `sigv4`
- **Signature**: `def list_effective_deployments(core_device_thing_name: str, *, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `core_device_thing_name`
- **Params**: `core_device_thing_name` — path `coreDeviceThingName` · `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `ListEffectiveDeploymentsResponse`
- **Returns (raw)**: `ApiResult[ListEffectiveDeploymentsResponse, ListEffectiveDeploymentsErrorBody]`
- **Error**: `ListEffectiveDeploymentsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListEffectiveDeploymentsResponse` | `amazon_iot_greengrass/models/list_effective_deployments_response.py` |
| `ListEffectiveDeploymentsErrorBody` | `amazon_iot_greengrass/errors/list_effective_deployments_error.py` |
| `ValidationException` | `amazon_iot_greengrass/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_iot_greengrass/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_iot_greengrass/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_iot_greengrass/models/throttling_exception.py` |
| `InternalServerException` | `amazon_iot_greengrass/models/internal_server_exception.py` |

### client.greengrass.list_function_definitions

- **Route**: `GET /greengrass/definition/functions`
- **Auth**: `sigv4`
- **Signature**: `def list_function_definitions(*, max_results: str | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `max_results` — query `MaxResults` · `next_token` — query `NextToken`
- **Returns (parsed)**: `ListFunctionDefinitionsResponse`
- **Returns (raw)**: `ApiResult[ListFunctionDefinitionsResponse, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ListFunctionDefinitionsResponse` | `amazon_iot_greengrass/models/list_function_definitions_response.py` |

### client.greengrass.list_groups

- **Route**: `GET /greengrass/groups`
- **Auth**: `sigv4`
- **Signature**: `def list_groups(*, max_results: str | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `max_results` — query `MaxResults` · `next_token` — query `NextToken`
- **Returns (parsed)**: `ListGroupsResponse`
- **Returns (raw)**: `ApiResult[ListGroupsResponse, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ListGroupsResponse` | `amazon_iot_greengrass/models/list_groups_response.py` |

### client.greengrass.list_installed_components

- **Route**: `GET /greengrass/v2/coreDevices/{coreDeviceThingName}/installedComponents`
- **Auth**: `sigv4`
- **Signature**: `def list_installed_components(core_device_thing_name: str, *, max_results: int | None = None, next_token: str | None = None, topology_filter: TopologyFilterOrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `core_device_thing_name`
- **Params**: `core_device_thing_name` — path `coreDeviceThingName` · `max_results` — query `maxResults` · `next_token` — query `nextToken` · `topology_filter` — query `topologyFilter`
- **Returns (parsed)**: `ListInstalledComponentsResponse`
- **Returns (raw)**: `ApiResult[ListInstalledComponentsResponse, ListInstalledComponentsErrorBody]`
- **Error**: `ListInstalledComponentsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TopologyFilterOrStr` | `amazon_iot_greengrass/models/enums/topology_filter.py` |
| `ListInstalledComponentsResponse` | `amazon_iot_greengrass/models/list_installed_components_response.py` |
| `ListInstalledComponentsErrorBody` | `amazon_iot_greengrass/errors/list_installed_components_error.py` |
| `ValidationException` | `amazon_iot_greengrass/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_iot_greengrass/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_iot_greengrass/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_iot_greengrass/models/throttling_exception.py` |
| `InternalServerException` | `amazon_iot_greengrass/models/internal_server_exception.py` |

### client.greengrass.list_logger_definitions

- **Route**: `GET /greengrass/definition/loggers`
- **Auth**: `sigv4`
- **Signature**: `def list_logger_definitions(*, max_results: str | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `max_results` — query `MaxResults` · `next_token` — query `NextToken`
- **Returns (parsed)**: `ListLoggerDefinitionsResponse`
- **Returns (raw)**: `ApiResult[ListLoggerDefinitionsResponse, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ListLoggerDefinitionsResponse` | `amazon_iot_greengrass/models/list_logger_definitions_response.py` |

### client.greengrass.list_resource_definitions

- **Route**: `GET /greengrass/definition/resources`
- **Auth**: `sigv4`
- **Signature**: `def list_resource_definitions(*, max_results: str | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `max_results` — query `MaxResults` · `next_token` — query `NextToken`
- **Returns (parsed)**: `ListResourceDefinitionsResponse`
- **Returns (raw)**: `ApiResult[ListResourceDefinitionsResponse, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ListResourceDefinitionsResponse` | `amazon_iot_greengrass/models/list_resource_definitions_response.py` |

### client.greengrass.list_subscription_definitions

- **Route**: `GET /greengrass/definition/subscriptions`
- **Auth**: `sigv4`
- **Signature**: `def list_subscription_definitions(*, max_results: str | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `max_results` — query `MaxResults` · `next_token` — query `NextToken`
- **Returns (parsed)**: `ListSubscriptionDefinitionsResponse`
- **Returns (raw)**: `ApiResult[ListSubscriptionDefinitionsResponse, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `ListSubscriptionDefinitionsResponse` | `amazon_iot_greengrass/models/list_subscription_definitions_response.py` |

### client.greengrass.resolve_component_candidates

- **Route**: `POST /greengrass/v2/resolveComponentCandidates`
- **Auth**: `sigv4`
- **Signature**: `def resolve_component_candidates(*, body: GreengrassV2ResolveComponentCandidatesRequest | GreengrassV2ResolveComponentCandidatesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `ResolveComponentCandidatesResponse`
- **Returns (raw)**: `ApiResult[ResolveComponentCandidatesResponse, ResolveComponentCandidatesErrorBody]`
- **Error**: `ResolveComponentCandidatesErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ConflictException` [409] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GreengrassV2ResolveComponentCandidatesRequest` | `amazon_iot_greengrass/models/greengrass_v2_resolve_component_candidates_request.py` |
| `GreengrassV2ResolveComponentCandidatesRequestDict` | `amazon_iot_greengrass/models/greengrass_v2_resolve_component_candidates_request.py` |
| `ResolveComponentCandidatesResponse` | `amazon_iot_greengrass/models/resolve_component_candidates_response.py` |
| `ResolveComponentCandidatesErrorBody` | `amazon_iot_greengrass/errors/resolve_component_candidates_error.py` |
| `ValidationException` | `amazon_iot_greengrass/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_iot_greengrass/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_iot_greengrass/models/resource_not_found_exception.py` |
| `ConflictException` | `amazon_iot_greengrass/models/conflict_exception.py` |
| `ThrottlingException` | `amazon_iot_greengrass/models/throttling_exception.py` |
| `InternalServerException` | `amazon_iot_greengrass/models/internal_server_exception.py` |

### client.greengrass.start_bulk_deployment

- **Route**: `POST /greengrass/bulk/deployments`
- **Auth**: `sigv4`
- **Signature**: `def start_bulk_deployment(*, x_amzn_client_token: str | None = None, body: GreengrassBulkDeploymentsRequest | GreengrassBulkDeploymentsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `x_amzn_client_token` — header `X-Amzn-Client-Token` · `body` — JSON body
- **Returns (parsed)**: `StartBulkDeploymentResponse`
- **Returns (raw)**: `ApiResult[StartBulkDeploymentResponse, StartBulkDeploymentErrorBody]`
- **Error**: `StartBulkDeploymentErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GreengrassBulkDeploymentsRequest` | `amazon_iot_greengrass/models/greengrass_bulk_deployments_request.py` |
| `GreengrassBulkDeploymentsRequestDict` | `amazon_iot_greengrass/models/greengrass_bulk_deployments_request.py` |
| `StartBulkDeploymentResponse` | `amazon_iot_greengrass/models/start_bulk_deployment_response.py` |
| `StartBulkDeploymentErrorBody` | `amazon_iot_greengrass/errors/start_bulk_deployment_error.py` |
| `BadRequestException` | `amazon_iot_greengrass/models/bad_request_exception.py` |

### client.greengrass.update_connectivity_info

- **Route**: `PUT /greengrass/things/{thingName}/connectivityInfo`
- **Auth**: `sigv4`
- **Signature**: `def update_connectivity_info(thing_name: str, *, body: GreengrassThingsConnectivityInfoRequest | GreengrassThingsConnectivityInfoRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `thing_name`
- **Params**: `thing_name` — path `thingName` · `body` — JSON body
- **Returns (parsed)**: `UpdateConnectivityInfoResponse`
- **Returns (raw)**: `ApiResult[UpdateConnectivityInfoResponse, UpdateConnectivityInfoErrorBody]`
- **Error**: `UpdateConnectivityInfoErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GreengrassThingsConnectivityInfoRequest` | `amazon_iot_greengrass/models/greengrass_things_connectivity_info_request.py` |
| `GreengrassThingsConnectivityInfoRequestDict` | `amazon_iot_greengrass/models/greengrass_things_connectivity_info_request.py` |
| `UpdateConnectivityInfoResponse` | `amazon_iot_greengrass/models/update_connectivity_info_response.py` |
| `UpdateConnectivityInfoErrorBody` | `amazon_iot_greengrass/errors/update_connectivity_info_error.py` |
| `ValidationException` | `amazon_iot_greengrass/models/validation_exception.py` |
| `InternalServerException` | `amazon_iot_greengrass/models/internal_server_exception.py` |

### client.greengrass.update_connectivity_info1

- **Route**: `PUT /greengrass/things/{ThingName}/connectivityInfo`
- **Auth**: `sigv4`
- **Signature**: `def update_connectivity_info1(thing_name: str, *, body: GreengrassThingsConnectivityInfoRequestUpdateConnectivityInfo | GreengrassThingsConnectivityInfoRequestUpdateConnectivityInfoDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `thing_name`
- **Params**: `thing_name` — path `ThingName` · `body` — JSON body
- **Returns (parsed)**: `GreengrassUpdateConnectivityInfoResponse`
- **Returns (raw)**: `ApiResult[GreengrassUpdateConnectivityInfoResponse, UpdateConnectivityInfo1ErrorBody]`
- **Error**: `UpdateConnectivityInfo1ErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GreengrassThingsConnectivityInfoRequestUpdateConnectivityInfo` | `amazon_iot_greengrass/models/greengrass_things_connectivity_info_request_update_connectivity_info.py` |
| `GreengrassThingsConnectivityInfoRequestUpdateConnectivityInfoDict` | `amazon_iot_greengrass/models/greengrass_things_connectivity_info_request_update_connectivity_info.py` |
| `GreengrassUpdateConnectivityInfoResponse` | `amazon_iot_greengrass/models/greengrass_update_connectivity_info_response.py` |
| `UpdateConnectivityInfo1ErrorBody` | `amazon_iot_greengrass/errors/update_connectivity_info1_error.py` |
| `BadRequestException` | `amazon_iot_greengrass/models/bad_request_exception.py` |
| `InternalServerErrorException` | `amazon_iot_greengrass/models/internal_server_error_exception.py` |

### client.greengrass.update_connector_definition

- **Route**: `PUT /greengrass/definition/connectors/{ConnectorDefinitionId}`
- **Auth**: `sigv4`
- **Signature**: `def update_connector_definition(connector_definition_id: str, *, body: GreengrassDefinitionConnectorsRequestUpdateConnectorDefinition | GreengrassDefinitionConnectorsRequestUpdateConnectorDefinitionDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `connector_definition_id`
- **Params**: `connector_definition_id` — path `ConnectorDefinitionId` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], UpdateConnectorDefinitionErrorBody]`
- **Error**: `UpdateConnectorDefinitionErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GreengrassDefinitionConnectorsRequestUpdateConnectorDefinition` | `amazon_iot_greengrass/models/greengrass_definition_connectors_request_update_connector_definition.py` |
| `GreengrassDefinitionConnectorsRequestUpdateConnectorDefinitionDict` | `amazon_iot_greengrass/models/greengrass_definition_connectors_request_update_connector_definition.py` |
| `UpdateConnectorDefinitionErrorBody` | `amazon_iot_greengrass/errors/update_connector_definition_error.py` |
| `BadRequestException` | `amazon_iot_greengrass/models/bad_request_exception.py` |

### client.greengrass.update_core_definition

- **Route**: `PUT /greengrass/definition/cores/{CoreDefinitionId}`
- **Auth**: `sigv4`
- **Signature**: `def update_core_definition(core_definition_id: str, *, body: GreengrassDefinitionCoresRequestUpdateCoreDefinition | GreengrassDefinitionCoresRequestUpdateCoreDefinitionDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `core_definition_id`
- **Params**: `core_definition_id` — path `CoreDefinitionId` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], UpdateCoreDefinitionErrorBody]`
- **Error**: `UpdateCoreDefinitionErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GreengrassDefinitionCoresRequestUpdateCoreDefinition` | `amazon_iot_greengrass/models/greengrass_definition_cores_request_update_core_definition.py` |
| `GreengrassDefinitionCoresRequestUpdateCoreDefinitionDict` | `amazon_iot_greengrass/models/greengrass_definition_cores_request_update_core_definition.py` |
| `UpdateCoreDefinitionErrorBody` | `amazon_iot_greengrass/errors/update_core_definition_error.py` |
| `BadRequestException` | `amazon_iot_greengrass/models/bad_request_exception.py` |

### client.greengrass.update_device_definition

- **Route**: `PUT /greengrass/definition/devices/{DeviceDefinitionId}`
- **Auth**: `sigv4`
- **Signature**: `def update_device_definition(device_definition_id: str, *, body: GreengrassDefinitionDevicesRequestUpdateDeviceDefinition | GreengrassDefinitionDevicesRequestUpdateDeviceDefinitionDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `device_definition_id`
- **Params**: `device_definition_id` — path `DeviceDefinitionId` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], UpdateDeviceDefinitionErrorBody]`
- **Error**: `UpdateDeviceDefinitionErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GreengrassDefinitionDevicesRequestUpdateDeviceDefinition` | `amazon_iot_greengrass/models/greengrass_definition_devices_request_update_device_definition.py` |
| `GreengrassDefinitionDevicesRequestUpdateDeviceDefinitionDict` | `amazon_iot_greengrass/models/greengrass_definition_devices_request_update_device_definition.py` |
| `UpdateDeviceDefinitionErrorBody` | `amazon_iot_greengrass/errors/update_device_definition_error.py` |
| `BadRequestException` | `amazon_iot_greengrass/models/bad_request_exception.py` |

### client.greengrass.update_function_definition

- **Route**: `PUT /greengrass/definition/functions/{FunctionDefinitionId}`
- **Auth**: `sigv4`
- **Signature**: `def update_function_definition(function_definition_id: str, *, body: GreengrassDefinitionFunctionsRequestUpdateFunctionDefinition | GreengrassDefinitionFunctionsRequestUpdateFunctionDefinitionDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `function_definition_id`
- **Params**: `function_definition_id` — path `FunctionDefinitionId` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], UpdateFunctionDefinitionErrorBody]`
- **Error**: `UpdateFunctionDefinitionErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GreengrassDefinitionFunctionsRequestUpdateFunctionDefinition` | `amazon_iot_greengrass/models/greengrass_definition_functions_request_update_function_definition.py` |
| `GreengrassDefinitionFunctionsRequestUpdateFunctionDefinitionDict` | `amazon_iot_greengrass/models/greengrass_definition_functions_request_update_function_definition.py` |
| `UpdateFunctionDefinitionErrorBody` | `amazon_iot_greengrass/errors/update_function_definition_error.py` |
| `BadRequestException` | `amazon_iot_greengrass/models/bad_request_exception.py` |

### client.greengrass.update_group

- **Route**: `PUT /greengrass/groups/{GroupId}`
- **Auth**: `sigv4`
- **Signature**: `def update_group(group_id: str, *, body: GreengrassGroupsRequestUpdateGroup | GreengrassGroupsRequestUpdateGroupDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `group_id`
- **Params**: `group_id` — path `GroupId` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], UpdateGroupErrorBody]`
- **Error**: `UpdateGroupErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GreengrassGroupsRequestUpdateGroup` | `amazon_iot_greengrass/models/greengrass_groups_request_update_group.py` |
| `GreengrassGroupsRequestUpdateGroupDict` | `amazon_iot_greengrass/models/greengrass_groups_request_update_group.py` |
| `UpdateGroupErrorBody` | `amazon_iot_greengrass/errors/update_group_error.py` |
| `BadRequestException` | `amazon_iot_greengrass/models/bad_request_exception.py` |

### client.greengrass.update_logger_definition

- **Route**: `PUT /greengrass/definition/loggers/{LoggerDefinitionId}`
- **Auth**: `sigv4`
- **Signature**: `def update_logger_definition(logger_definition_id: str, *, body: GreengrassDefinitionLoggersRequestUpdateLoggerDefinition | GreengrassDefinitionLoggersRequestUpdateLoggerDefinitionDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `logger_definition_id`
- **Params**: `logger_definition_id` — path `LoggerDefinitionId` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], UpdateLoggerDefinitionErrorBody]`
- **Error**: `UpdateLoggerDefinitionErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GreengrassDefinitionLoggersRequestUpdateLoggerDefinition` | `amazon_iot_greengrass/models/greengrass_definition_loggers_request_update_logger_definition.py` |
| `GreengrassDefinitionLoggersRequestUpdateLoggerDefinitionDict` | `amazon_iot_greengrass/models/greengrass_definition_loggers_request_update_logger_definition.py` |
| `UpdateLoggerDefinitionErrorBody` | `amazon_iot_greengrass/errors/update_logger_definition_error.py` |
| `BadRequestException` | `amazon_iot_greengrass/models/bad_request_exception.py` |

### client.greengrass.update_resource_definition

- **Route**: `PUT /greengrass/definition/resources/{ResourceDefinitionId}`
- **Auth**: `sigv4`
- **Signature**: `def update_resource_definition(resource_definition_id: str, *, body: GreengrassDefinitionResourcesRequestUpdateResourceDefinition | GreengrassDefinitionResourcesRequestUpdateResourceDefinitionDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `resource_definition_id`
- **Params**: `resource_definition_id` — path `ResourceDefinitionId` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], UpdateResourceDefinitionErrorBody]`
- **Error**: `UpdateResourceDefinitionErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GreengrassDefinitionResourcesRequestUpdateResourceDefinition` | `amazon_iot_greengrass/models/greengrass_definition_resources_request_update_resource_definition.py` |
| `GreengrassDefinitionResourcesRequestUpdateResourceDefinitionDict` | `amazon_iot_greengrass/models/greengrass_definition_resources_request_update_resource_definition.py` |
| `UpdateResourceDefinitionErrorBody` | `amazon_iot_greengrass/errors/update_resource_definition_error.py` |
| `BadRequestException` | `amazon_iot_greengrass/models/bad_request_exception.py` |

### client.greengrass.update_subscription_definition

- **Route**: `PUT /greengrass/definition/subscriptions/{SubscriptionDefinitionId}`
- **Auth**: `sigv4`
- **Signature**: `def update_subscription_definition(subscription_definition_id: str, *, body: GreengrassDefinitionSubscriptionsRequestUpdateSubscriptionDefinition | GreengrassDefinitionSubscriptionsRequestUpdateSubscriptionDefinitionDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `subscription_definition_id`
- **Params**: `subscription_definition_id` — path `SubscriptionDefinitionId` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], UpdateSubscriptionDefinitionErrorBody]`
- **Error**: `UpdateSubscriptionDefinitionErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GreengrassDefinitionSubscriptionsRequestUpdateSubscriptionDefinition` | `amazon_iot_greengrass/models/greengrass_definition_subscriptions_request_update_subscription_definition.py` |
| `GreengrassDefinitionSubscriptionsRequestUpdateSubscriptionDefinitionDict` | `amazon_iot_greengrass/models/greengrass_definition_subscriptions_request_update_subscription_definition.py` |
| `UpdateSubscriptionDefinitionErrorBody` | `amazon_iot_greengrass/errors/update_subscription_definition_error.py` |
| `BadRequestException` | `amazon_iot_greengrass/models/bad_request_exception.py` |

