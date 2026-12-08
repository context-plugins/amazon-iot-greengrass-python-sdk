<!-- Generated file — do not edit; regenerated with the SDK. -->

# Role — operations

Accessor: `client.role` · Source: `amazon_iot_greengrass/apis/role.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.role.associate_role_to_group

- **Route**: `PUT /greengrass/groups/{GroupId}/role`
- **Auth**: `sigv4`
- **Signature**: `def associate_role_to_group(group_id: str, *, body: GreengrassGroupsRoleRequest | GreengrassGroupsRoleRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `group_id`
- **Params**: `group_id` — path `GroupId` · `body` — JSON body
- **Returns (parsed)**: `AssociateRoleToGroupResponse`
- **Returns (raw)**: `ApiResult[AssociateRoleToGroupResponse, AssociateRoleToGroupErrorBody]`
- **Error**: `AssociateRoleToGroupErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GreengrassGroupsRoleRequest` | `amazon_iot_greengrass/models/greengrass_groups_role_request.py` |
| `GreengrassGroupsRoleRequestDict` | `amazon_iot_greengrass/models/greengrass_groups_role_request.py` |
| `AssociateRoleToGroupResponse` | `amazon_iot_greengrass/models/associate_role_to_group_response.py` |
| `AssociateRoleToGroupErrorBody` | `amazon_iot_greengrass/errors/associate_role_to_group_error.py` |
| `BadRequestException` | `amazon_iot_greengrass/models/bad_request_exception.py` |
| `InternalServerErrorException` | `amazon_iot_greengrass/models/internal_server_error_exception.py` |

### client.role.disassociate_role_from_group

- **Route**: `DELETE /greengrass/groups/{GroupId}/role`
- **Auth**: `sigv4`
- **Signature**: `def disassociate_role_from_group(group_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `group_id`
- **Params**: `group_id` — path `GroupId`
- **Returns (parsed)**: `DisassociateRoleFromGroupResponse`
- **Returns (raw)**: `ApiResult[DisassociateRoleFromGroupResponse, DisassociateRoleFromGroupErrorBody]`
- **Error**: `DisassociateRoleFromGroupErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DisassociateRoleFromGroupResponse` | `amazon_iot_greengrass/models/disassociate_role_from_group_response.py` |
| `DisassociateRoleFromGroupErrorBody` | `amazon_iot_greengrass/errors/disassociate_role_from_group_error.py` |
| `BadRequestException` | `amazon_iot_greengrass/models/bad_request_exception.py` |
| `InternalServerErrorException` | `amazon_iot_greengrass/models/internal_server_error_exception.py` |

### client.role.get_associated_role

- **Route**: `GET /greengrass/groups/{GroupId}/role`
- **Auth**: `sigv4`
- **Signature**: `def get_associated_role(group_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `group_id`
- **Params**: `group_id` — path `GroupId`
- **Returns (parsed)**: `GetAssociatedRoleResponse`
- **Returns (raw)**: `ApiResult[GetAssociatedRoleResponse, GetAssociatedRoleErrorBody]`
- **Error**: `GetAssociatedRoleErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetAssociatedRoleResponse` | `amazon_iot_greengrass/models/get_associated_role_response.py` |
| `GetAssociatedRoleErrorBody` | `amazon_iot_greengrass/errors/get_associated_role_error.py` |
| `BadRequestException` | `amazon_iot_greengrass/models/bad_request_exception.py` |
| `InternalServerErrorException` | `amazon_iot_greengrass/models/internal_server_error_exception.py` |

