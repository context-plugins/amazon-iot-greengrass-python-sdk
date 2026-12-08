<!-- Generated file — do not edit; regenerated with the SDK. -->

# Operations — operations

Accessor: `client.operations` · Source: `amazon_iot_greengrass/apis/operations.py` · 7 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.operations.get_bulk_deployment_status

- **Route**: `GET /greengrass/bulk/deployments/{BulkDeploymentId}/status`
- **Auth**: `sigv4`
- **Signature**: `def get_bulk_deployment_status(bulk_deployment_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `bulk_deployment_id`
- **Params**: `bulk_deployment_id` — path `BulkDeploymentId`
- **Returns (parsed)**: `GetBulkDeploymentStatusResponse`
- **Returns (raw)**: `ApiResult[GetBulkDeploymentStatusResponse, GetBulkDeploymentStatusErrorBody]`
- **Error**: `GetBulkDeploymentStatusErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetBulkDeploymentStatusResponse` | `amazon_iot_greengrass/models/get_bulk_deployment_status_response.py` |
| `GetBulkDeploymentStatusErrorBody` | `amazon_iot_greengrass/errors/get_bulk_deployment_status_error.py` |
| `BadRequestException` | `amazon_iot_greengrass/models/bad_request_exception.py` |

### client.operations.get_deployment_status

- **Route**: `GET /greengrass/groups/{GroupId}/deployments/{DeploymentId}/status`
- **Auth**: `sigv4`
- **Signature**: `def get_deployment_status(deployment_id: str, group_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `deployment_id`, `group_id`
- **Params**: `deployment_id` — path `DeploymentId` · `group_id` — path `GroupId`
- **Returns (parsed)**: `GetDeploymentStatusResponse`
- **Returns (raw)**: `ApiResult[GetDeploymentStatusResponse, GetDeploymentStatusErrorBody]`
- **Error**: `GetDeploymentStatusErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetDeploymentStatusResponse` | `amazon_iot_greengrass/models/get_deployment_status_response.py` |
| `GetDeploymentStatusErrorBody` | `amazon_iot_greengrass/errors/get_deployment_status_error.py` |
| `BadRequestException` | `amazon_iot_greengrass/models/bad_request_exception.py` |

### client.operations.get_thing_runtime_configuration

- **Route**: `GET /greengrass/things/{ThingName}/runtimeconfig`
- **Auth**: `sigv4`
- **Signature**: `def get_thing_runtime_configuration(thing_name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `thing_name`
- **Params**: `thing_name` — path `ThingName`
- **Returns (parsed)**: `GetThingRuntimeConfigurationResponse`
- **Returns (raw)**: `ApiResult[GetThingRuntimeConfigurationResponse, GetThingRuntimeConfigurationErrorBody]`
- **Error**: `GetThingRuntimeConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetThingRuntimeConfigurationResponse` | `amazon_iot_greengrass/models/get_thing_runtime_configuration_response.py` |
| `GetThingRuntimeConfigurationErrorBody` | `amazon_iot_greengrass/errors/get_thing_runtime_configuration_error.py` |
| `BadRequestException` | `amazon_iot_greengrass/models/bad_request_exception.py` |
| `InternalServerErrorException` | `amazon_iot_greengrass/models/internal_server_error_exception.py` |

### client.operations.list_bulk_deployment_detailed_reports

- **Route**: `GET /greengrass/bulk/deployments/{BulkDeploymentId}/detailed-reports`
- **Auth**: `sigv4`
- **Signature**: `def list_bulk_deployment_detailed_reports(bulk_deployment_id: str, *, max_results: str | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `bulk_deployment_id`
- **Params**: `bulk_deployment_id` — path `BulkDeploymentId` · `max_results` — query `MaxResults` · `next_token` — query `NextToken`
- **Returns (parsed)**: `ListBulkDeploymentDetailedReportsResponse`
- **Returns (raw)**: `ApiResult[ListBulkDeploymentDetailedReportsResponse, ListBulkDeploymentDetailedReportsErrorBody]`
- **Error**: `ListBulkDeploymentDetailedReportsErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListBulkDeploymentDetailedReportsResponse` | `amazon_iot_greengrass/models/list_bulk_deployment_detailed_reports_response.py` |
| `ListBulkDeploymentDetailedReportsErrorBody` | `amazon_iot_greengrass/errors/list_bulk_deployment_detailed_reports_error.py` |
| `BadRequestException` | `amazon_iot_greengrass/models/bad_request_exception.py` |

### client.operations.reset_deployments

- **Route**: `POST /greengrass/groups/{GroupId}/deployments/$reset`
- **Auth**: `sigv4`
- **Signature**: `def reset_deployments(group_id: str, *, x_amzn_client_token: str | None = None, body: GreengrassGroupsDeploymentsResetRequest | GreengrassGroupsDeploymentsResetRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `group_id`
- **Params**: `group_id` — path `GroupId` · `x_amzn_client_token` — header `X-Amzn-Client-Token` · `body` — JSON body
- **Returns (parsed)**: `ResetDeploymentsResponse`
- **Returns (raw)**: `ApiResult[ResetDeploymentsResponse, ResetDeploymentsErrorBody]`
- **Error**: `ResetDeploymentsErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GreengrassGroupsDeploymentsResetRequest` | `amazon_iot_greengrass/models/greengrass_groups_deployments_reset_request.py` |
| `GreengrassGroupsDeploymentsResetRequestDict` | `amazon_iot_greengrass/models/greengrass_groups_deployments_reset_request.py` |
| `ResetDeploymentsResponse` | `amazon_iot_greengrass/models/reset_deployments_response.py` |
| `ResetDeploymentsErrorBody` | `amazon_iot_greengrass/errors/reset_deployments_error.py` |
| `BadRequestException` | `amazon_iot_greengrass/models/bad_request_exception.py` |

### client.operations.stop_bulk_deployment

- **Route**: `PUT /greengrass/bulk/deployments/{BulkDeploymentId}/$stop`
- **Auth**: `sigv4`
- **Signature**: `def stop_bulk_deployment(bulk_deployment_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `bulk_deployment_id`
- **Params**: `bulk_deployment_id` — path `BulkDeploymentId`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], StopBulkDeploymentErrorBody]`
- **Error**: `StopBulkDeploymentErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `StopBulkDeploymentErrorBody` | `amazon_iot_greengrass/errors/stop_bulk_deployment_error.py` |
| `BadRequestException` | `amazon_iot_greengrass/models/bad_request_exception.py` |

### client.operations.update_thing_runtime_configuration

- **Route**: `PUT /greengrass/things/{ThingName}/runtimeconfig`
- **Auth**: `sigv4`
- **Signature**: `def update_thing_runtime_configuration(thing_name: str, *, body: GreengrassThingsRuntimeconfigRequest | GreengrassThingsRuntimeconfigRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `thing_name`
- **Params**: `thing_name` — path `ThingName` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], UpdateThingRuntimeConfigurationErrorBody]`
- **Error**: `UpdateThingRuntimeConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GreengrassThingsRuntimeconfigRequest` | `amazon_iot_greengrass/models/greengrass_things_runtimeconfig_request.py` |
| `GreengrassThingsRuntimeconfigRequestDict` | `amazon_iot_greengrass/models/greengrass_things_runtimeconfig_request.py` |
| `UpdateThingRuntimeConfigurationErrorBody` | `amazon_iot_greengrass/errors/update_thing_runtime_configuration_error.py` |
| `BadRequestException` | `amazon_iot_greengrass/models/bad_request_exception.py` |
| `InternalServerErrorException` | `amazon_iot_greengrass/models/internal_server_error_exception.py` |

