<!-- Generated file — do not edit; regenerated with the SDK. -->

# Versions — operations

Accessor: `client.versions` · Source: `amazon_iot_greengrass/apis/versions.py` · 25 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.versions.create_connector_definition_version

- **Route**: `POST /greengrass/definition/connectors/{ConnectorDefinitionId}/versions`
- **Auth**: `sigv4`
- **Signature**: `def create_connector_definition_version(connector_definition_id: str, *, x_amzn_client_token: str | None = None, body: ConnectorDefinitionVersion | ConnectorDefinitionVersionDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `connector_definition_id`
- **Params**: `connector_definition_id` — path `ConnectorDefinitionId` · `x_amzn_client_token` — header `X-Amzn-Client-Token` · `body` — JSON body
- **Returns (parsed)**: `CreateConnectorDefinitionVersionResponse`
- **Returns (raw)**: `ApiResult[CreateConnectorDefinitionVersionResponse, CreateConnectorDefinitionVersionErrorBody]`
- **Error**: `CreateConnectorDefinitionVersionErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ConnectorDefinitionVersion` | `amazon_iot_greengrass/models/connector_definition_version.py` |
| `ConnectorDefinitionVersionDict` | `amazon_iot_greengrass/models/connector_definition_version.py` |
| `CreateConnectorDefinitionVersionResponse` | `amazon_iot_greengrass/models/create_connector_definition_version_response.py` |
| `CreateConnectorDefinitionVersionErrorBody` | `amazon_iot_greengrass/errors/create_connector_definition_version_error.py` |
| `BadRequestException` | `amazon_iot_greengrass/models/bad_request_exception.py` |

### client.versions.create_core_definition_version

- **Route**: `POST /greengrass/definition/cores/{CoreDefinitionId}/versions`
- **Auth**: `sigv4`
- **Signature**: `def create_core_definition_version(core_definition_id: str, *, x_amzn_client_token: str | None = None, body: CoreDefinitionVersion | CoreDefinitionVersionDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `core_definition_id`
- **Params**: `core_definition_id` — path `CoreDefinitionId` · `x_amzn_client_token` — header `X-Amzn-Client-Token` · `body` — JSON body
- **Returns (parsed)**: `CreateCoreDefinitionVersionResponse`
- **Returns (raw)**: `ApiResult[CreateCoreDefinitionVersionResponse, CreateCoreDefinitionVersionErrorBody]`
- **Error**: `CreateCoreDefinitionVersionErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CoreDefinitionVersion` | `amazon_iot_greengrass/models/core_definition_version.py` |
| `CoreDefinitionVersionDict` | `amazon_iot_greengrass/models/core_definition_version.py` |
| `CreateCoreDefinitionVersionResponse` | `amazon_iot_greengrass/models/create_core_definition_version_response.py` |
| `CreateCoreDefinitionVersionErrorBody` | `amazon_iot_greengrass/errors/create_core_definition_version_error.py` |
| `BadRequestException` | `amazon_iot_greengrass/models/bad_request_exception.py` |

### client.versions.create_device_definition_version

- **Route**: `POST /greengrass/definition/devices/{DeviceDefinitionId}/versions`
- **Auth**: `sigv4`
- **Signature**: `def create_device_definition_version(device_definition_id: str, *, x_amzn_client_token: str | None = None, body: DeviceDefinitionVersion | DeviceDefinitionVersionDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `device_definition_id`
- **Params**: `device_definition_id` — path `DeviceDefinitionId` · `x_amzn_client_token` — header `X-Amzn-Client-Token` · `body` — JSON body
- **Returns (parsed)**: `CreateDeviceDefinitionVersionResponse`
- **Returns (raw)**: `ApiResult[CreateDeviceDefinitionVersionResponse, CreateDeviceDefinitionVersionErrorBody]`
- **Error**: `CreateDeviceDefinitionVersionErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeviceDefinitionVersion` | `amazon_iot_greengrass/models/device_definition_version.py` |
| `DeviceDefinitionVersionDict` | `amazon_iot_greengrass/models/device_definition_version.py` |
| `CreateDeviceDefinitionVersionResponse` | `amazon_iot_greengrass/models/create_device_definition_version_response.py` |
| `CreateDeviceDefinitionVersionErrorBody` | `amazon_iot_greengrass/errors/create_device_definition_version_error.py` |
| `BadRequestException` | `amazon_iot_greengrass/models/bad_request_exception.py` |

### client.versions.create_function_definition_version

- **Route**: `POST /greengrass/definition/functions/{FunctionDefinitionId}/versions`
- **Auth**: `sigv4`
- **Signature**: `def create_function_definition_version(function_definition_id: str, *, x_amzn_client_token: str | None = None, body: FunctionDefinitionVersion | FunctionDefinitionVersionDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `function_definition_id`
- **Params**: `function_definition_id` — path `FunctionDefinitionId` · `x_amzn_client_token` — header `X-Amzn-Client-Token` · `body` — JSON body
- **Returns (parsed)**: `CreateFunctionDefinitionVersionResponse`
- **Returns (raw)**: `ApiResult[CreateFunctionDefinitionVersionResponse, CreateFunctionDefinitionVersionErrorBody]`
- **Error**: `CreateFunctionDefinitionVersionErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `FunctionDefinitionVersion` | `amazon_iot_greengrass/models/function_definition_version.py` |
| `FunctionDefinitionVersionDict` | `amazon_iot_greengrass/models/function_definition_version.py` |
| `CreateFunctionDefinitionVersionResponse` | `amazon_iot_greengrass/models/create_function_definition_version_response.py` |
| `CreateFunctionDefinitionVersionErrorBody` | `amazon_iot_greengrass/errors/create_function_definition_version_error.py` |
| `BadRequestException` | `amazon_iot_greengrass/models/bad_request_exception.py` |

### client.versions.create_group_version

- **Route**: `POST /greengrass/groups/{GroupId}/versions`
- **Auth**: `sigv4`
- **Signature**: `def create_group_version(group_id: str, *, x_amzn_client_token: str | None = None, body: GroupVersion | GroupVersionDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `group_id`
- **Params**: `group_id` — path `GroupId` · `x_amzn_client_token` — header `X-Amzn-Client-Token` · `body` — JSON body
- **Returns (parsed)**: `CreateGroupVersionResponse`
- **Returns (raw)**: `ApiResult[CreateGroupVersionResponse, CreateGroupVersionErrorBody]`
- **Error**: `CreateGroupVersionErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GroupVersion` | `amazon_iot_greengrass/models/group_version.py` |
| `GroupVersionDict` | `amazon_iot_greengrass/models/group_version.py` |
| `CreateGroupVersionResponse` | `amazon_iot_greengrass/models/create_group_version_response.py` |
| `CreateGroupVersionErrorBody` | `amazon_iot_greengrass/errors/create_group_version_error.py` |
| `BadRequestException` | `amazon_iot_greengrass/models/bad_request_exception.py` |

### client.versions.create_logger_definition_version

- **Route**: `POST /greengrass/definition/loggers/{LoggerDefinitionId}/versions`
- **Auth**: `sigv4`
- **Signature**: `def create_logger_definition_version(logger_definition_id: str, *, x_amzn_client_token: str | None = None, body: LoggerDefinitionVersion | LoggerDefinitionVersionDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `logger_definition_id`
- **Params**: `logger_definition_id` — path `LoggerDefinitionId` · `x_amzn_client_token` — header `X-Amzn-Client-Token` · `body` — JSON body
- **Returns (parsed)**: `CreateLoggerDefinitionVersionResponse`
- **Returns (raw)**: `ApiResult[CreateLoggerDefinitionVersionResponse, CreateLoggerDefinitionVersionErrorBody]`
- **Error**: `CreateLoggerDefinitionVersionErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `LoggerDefinitionVersion` | `amazon_iot_greengrass/models/logger_definition_version.py` |
| `LoggerDefinitionVersionDict` | `amazon_iot_greengrass/models/logger_definition_version.py` |
| `CreateLoggerDefinitionVersionResponse` | `amazon_iot_greengrass/models/create_logger_definition_version_response.py` |
| `CreateLoggerDefinitionVersionErrorBody` | `amazon_iot_greengrass/errors/create_logger_definition_version_error.py` |
| `BadRequestException` | `amazon_iot_greengrass/models/bad_request_exception.py` |

### client.versions.create_resource_definition_version

- **Route**: `POST /greengrass/definition/resources/{ResourceDefinitionId}/versions`
- **Auth**: `sigv4`
- **Signature**: `def create_resource_definition_version(resource_definition_id: str, *, x_amzn_client_token: str | None = None, body: ResourceDefinitionVersion | ResourceDefinitionVersionDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `resource_definition_id`
- **Params**: `resource_definition_id` — path `ResourceDefinitionId` · `x_amzn_client_token` — header `X-Amzn-Client-Token` · `body` — JSON body
- **Returns (parsed)**: `CreateResourceDefinitionVersionResponse`
- **Returns (raw)**: `ApiResult[CreateResourceDefinitionVersionResponse, CreateResourceDefinitionVersionErrorBody]`
- **Error**: `CreateResourceDefinitionVersionErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ResourceDefinitionVersion` | `amazon_iot_greengrass/models/resource_definition_version.py` |
| `ResourceDefinitionVersionDict` | `amazon_iot_greengrass/models/resource_definition_version.py` |
| `CreateResourceDefinitionVersionResponse` | `amazon_iot_greengrass/models/create_resource_definition_version_response.py` |
| `CreateResourceDefinitionVersionErrorBody` | `amazon_iot_greengrass/errors/create_resource_definition_version_error.py` |
| `BadRequestException` | `amazon_iot_greengrass/models/bad_request_exception.py` |

### client.versions.create_subscription_definition_version

- **Route**: `POST /greengrass/definition/subscriptions/{SubscriptionDefinitionId}/versions`
- **Auth**: `sigv4`
- **Signature**: `def create_subscription_definition_version(subscription_definition_id: str, *, x_amzn_client_token: str | None = None, body: SubscriptionDefinitionVersion | SubscriptionDefinitionVersionDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `subscription_definition_id`
- **Params**: `subscription_definition_id` — path `SubscriptionDefinitionId` · `x_amzn_client_token` — header `X-Amzn-Client-Token` · `body` — JSON body
- **Returns (parsed)**: `CreateSubscriptionDefinitionVersionResponse`
- **Returns (raw)**: `ApiResult[CreateSubscriptionDefinitionVersionResponse, CreateSubscriptionDefinitionVersionErrorBody]`
- **Error**: `CreateSubscriptionDefinitionVersionErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `SubscriptionDefinitionVersion` | `amazon_iot_greengrass/models/subscription_definition_version.py` |
| `SubscriptionDefinitionVersionDict` | `amazon_iot_greengrass/models/subscription_definition_version.py` |
| `CreateSubscriptionDefinitionVersionResponse` | `amazon_iot_greengrass/models/create_subscription_definition_version_response.py` |
| `CreateSubscriptionDefinitionVersionErrorBody` | `amazon_iot_greengrass/errors/create_subscription_definition_version_error.py` |
| `BadRequestException` | `amazon_iot_greengrass/models/bad_request_exception.py` |

### client.versions.get_connector_definition_version

- **Route**: `GET /greengrass/definition/connectors/{ConnectorDefinitionId}/versions/{ConnectorDefinitionVersionId}`
- **Auth**: `sigv4`
- **Signature**: `def get_connector_definition_version(connector_definition_id: str, connector_definition_version_id: str, *, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `connector_definition_id`, `connector_definition_version_id`
- **Params**: `connector_definition_id` — path `ConnectorDefinitionId` · `connector_definition_version_id` — path `ConnectorDefinitionVersionId` · `next_token` — query `NextToken`
- **Returns (parsed)**: `GetConnectorDefinitionVersionResponse`
- **Returns (raw)**: `ApiResult[GetConnectorDefinitionVersionResponse, GetConnectorDefinitionVersionErrorBody]`
- **Error**: `GetConnectorDefinitionVersionErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetConnectorDefinitionVersionResponse` | `amazon_iot_greengrass/models/get_connector_definition_version_response.py` |
| `GetConnectorDefinitionVersionErrorBody` | `amazon_iot_greengrass/errors/get_connector_definition_version_error.py` |
| `BadRequestException` | `amazon_iot_greengrass/models/bad_request_exception.py` |

### client.versions.get_core_definition_version

- **Route**: `GET /greengrass/definition/cores/{CoreDefinitionId}/versions/{CoreDefinitionVersionId}`
- **Auth**: `sigv4`
- **Signature**: `def get_core_definition_version(core_definition_id: str, core_definition_version_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `core_definition_id`, `core_definition_version_id`
- **Params**: `core_definition_id` — path `CoreDefinitionId` · `core_definition_version_id` — path `CoreDefinitionVersionId`
- **Returns (parsed)**: `GetCoreDefinitionVersionResponse`
- **Returns (raw)**: `ApiResult[GetCoreDefinitionVersionResponse, GetCoreDefinitionVersionErrorBody]`
- **Error**: `GetCoreDefinitionVersionErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetCoreDefinitionVersionResponse` | `amazon_iot_greengrass/models/get_core_definition_version_response.py` |
| `GetCoreDefinitionVersionErrorBody` | `amazon_iot_greengrass/errors/get_core_definition_version_error.py` |
| `BadRequestException` | `amazon_iot_greengrass/models/bad_request_exception.py` |

### client.versions.get_device_definition_version

- **Route**: `GET /greengrass/definition/devices/{DeviceDefinitionId}/versions/{DeviceDefinitionVersionId}`
- **Auth**: `sigv4`
- **Signature**: `def get_device_definition_version(device_definition_id: str, device_definition_version_id: str, *, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `device_definition_id`, `device_definition_version_id`
- **Params**: `device_definition_id` — path `DeviceDefinitionId` · `device_definition_version_id` — path `DeviceDefinitionVersionId` · `next_token` — query `NextToken`
- **Returns (parsed)**: `GetDeviceDefinitionVersionResponse`
- **Returns (raw)**: `ApiResult[GetDeviceDefinitionVersionResponse, GetDeviceDefinitionVersionErrorBody]`
- **Error**: `GetDeviceDefinitionVersionErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetDeviceDefinitionVersionResponse` | `amazon_iot_greengrass/models/get_device_definition_version_response.py` |
| `GetDeviceDefinitionVersionErrorBody` | `amazon_iot_greengrass/errors/get_device_definition_version_error.py` |
| `BadRequestException` | `amazon_iot_greengrass/models/bad_request_exception.py` |

### client.versions.get_function_definition_version

- **Route**: `GET /greengrass/definition/functions/{FunctionDefinitionId}/versions/{FunctionDefinitionVersionId}`
- **Auth**: `sigv4`
- **Signature**: `def get_function_definition_version(function_definition_id: str, function_definition_version_id: str, *, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `function_definition_id`, `function_definition_version_id`
- **Params**: `function_definition_id` — path `FunctionDefinitionId` · `function_definition_version_id` — path `FunctionDefinitionVersionId` · `next_token` — query `NextToken`
- **Returns (parsed)**: `GetFunctionDefinitionVersionResponse`
- **Returns (raw)**: `ApiResult[GetFunctionDefinitionVersionResponse, GetFunctionDefinitionVersionErrorBody]`
- **Error**: `GetFunctionDefinitionVersionErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetFunctionDefinitionVersionResponse` | `amazon_iot_greengrass/models/get_function_definition_version_response.py` |
| `GetFunctionDefinitionVersionErrorBody` | `amazon_iot_greengrass/errors/get_function_definition_version_error.py` |
| `BadRequestException` | `amazon_iot_greengrass/models/bad_request_exception.py` |

### client.versions.get_group_version

- **Route**: `GET /greengrass/groups/{GroupId}/versions/{GroupVersionId}`
- **Auth**: `sigv4`
- **Signature**: `def get_group_version(group_id: str, group_version_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `group_id`, `group_version_id`
- **Params**: `group_id` — path `GroupId` · `group_version_id` — path `GroupVersionId`
- **Returns (parsed)**: `GetGroupVersionResponse`
- **Returns (raw)**: `ApiResult[GetGroupVersionResponse, GetGroupVersionErrorBody]`
- **Error**: `GetGroupVersionErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetGroupVersionResponse` | `amazon_iot_greengrass/models/get_group_version_response.py` |
| `GetGroupVersionErrorBody` | `amazon_iot_greengrass/errors/get_group_version_error.py` |
| `BadRequestException` | `amazon_iot_greengrass/models/bad_request_exception.py` |

### client.versions.get_logger_definition_version

- **Route**: `GET /greengrass/definition/loggers/{LoggerDefinitionId}/versions/{LoggerDefinitionVersionId}`
- **Auth**: `sigv4`
- **Signature**: `def get_logger_definition_version(logger_definition_id: str, logger_definition_version_id: str, *, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `logger_definition_id`, `logger_definition_version_id`
- **Params**: `logger_definition_id` — path `LoggerDefinitionId` · `logger_definition_version_id` — path `LoggerDefinitionVersionId` · `next_token` — query `NextToken`
- **Returns (parsed)**: `GetLoggerDefinitionVersionResponse`
- **Returns (raw)**: `ApiResult[GetLoggerDefinitionVersionResponse, GetLoggerDefinitionVersionErrorBody]`
- **Error**: `GetLoggerDefinitionVersionErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetLoggerDefinitionVersionResponse` | `amazon_iot_greengrass/models/get_logger_definition_version_response.py` |
| `GetLoggerDefinitionVersionErrorBody` | `amazon_iot_greengrass/errors/get_logger_definition_version_error.py` |
| `BadRequestException` | `amazon_iot_greengrass/models/bad_request_exception.py` |

### client.versions.get_resource_definition_version

- **Route**: `GET /greengrass/definition/resources/{ResourceDefinitionId}/versions/{ResourceDefinitionVersionId}`
- **Auth**: `sigv4`
- **Signature**: `def get_resource_definition_version(resource_definition_id: str, resource_definition_version_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `resource_definition_id`, `resource_definition_version_id`
- **Params**: `resource_definition_id` — path `ResourceDefinitionId` · `resource_definition_version_id` — path `ResourceDefinitionVersionId`
- **Returns (parsed)**: `GetResourceDefinitionVersionResponse`
- **Returns (raw)**: `ApiResult[GetResourceDefinitionVersionResponse, GetResourceDefinitionVersionErrorBody]`
- **Error**: `GetResourceDefinitionVersionErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetResourceDefinitionVersionResponse` | `amazon_iot_greengrass/models/get_resource_definition_version_response.py` |
| `GetResourceDefinitionVersionErrorBody` | `amazon_iot_greengrass/errors/get_resource_definition_version_error.py` |
| `BadRequestException` | `amazon_iot_greengrass/models/bad_request_exception.py` |

### client.versions.get_subscription_definition_version

- **Route**: `GET /greengrass/definition/subscriptions/{SubscriptionDefinitionId}/versions/{SubscriptionDefinitionVersionId}`
- **Auth**: `sigv4`
- **Signature**: `def get_subscription_definition_version(subscription_definition_id: str, subscription_definition_version_id: str, *, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `subscription_definition_id`, `subscription_definition_version_id`
- **Params**: `subscription_definition_id` — path `SubscriptionDefinitionId` · `subscription_definition_version_id` — path `SubscriptionDefinitionVersionId` · `next_token` — query `NextToken`
- **Returns (parsed)**: `GetSubscriptionDefinitionVersionResponse`
- **Returns (raw)**: `ApiResult[GetSubscriptionDefinitionVersionResponse, GetSubscriptionDefinitionVersionErrorBody]`
- **Error**: `GetSubscriptionDefinitionVersionErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetSubscriptionDefinitionVersionResponse` | `amazon_iot_greengrass/models/get_subscription_definition_version_response.py` |
| `GetSubscriptionDefinitionVersionErrorBody` | `amazon_iot_greengrass/errors/get_subscription_definition_version_error.py` |
| `BadRequestException` | `amazon_iot_greengrass/models/bad_request_exception.py` |

### client.versions.list_component_versions2

- **Route**: `GET /greengrass/v2/components/{arn}/versions`
- **Auth**: `sigv4`
- **Signature**: `def list_component_versions2(arn: str, *, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `arn`
- **Params**: `arn` — path · `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `ListComponentVersionsResponse`
- **Returns (raw)**: `ApiResult[ListComponentVersionsResponse, ListComponentVersions2ErrorBody]`
- **Error**: `ListComponentVersions2ErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `AccessDeniedException` [403] · `ResourceNotFoundException` [404] · `ThrottlingException` [429] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListComponentVersionsResponse` | `amazon_iot_greengrass/models/list_component_versions_response.py` |
| `ListComponentVersions2ErrorBody` | `amazon_iot_greengrass/errors/list_component_versions2_error.py` |
| `ValidationException` | `amazon_iot_greengrass/models/validation_exception.py` |
| `AccessDeniedException` | `amazon_iot_greengrass/models/access_denied_exception.py` |
| `ResourceNotFoundException` | `amazon_iot_greengrass/models/resource_not_found_exception.py` |
| `ThrottlingException` | `amazon_iot_greengrass/models/throttling_exception.py` |
| `InternalServerException` | `amazon_iot_greengrass/models/internal_server_exception.py` |

### client.versions.list_connector_definition_versions

- **Route**: `GET /greengrass/definition/connectors/{ConnectorDefinitionId}/versions`
- **Auth**: `sigv4`
- **Signature**: `def list_connector_definition_versions(connector_definition_id: str, *, max_results: str | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `connector_definition_id`
- **Params**: `connector_definition_id` — path `ConnectorDefinitionId` · `max_results` — query `MaxResults` · `next_token` — query `NextToken`
- **Returns (parsed)**: `ListConnectorDefinitionVersionsResponse`
- **Returns (raw)**: `ApiResult[ListConnectorDefinitionVersionsResponse, ListConnectorDefinitionVersionsErrorBody]`
- **Error**: `ListConnectorDefinitionVersionsErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListConnectorDefinitionVersionsResponse` | `amazon_iot_greengrass/models/list_connector_definition_versions_response.py` |
| `ListConnectorDefinitionVersionsErrorBody` | `amazon_iot_greengrass/errors/list_connector_definition_versions_error.py` |
| `BadRequestException` | `amazon_iot_greengrass/models/bad_request_exception.py` |

### client.versions.list_core_definition_versions

- **Route**: `GET /greengrass/definition/cores/{CoreDefinitionId}/versions`
- **Auth**: `sigv4`
- **Signature**: `def list_core_definition_versions(core_definition_id: str, *, max_results: str | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `core_definition_id`
- **Params**: `core_definition_id` — path `CoreDefinitionId` · `max_results` — query `MaxResults` · `next_token` — query `NextToken`
- **Returns (parsed)**: `ListCoreDefinitionVersionsResponse`
- **Returns (raw)**: `ApiResult[ListCoreDefinitionVersionsResponse, ListCoreDefinitionVersionsErrorBody]`
- **Error**: `ListCoreDefinitionVersionsErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListCoreDefinitionVersionsResponse` | `amazon_iot_greengrass/models/list_core_definition_versions_response.py` |
| `ListCoreDefinitionVersionsErrorBody` | `amazon_iot_greengrass/errors/list_core_definition_versions_error.py` |
| `BadRequestException` | `amazon_iot_greengrass/models/bad_request_exception.py` |

### client.versions.list_device_definition_versions

- **Route**: `GET /greengrass/definition/devices/{DeviceDefinitionId}/versions`
- **Auth**: `sigv4`
- **Signature**: `def list_device_definition_versions(device_definition_id: str, *, max_results: str | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `device_definition_id`
- **Params**: `device_definition_id` — path `DeviceDefinitionId` · `max_results` — query `MaxResults` · `next_token` — query `NextToken`
- **Returns (parsed)**: `ListDeviceDefinitionVersionsResponse`
- **Returns (raw)**: `ApiResult[ListDeviceDefinitionVersionsResponse, ListDeviceDefinitionVersionsErrorBody]`
- **Error**: `ListDeviceDefinitionVersionsErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListDeviceDefinitionVersionsResponse` | `amazon_iot_greengrass/models/list_device_definition_versions_response.py` |
| `ListDeviceDefinitionVersionsErrorBody` | `amazon_iot_greengrass/errors/list_device_definition_versions_error.py` |
| `BadRequestException` | `amazon_iot_greengrass/models/bad_request_exception.py` |

### client.versions.list_function_definition_versions

- **Route**: `GET /greengrass/definition/functions/{FunctionDefinitionId}/versions`
- **Auth**: `sigv4`
- **Signature**: `def list_function_definition_versions(function_definition_id: str, *, max_results: str | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `function_definition_id`
- **Params**: `function_definition_id` — path `FunctionDefinitionId` · `max_results` — query `MaxResults` · `next_token` — query `NextToken`
- **Returns (parsed)**: `ListFunctionDefinitionVersionsResponse`
- **Returns (raw)**: `ApiResult[ListFunctionDefinitionVersionsResponse, ListFunctionDefinitionVersionsErrorBody]`
- **Error**: `ListFunctionDefinitionVersionsErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListFunctionDefinitionVersionsResponse` | `amazon_iot_greengrass/models/list_function_definition_versions_response.py` |
| `ListFunctionDefinitionVersionsErrorBody` | `amazon_iot_greengrass/errors/list_function_definition_versions_error.py` |
| `BadRequestException` | `amazon_iot_greengrass/models/bad_request_exception.py` |

### client.versions.list_group_versions

- **Route**: `GET /greengrass/groups/{GroupId}/versions`
- **Auth**: `sigv4`
- **Signature**: `def list_group_versions(group_id: str, *, max_results: str | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `group_id`
- **Params**: `group_id` — path `GroupId` · `max_results` — query `MaxResults` · `next_token` — query `NextToken`
- **Returns (parsed)**: `ListGroupVersionsResponse`
- **Returns (raw)**: `ApiResult[ListGroupVersionsResponse, ListGroupVersionsErrorBody]`
- **Error**: `ListGroupVersionsErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListGroupVersionsResponse` | `amazon_iot_greengrass/models/list_group_versions_response.py` |
| `ListGroupVersionsErrorBody` | `amazon_iot_greengrass/errors/list_group_versions_error.py` |
| `BadRequestException` | `amazon_iot_greengrass/models/bad_request_exception.py` |

### client.versions.list_logger_definition_versions

- **Route**: `GET /greengrass/definition/loggers/{LoggerDefinitionId}/versions`
- **Auth**: `sigv4`
- **Signature**: `def list_logger_definition_versions(logger_definition_id: str, *, max_results: str | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `logger_definition_id`
- **Params**: `logger_definition_id` — path `LoggerDefinitionId` · `max_results` — query `MaxResults` · `next_token` — query `NextToken`
- **Returns (parsed)**: `ListLoggerDefinitionVersionsResponse`
- **Returns (raw)**: `ApiResult[ListLoggerDefinitionVersionsResponse, ListLoggerDefinitionVersionsErrorBody]`
- **Error**: `ListLoggerDefinitionVersionsErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListLoggerDefinitionVersionsResponse` | `amazon_iot_greengrass/models/list_logger_definition_versions_response.py` |
| `ListLoggerDefinitionVersionsErrorBody` | `amazon_iot_greengrass/errors/list_logger_definition_versions_error.py` |
| `BadRequestException` | `amazon_iot_greengrass/models/bad_request_exception.py` |

### client.versions.list_resource_definition_versions

- **Route**: `GET /greengrass/definition/resources/{ResourceDefinitionId}/versions`
- **Auth**: `sigv4`
- **Signature**: `def list_resource_definition_versions(resource_definition_id: str, *, max_results: str | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `resource_definition_id`
- **Params**: `resource_definition_id` — path `ResourceDefinitionId` · `max_results` — query `MaxResults` · `next_token` — query `NextToken`
- **Returns (parsed)**: `ListResourceDefinitionVersionsResponse`
- **Returns (raw)**: `ApiResult[ListResourceDefinitionVersionsResponse, ListResourceDefinitionVersionsErrorBody]`
- **Error**: `ListResourceDefinitionVersionsErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListResourceDefinitionVersionsResponse` | `amazon_iot_greengrass/models/list_resource_definition_versions_response.py` |
| `ListResourceDefinitionVersionsErrorBody` | `amazon_iot_greengrass/errors/list_resource_definition_versions_error.py` |
| `BadRequestException` | `amazon_iot_greengrass/models/bad_request_exception.py` |

### client.versions.list_subscription_definition_versions

- **Route**: `GET /greengrass/definition/subscriptions/{SubscriptionDefinitionId}/versions`
- **Auth**: `sigv4`
- **Signature**: `def list_subscription_definition_versions(subscription_definition_id: str, *, max_results: str | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `subscription_definition_id`
- **Params**: `subscription_definition_id` — path `SubscriptionDefinitionId` · `max_results` — query `MaxResults` · `next_token` — query `NextToken`
- **Returns (parsed)**: `ListSubscriptionDefinitionVersionsResponse`
- **Returns (raw)**: `ApiResult[ListSubscriptionDefinitionVersionsResponse, ListSubscriptionDefinitionVersionsErrorBody]`
- **Error**: `ListSubscriptionDefinitionVersionsErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListSubscriptionDefinitionVersionsResponse` | `amazon_iot_greengrass/models/list_subscription_definition_versions_response.py` |
| `ListSubscriptionDefinitionVersionsErrorBody` | `amazon_iot_greengrass/errors/list_subscription_definition_versions_error.py` |
| `BadRequestException` | `amazon_iot_greengrass/models/bad_request_exception.py` |

