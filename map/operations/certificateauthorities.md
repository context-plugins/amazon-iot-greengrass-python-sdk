<!-- Generated file — do not edit; regenerated with the SDK. -->

# Certificateauthorities — operations

Accessor: `client.certificateauthorities` · Source: `amazon_iot_greengrass/apis/certificateauthorities.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.certificateauthorities.create_group_certificate_authority

- **Route**: `POST /greengrass/groups/{GroupId}/certificateauthorities`
- **Auth**: `sigv4`
- **Signature**: `def create_group_certificate_authority(group_id: str, *, x_amzn_client_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `group_id`
- **Params**: `group_id` — path `GroupId` · `x_amzn_client_token` — header `X-Amzn-Client-Token`
- **Returns (parsed)**: `CreateGroupCertificateAuthorityResponse`
- **Returns (raw)**: `ApiResult[CreateGroupCertificateAuthorityResponse, CreateGroupCertificateAuthorityErrorBody]`
- **Error**: `CreateGroupCertificateAuthorityErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CreateGroupCertificateAuthorityResponse` | `amazon_iot_greengrass/models/create_group_certificate_authority_response.py` |
| `CreateGroupCertificateAuthorityErrorBody` | `amazon_iot_greengrass/errors/create_group_certificate_authority_error.py` |
| `BadRequestException` | `amazon_iot_greengrass/models/bad_request_exception.py` |
| `InternalServerErrorException` | `amazon_iot_greengrass/models/internal_server_error_exception.py` |

### client.certificateauthorities.get_group_certificate_authority

- **Route**: `GET /greengrass/groups/{GroupId}/certificateauthorities/{CertificateAuthorityId}`
- **Auth**: `sigv4`
- **Signature**: `def get_group_certificate_authority(certificate_authority_id: str, group_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `certificate_authority_id`, `group_id`
- **Params**: `certificate_authority_id` — path `CertificateAuthorityId` · `group_id` — path `GroupId`
- **Returns (parsed)**: `GetGroupCertificateAuthorityResponse`
- **Returns (raw)**: `ApiResult[GetGroupCertificateAuthorityResponse, GetGroupCertificateAuthorityErrorBody]`
- **Error**: `GetGroupCertificateAuthorityErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetGroupCertificateAuthorityResponse` | `amazon_iot_greengrass/models/get_group_certificate_authority_response.py` |
| `GetGroupCertificateAuthorityErrorBody` | `amazon_iot_greengrass/errors/get_group_certificate_authority_error.py` |
| `BadRequestException` | `amazon_iot_greengrass/models/bad_request_exception.py` |
| `InternalServerErrorException` | `amazon_iot_greengrass/models/internal_server_error_exception.py` |

### client.certificateauthorities.get_group_certificate_configuration

- **Route**: `GET /greengrass/groups/{GroupId}/certificateauthorities/configuration/expiry`
- **Auth**: `sigv4`
- **Signature**: `def get_group_certificate_configuration(group_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `group_id`
- **Params**: `group_id` — path `GroupId`
- **Returns (parsed)**: `GetGroupCertificateConfigurationResponse`
- **Returns (raw)**: `ApiResult[GetGroupCertificateConfigurationResponse, GetGroupCertificateConfigurationErrorBody]`
- **Error**: `GetGroupCertificateConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetGroupCertificateConfigurationResponse` | `amazon_iot_greengrass/models/get_group_certificate_configuration_response.py` |
| `GetGroupCertificateConfigurationErrorBody` | `amazon_iot_greengrass/errors/get_group_certificate_configuration_error.py` |
| `BadRequestException` | `amazon_iot_greengrass/models/bad_request_exception.py` |
| `InternalServerErrorException` | `amazon_iot_greengrass/models/internal_server_error_exception.py` |

### client.certificateauthorities.list_group_certificate_authorities

- **Route**: `GET /greengrass/groups/{GroupId}/certificateauthorities`
- **Auth**: `sigv4`
- **Signature**: `def list_group_certificate_authorities(group_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `group_id`
- **Params**: `group_id` — path `GroupId`
- **Returns (parsed)**: `ListGroupCertificateAuthoritiesResponse`
- **Returns (raw)**: `ApiResult[ListGroupCertificateAuthoritiesResponse, ListGroupCertificateAuthoritiesErrorBody]`
- **Error**: `ListGroupCertificateAuthoritiesErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListGroupCertificateAuthoritiesResponse` | `amazon_iot_greengrass/models/list_group_certificate_authorities_response.py` |
| `ListGroupCertificateAuthoritiesErrorBody` | `amazon_iot_greengrass/errors/list_group_certificate_authorities_error.py` |
| `BadRequestException` | `amazon_iot_greengrass/models/bad_request_exception.py` |
| `InternalServerErrorException` | `amazon_iot_greengrass/models/internal_server_error_exception.py` |

### client.certificateauthorities.update_group_certificate_configuration

- **Route**: `PUT /greengrass/groups/{GroupId}/certificateauthorities/configuration/expiry`
- **Auth**: `sigv4`
- **Signature**: `def update_group_certificate_configuration(group_id: str, *, body: GreengrassGroupsCertificateauthoritiesConfigurationExpiryRequest | GreengrassGroupsCertificateauthoritiesConfigurationExpiryRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `group_id`
- **Params**: `group_id` — path `GroupId` · `body` — JSON body
- **Returns (parsed)**: `UpdateGroupCertificateConfigurationResponse`
- **Returns (raw)**: `ApiResult[UpdateGroupCertificateConfigurationResponse, UpdateGroupCertificateConfigurationErrorBody]`
- **Error**: `UpdateGroupCertificateConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `BadRequestException` [400] · `InternalServerErrorException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GreengrassGroupsCertificateauthoritiesConfigurationExpiryRequest` | `amazon_iot_greengrass/models/greengrass_groups_certificateauthorities_configuration_expiry_request.py` |
| `GreengrassGroupsCertificateauthoritiesConfigurationExpiryRequestDict` | `amazon_iot_greengrass/models/greengrass_groups_certificateauthorities_configuration_expiry_request.py` |
| `UpdateGroupCertificateConfigurationResponse` | `amazon_iot_greengrass/models/update_group_certificate_configuration_response.py` |
| `UpdateGroupCertificateConfigurationErrorBody` | `amazon_iot_greengrass/errors/update_group_certificate_configuration_error.py` |
| `BadRequestException` | `amazon_iot_greengrass/models/bad_request_exception.py` |
| `InternalServerErrorException` | `amazon_iot_greengrass/models/internal_server_error_exception.py` |

