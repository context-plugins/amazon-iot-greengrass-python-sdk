<!-- Generated file — do not edit; regenerated with the SDK. -->

# Tags — operations

Accessor: `client.tags` · Source: `amazon_iot_greengrass/apis/tags.py` · 6 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.tags.list_tags_for_resource

- **Route**: `GET /tags/{resourceArn}`
- **Auth**: `sigv4`
- **Signature**: `def list_tags_for_resource(resource_arn: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `resource_arn`
- **Params**: `resource_arn` — path `resourceArn`
- **Returns (parsed)**: `ListTagsForResourceResponse`
- **Returns (raw)**: `ApiResult[ListTagsForResourceResponse, ListTagsForResourceErrorBody]`
- **Error**: `ListTagsForResourceErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ResourceNotFoundException` [404] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListTagsForResourceResponse` | `amazon_iot_greengrass/models/list_tags_for_resource_response.py` |
| `ListTagsForResourceErrorBody` | `amazon_iot_greengrass/errors/list_tags_for_resource_error.py` |
| `ValidationException` | `amazon_iot_greengrass/models/validation_exception.py` |
| `ResourceNotFoundException` | `amazon_iot_greengrass/models/resource_not_found_exception.py` |
| `InternalServerException` | `amazon_iot_greengrass/models/internal_server_exception.py` |

### client.tags.list_tags_for_resource1

- **Route**: `GET /tags/{ResourceArn}`
- **Auth**: `sigv4`
- **Signature**: `def list_tags_for_resource1(resource_arn: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `resource_arn`
- **Params**: `resource_arn` — path `ResourceArn`
- **Returns (parsed)**: `GreengrassListTagsForResourceResponse`
- **Returns (raw)**: `ApiResult[GreengrassListTagsForResourceResponse, ListTagsForResource1ErrorBody]`
- **Error**: `ListTagsForResource1ErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GreengrassListTagsForResourceResponse` | `amazon_iot_greengrass/models/greengrass_list_tags_for_resource_response.py` |
| `ListTagsForResource1ErrorBody` | `amazon_iot_greengrass/errors/list_tags_for_resource1_error.py` |
| `BadRequestException` | `amazon_iot_greengrass/models/bad_request_exception.py` |

### client.tags.tag_resource

- **Route**: `POST /tags/{resourceArn}`
- **Auth**: `sigv4`
- **Signature**: `def tag_resource(resource_arn: str, *, body: TagsRequest | TagsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `resource_arn`
- **Params**: `resource_arn` — path `resourceArn` · `body` — JSON body
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], TagResourceErrorBody]`
- **Error**: `TagResourceErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ResourceNotFoundException` [404] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TagsRequest` | `amazon_iot_greengrass/models/tags_request.py` |
| `TagsRequestDict` | `amazon_iot_greengrass/models/tags_request.py` |
| `TagResourceErrorBody` | `amazon_iot_greengrass/errors/tag_resource_error.py` |
| `ValidationException` | `amazon_iot_greengrass/models/validation_exception.py` |
| `ResourceNotFoundException` | `amazon_iot_greengrass/models/resource_not_found_exception.py` |
| `InternalServerException` | `amazon_iot_greengrass/models/internal_server_exception.py` |

### client.tags.tag_resource1

- **Route**: `POST /tags/{ResourceArn}`
- **Auth**: `sigv4`
- **Signature**: `def tag_resource1(resource_arn: str, *, body: GreengrassListTagsForResourceResponse | GreengrassListTagsForResourceResponseDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `resource_arn`
- **Params**: `resource_arn` — path `ResourceArn` · `body` — JSON body
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, TagResource1ErrorBody]`
- **Error**: `TagResource1ErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GreengrassListTagsForResourceResponse` | `amazon_iot_greengrass/models/greengrass_list_tags_for_resource_response.py` |
| `GreengrassListTagsForResourceResponseDict` | `amazon_iot_greengrass/models/greengrass_list_tags_for_resource_response.py` |
| `TagResource1ErrorBody` | `amazon_iot_greengrass/errors/tag_resource1_error.py` |
| `BadRequestException` | `amazon_iot_greengrass/models/bad_request_exception.py` |

### client.tags.untag_resource

- **Route**: `DELETE /tags/{resourceArn}`
- **Auth**: `sigv4`
- **Signature**: `def untag_resource(resource_arn: str, tag_keys: list[str], *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `resource_arn`, `tag_keys`
- **Params**: `resource_arn` — path `resourceArn` · `tag_keys` — query `tagKeys`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], UntagResourceErrorBody]`
- **Error**: `UntagResourceErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `ResourceNotFoundException` [404] · `InternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `UntagResourceErrorBody` | `amazon_iot_greengrass/errors/untag_resource_error.py` |
| `ValidationException` | `amazon_iot_greengrass/models/validation_exception.py` |
| `ResourceNotFoundException` | `amazon_iot_greengrass/models/resource_not_found_exception.py` |
| `InternalServerException` | `amazon_iot_greengrass/models/internal_server_exception.py` |

### client.tags.untag_resource1

- **Route**: `DELETE /tags/{ResourceArn}`
- **Auth**: `sigv4`
- **Signature**: `def untag_resource1(resource_arn: str, tag_keys: list[str], *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `resource_arn`, `tag_keys`
- **Params**: `resource_arn` — path `ResourceArn` · `tag_keys` — query `tagKeys`
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, UntagResource1ErrorBody]`
- **Error**: `UntagResource1ErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `UntagResource1ErrorBody` | `amazon_iot_greengrass/errors/untag_resource1_error.py` |
| `BadRequestException` | `amazon_iot_greengrass/models/bad_request_exception.py` |

