# Raw Reference

**Raw** endpoints, reached through `with_raw_response`, return `ApiResult[T, E]` and never raise for an API error. For the parsed endpoints, see [API Reference](api-reference.md).

> Source: [AmazonIotGreengrassClient](amazon_iot_greengrass/client.py)

## Certificateauthorities

> Source: [Certificateauthorities](amazon_iot_greengrass/apis/certificateauthorities.py)

<details>
<summary><code>def create_group_certificate_authority(group_id: str, *, x_amzn_client_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateGroupCertificateAuthorityResponse, CreateGroupCertificateAuthorityErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a CA for the group. If a CA already exists, it will rotate the existing CA.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.certificateauthorities.with_raw_response.create_group_certificate_authority("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateGroupCertificateAuthorityResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateGroupCertificateAuthorityErrorBody
```

**Async**

```python
result = await async_client.certificateauthorities.with_raw_response.create_group_certificate_authority(
    "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateGroupCertificateAuthorityResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateGroupCertificateAuthorityErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>group_id</code> | <code>str</code> | The ID of the Greengrass group. |
| <code>x_amzn_client_token</code> | <code>str \| None</code> | A client token used to correlate requests and responses.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_greengrass/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_greengrass/core/results.py)&#91;[CreateGroupCertificateAuthorityResponse](amazon_iot_greengrass/models/create_group_certificate_authority_response.py), [CreateGroupCertificateAuthorityErrorBody](amazon_iot_greengrass/errors/create_group_certificate_authority_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateGroupCertificateAuthorityResponse](amazon_iot_greengrass/models/create_group_certificate_authority_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateGroupCertificateAuthorityErrorBody](amazon_iot_greengrass/errors/create_group_certificate_authority_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_iot_greengrass/models/bad_request_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_iot_greengrass/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_iot_greengrass/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_group_certificate_authority(certificate_authority_id: str, group_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetGroupCertificateAuthorityResponse, GetGroupCertificateAuthorityErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retreives the CA associated with a group. Returns the public key of the CA.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.certificateauthorities.with_raw_response.get_group_certificate_authority(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetGroupCertificateAuthorityResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetGroupCertificateAuthorityErrorBody
```

**Async**

```python
result = await async_client.certificateauthorities.with_raw_response.get_group_certificate_authority(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetGroupCertificateAuthorityResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetGroupCertificateAuthorityErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>certificate_authority_id</code> | <code>str</code> | The ID of the certificate authority. |
| <code>group_id</code> | <code>str</code> | The ID of the Greengrass group. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_greengrass/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_greengrass/core/results.py)&#91;[GetGroupCertificateAuthorityResponse](amazon_iot_greengrass/models/get_group_certificate_authority_response.py), [GetGroupCertificateAuthorityErrorBody](amazon_iot_greengrass/errors/get_group_certificate_authority_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetGroupCertificateAuthorityResponse](amazon_iot_greengrass/models/get_group_certificate_authority_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetGroupCertificateAuthorityErrorBody](amazon_iot_greengrass/errors/get_group_certificate_authority_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_iot_greengrass/models/bad_request_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_iot_greengrass/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_iot_greengrass/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_group_certificate_configuration(group_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetGroupCertificateConfigurationResponse, GetGroupCertificateConfigurationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves the current configuration for the CA used by the group.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.certificateauthorities.with_raw_response.get_group_certificate_configuration("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetGroupCertificateConfigurationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetGroupCertificateConfigurationErrorBody
```

**Async**

```python
result = await async_client.certificateauthorities.with_raw_response.get_group_certificate_configuration(
    "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetGroupCertificateConfigurationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetGroupCertificateConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>group_id</code> | <code>str</code> | The ID of the Greengrass group. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_greengrass/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_greengrass/core/results.py)&#91;[GetGroupCertificateConfigurationResponse](amazon_iot_greengrass/models/get_group_certificate_configuration_response.py), [GetGroupCertificateConfigurationErrorBody](amazon_iot_greengrass/errors/get_group_certificate_configuration_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetGroupCertificateConfigurationResponse](amazon_iot_greengrass/models/get_group_certificate_configuration_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetGroupCertificateConfigurationErrorBody](amazon_iot_greengrass/errors/get_group_certificate_configuration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_iot_greengrass/models/bad_request_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_iot_greengrass/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_iot_greengrass/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_group_certificate_authorities(group_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListGroupCertificateAuthoritiesResponse, ListGroupCertificateAuthoritiesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves the current CAs for a group.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.certificateauthorities.with_raw_response.list_group_certificate_authorities("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListGroupCertificateAuthoritiesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListGroupCertificateAuthoritiesErrorBody
```

**Async**

```python
result = await async_client.certificateauthorities.with_raw_response.list_group_certificate_authorities(
    "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListGroupCertificateAuthoritiesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListGroupCertificateAuthoritiesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>group_id</code> | <code>str</code> | The ID of the Greengrass group. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_greengrass/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_greengrass/core/results.py)&#91;[ListGroupCertificateAuthoritiesResponse](amazon_iot_greengrass/models/list_group_certificate_authorities_response.py), [ListGroupCertificateAuthoritiesErrorBody](amazon_iot_greengrass/errors/list_group_certificate_authorities_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListGroupCertificateAuthoritiesResponse](amazon_iot_greengrass/models/list_group_certificate_authorities_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListGroupCertificateAuthoritiesErrorBody](amazon_iot_greengrass/errors/list_group_certificate_authorities_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_iot_greengrass/models/bad_request_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_iot_greengrass/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_iot_greengrass/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_group_certificate_configuration(group_id: str, *, body: GreengrassGroupsCertificateauthoritiesConfigurationExpiryRequest | GreengrassGroupsCertificateauthoritiesConfigurationExpiryRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[UpdateGroupCertificateConfigurationResponse, UpdateGroupCertificateConfigurationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the Certificate expiry time for a group.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.certificateauthorities.with_raw_response.update_group_certificate_configuration("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateGroupCertificateConfigurationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateGroupCertificateConfigurationErrorBody
```

**Async**

```python
result = await async_client.certificateauthorities.with_raw_response.update_group_certificate_configuration(
    "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateGroupCertificateConfigurationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateGroupCertificateConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>group_id</code> | <code>str</code> | The ID of the Greengrass group. |
| <code>body</code> | <code>[GreengrassGroupsCertificateauthoritiesConfigurationExpiryRequest](amazon_iot_greengrass/models/greengrass_groups_certificateauthorities_configuration_expiry_request.py) \| [GreengrassGroupsCertificateauthoritiesConfigurationExpiryRequestDict](amazon_iot_greengrass/models/greengrass_groups_certificateauthorities_configuration_expiry_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_greengrass/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_greengrass/core/results.py)&#91;[UpdateGroupCertificateConfigurationResponse](amazon_iot_greengrass/models/update_group_certificate_configuration_response.py), [UpdateGroupCertificateConfigurationErrorBody](amazon_iot_greengrass/errors/update_group_certificate_configuration_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[UpdateGroupCertificateConfigurationResponse](amazon_iot_greengrass/models/update_group_certificate_configuration_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdateGroupCertificateConfigurationErrorBody](amazon_iot_greengrass/errors/update_group_certificate_configuration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_iot_greengrass/models/bad_request_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_iot_greengrass/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_iot_greengrass/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Greengrass

> Source: [Greengrass](amazon_iot_greengrass/apis/greengrass.py)

<details>
<summary><code>def associate_service_role_to_account(*, body: GreengrassServiceroleRequest | GreengrassServiceroleRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[AssociateServiceRoleToAccountResponse, AssociateServiceRoleToAccountErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Associates a Greengrass service role with IoT Greengrass for your Amazon Web Services account in this Amazon Web Services Region. IoT Greengrass uses this role to verify the identity of client devices and manage core device connectivity information. The role must include the AWSGreengrassResourceAccessRolePolicy managed policy or a custom policy that defines equivalent permissions for the IoT Greengrass features that you use. For more information, see Greengrass service role in the IoT Greengrass Version 2 Developer Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.greengrass.with_raw_response.associate_service_role_to_account()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type AssociateServiceRoleToAccountResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AssociateServiceRoleToAccountErrorBody
```

**Async**

```python
result = await async_client.greengrass.with_raw_response.associate_service_role_to_account()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type AssociateServiceRoleToAccountResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AssociateServiceRoleToAccountErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[GreengrassServiceroleRequest](amazon_iot_greengrass/models/greengrass_servicerole_request.py) \| [GreengrassServiceroleRequestDict](amazon_iot_greengrass/models/greengrass_servicerole_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_greengrass/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_greengrass/core/results.py)&#91;[AssociateServiceRoleToAccountResponse](amazon_iot_greengrass/models/associate_service_role_to_account_response.py), [AssociateServiceRoleToAccountErrorBody](amazon_iot_greengrass/errors/associate_service_role_to_account_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[AssociateServiceRoleToAccountResponse](amazon_iot_greengrass/models/associate_service_role_to_account_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[AssociateServiceRoleToAccountErrorBody](amazon_iot_greengrass/errors/associate_service_role_to_account_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_iot_greengrass/models/validation_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_iot_greengrass/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_iot_greengrass/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def batch_associate_client_device_with_core_device(core_device_thing_name: str, *, body: GreengrassV2CoreDevicesAssociateClientDevicesRequest | GreengrassV2CoreDevicesAssociateClientDevicesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[BatchAssociateClientDeviceWithCoreDeviceResponse, BatchAssociateClientDeviceWithCoreDeviceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Associates a list of client devices with a core device. Use this API operation to specify which client devices can discover a core device through cloud discovery. With cloud discovery, client devices connect to IoT Greengrass to retrieve associated core devices' connectivity information and certificates. For more information, see Configure cloud discovery in the IoT Greengrass V2 Developer Guide. Client devices are local IoT devices that connect to and communicate with an IoT Greengrass core device over MQTT. You can connect client devices to a core device to sync MQTT messages and data to Amazon Web Services IoT Core and interact with client devices in Greengrass components. For more information, see Interact with local IoT devices in the IoT Greengrass V2 Developer Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.greengrass.with_raw_response.batch_associate_client_device_with_core_device("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type BatchAssociateClientDeviceWithCoreDeviceResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BatchAssociateClientDeviceWithCoreDeviceErrorBody
```

**Async**

```python
result = await async_client.greengrass.with_raw_response.batch_associate_client_device_with_core_device(
    "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type BatchAssociateClientDeviceWithCoreDeviceResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BatchAssociateClientDeviceWithCoreDeviceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>core_device_thing_name</code> | <code>str</code> | The name of the core device. This is also the name of the IoT thing. |
| <code>body</code> | <code>[GreengrassV2CoreDevicesAssociateClientDevicesRequest](amazon_iot_greengrass/models/greengrass_v2_core_devices_associate_client_devices_request.py) \| [GreengrassV2CoreDevicesAssociateClientDevicesRequestDict](amazon_iot_greengrass/models/greengrass_v2_core_devices_associate_client_devices_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_greengrass/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_greengrass/core/results.py)&#91;[BatchAssociateClientDeviceWithCoreDeviceResponse](amazon_iot_greengrass/models/batch_associate_client_device_with_core_device_response.py), [BatchAssociateClientDeviceWithCoreDeviceErrorBody](amazon_iot_greengrass/errors/batch_associate_client_device_with_core_device_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[BatchAssociateClientDeviceWithCoreDeviceResponse](amazon_iot_greengrass/models/batch_associate_client_device_with_core_device_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[BatchAssociateClientDeviceWithCoreDeviceErrorBody](amazon_iot_greengrass/errors/batch_associate_client_device_with_core_device_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_iot_greengrass/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_iot_greengrass/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_iot_greengrass/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_iot_greengrass/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_iot_greengrass/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_iot_greengrass/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def batch_disassociate_client_device_from_core_device(core_device_thing_name: str, *, body: GreengrassV2CoreDevicesDisassociateClientDevicesRequest | GreengrassV2CoreDevicesDisassociateClientDevicesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[BatchDisassociateClientDeviceFromCoreDeviceResponse, BatchDisassociateClientDeviceFromCoreDeviceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Disassociates a list of client devices from a core device. After you disassociate a client device from a core device, the client device won't be able to use cloud discovery to retrieve the core device's connectivity information and certificates.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.greengrass.with_raw_response.batch_disassociate_client_device_from_core_device("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type BatchDisassociateClientDeviceFromCoreDeviceResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BatchDisassociateClientDeviceFromCoreDeviceErrorBody
```

**Async**

```python
result = await async_client.greengrass.with_raw_response.batch_disassociate_client_device_from_core_device(
    "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type BatchDisassociateClientDeviceFromCoreDeviceResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BatchDisassociateClientDeviceFromCoreDeviceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>core_device_thing_name</code> | <code>str</code> | The name of the core device. This is also the name of the IoT thing. |
| <code>body</code> | <code>[GreengrassV2CoreDevicesDisassociateClientDevicesRequest](amazon_iot_greengrass/models/greengrass_v2_core_devices_disassociate_client_devices_request.py) \| [GreengrassV2CoreDevicesDisassociateClientDevicesRequestDict](amazon_iot_greengrass/models/greengrass_v2_core_devices_disassociate_client_devices_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_greengrass/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_greengrass/core/results.py)&#91;[BatchDisassociateClientDeviceFromCoreDeviceResponse](amazon_iot_greengrass/models/batch_disassociate_client_device_from_core_device_response.py), [BatchDisassociateClientDeviceFromCoreDeviceErrorBody](amazon_iot_greengrass/errors/batch_disassociate_client_device_from_core_device_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[BatchDisassociateClientDeviceFromCoreDeviceResponse](amazon_iot_greengrass/models/batch_disassociate_client_device_from_core_device_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[BatchDisassociateClientDeviceFromCoreDeviceErrorBody](amazon_iot_greengrass/errors/batch_disassociate_client_device_from_core_device_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_iot_greengrass/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_iot_greengrass/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_iot_greengrass/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_iot_greengrass/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_iot_greengrass/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_iot_greengrass/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def cancel_deployment(deployment_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CancelDeploymentResponse, CancelDeploymentErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Cancels a deployment. This operation cancels the deployment for devices that haven't yet received it. If a device already received the deployment, this operation doesn't change anything for that device.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.greengrass.with_raw_response.cancel_deployment("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CancelDeploymentResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CancelDeploymentErrorBody
```

**Async**

```python
result = await async_client.greengrass.with_raw_response.cancel_deployment("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CancelDeploymentResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CancelDeploymentErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>deployment_id</code> | <code>str</code> | The ID of the deployment. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_greengrass/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_greengrass/core/results.py)&#91;[CancelDeploymentResponse](amazon_iot_greengrass/models/cancel_deployment_response.py), [CancelDeploymentErrorBody](amazon_iot_greengrass/errors/cancel_deployment_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CancelDeploymentResponse](amazon_iot_greengrass/models/cancel_deployment_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CancelDeploymentErrorBody](amazon_iot_greengrass/errors/cancel_deployment_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_iot_greengrass/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_iot_greengrass/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_iot_greengrass/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_iot_greengrass/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_iot_greengrass/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_iot_greengrass/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_iot_greengrass/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_component_version(*, body: GreengrassV2CreateComponentVersionRequest | GreengrassV2CreateComponentVersionRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateComponentVersionResponse, CreateComponentVersionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a component. Components are software that run on Greengrass core devices. After you develop and test a component on your core device, you can use this operation to upload your component to IoT Greengrass. Then, you can deploy the component to other core devices. You can use this operation to do the following: Create components from recipes Create a component from a recipe, which is a file that defines the component's metadata, parameters, dependencies, lifecycle, artifacts, and platform capability. For more information, see IoT Greengrass component recipe reference in the IoT Greengrass V2 Developer Guide. To create a component from a recipe, specify inlineRecipe when you call this operation. Create components from Lambda functions Create a component from an Lambda function that runs on IoT Greengrass. This creates a recipe and artifacts from the Lambda function's deployment package. You can use this operation to migrate Lambda functions from IoT Greengrass V1 to IoT Greengrass V2. This function accepts Lambda functions in all supported versions of Python, Node.js, and Java runtimes. IoT Greengrass doesn't apply any additional restrictions on deprecated Lambda runtime versi

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.greengrass.with_raw_response.create_component_version()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateComponentVersionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateComponentVersionErrorBody
```

**Async**

```python
result = await async_client.greengrass.with_raw_response.create_component_version()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateComponentVersionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateComponentVersionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[GreengrassV2CreateComponentVersionRequest](amazon_iot_greengrass/models/greengrass_v2_create_component_version_request.py) \| [GreengrassV2CreateComponentVersionRequestDict](amazon_iot_greengrass/models/greengrass_v2_create_component_version_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_greengrass/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_greengrass/core/results.py)&#91;[CreateComponentVersionResponse](amazon_iot_greengrass/models/create_component_version_response.py), [CreateComponentVersionErrorBody](amazon_iot_greengrass/errors/create_component_version_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateComponentVersionResponse](amazon_iot_greengrass/models/create_component_version_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateComponentVersionErrorBody](amazon_iot_greengrass/errors/create_component_version_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RequestAlreadyInProgressException](amazon_iot_greengrass/models/request_already_in_progress_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_iot_greengrass/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_iot_greengrass/models/access_denied_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_iot_greengrass/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_iot_greengrass/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_iot_greengrass/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_iot_greengrass/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_connector_definition(*, x_amzn_client_token: str | None = None, body: GreengrassDefinitionConnectorsRequest | GreengrassDefinitionConnectorsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateConnectorDefinitionResponse, CreateConnectorDefinitionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a connector definition. You may provide the initial version of the connector definition now or use ''CreateConnectorDefinitionVersion'' at a later time.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.greengrass.with_raw_response.create_connector_definition()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateConnectorDefinitionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateConnectorDefinitionErrorBody
```

**Async**

```python
result = await async_client.greengrass.with_raw_response.create_connector_definition()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateConnectorDefinitionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateConnectorDefinitionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amzn_client_token</code> | <code>str \| None</code> | A client token used to correlate requests and responses.<br>**Default**: <code>None</code> |
| <code>body</code> | <code>[GreengrassDefinitionConnectorsRequest](amazon_iot_greengrass/models/greengrass_definition_connectors_request.py) \| [GreengrassDefinitionConnectorsRequestDict](amazon_iot_greengrass/models/greengrass_definition_connectors_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_greengrass/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_greengrass/core/results.py)&#91;[CreateConnectorDefinitionResponse](amazon_iot_greengrass/models/create_connector_definition_response.py), [CreateConnectorDefinitionErrorBody](amazon_iot_greengrass/errors/create_connector_definition_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateConnectorDefinitionResponse](amazon_iot_greengrass/models/create_connector_definition_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateConnectorDefinitionErrorBody](amazon_iot_greengrass/errors/create_connector_definition_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_iot_greengrass/models/bad_request_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_iot_greengrass/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_core_definition(*, x_amzn_client_token: str | None = None, body: GreengrassDefinitionCoresRequest | GreengrassDefinitionCoresRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateCoreDefinitionResponse, CreateCoreDefinitionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a core definition. You may provide the initial version of the core definition now or use ''CreateCoreDefinitionVersion'' at a later time. Greengrass groups must each contain exactly one Greengrass core.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.greengrass.with_raw_response.create_core_definition()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateCoreDefinitionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateCoreDefinitionErrorBody
```

**Async**

```python
result = await async_client.greengrass.with_raw_response.create_core_definition()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateCoreDefinitionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateCoreDefinitionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amzn_client_token</code> | <code>str \| None</code> | A client token used to correlate requests and responses.<br>**Default**: <code>None</code> |
| <code>body</code> | <code>[GreengrassDefinitionCoresRequest](amazon_iot_greengrass/models/greengrass_definition_cores_request.py) \| [GreengrassDefinitionCoresRequestDict](amazon_iot_greengrass/models/greengrass_definition_cores_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_greengrass/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_greengrass/core/results.py)&#91;[CreateCoreDefinitionResponse](amazon_iot_greengrass/models/create_core_definition_response.py), [CreateCoreDefinitionErrorBody](amazon_iot_greengrass/errors/create_core_definition_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateCoreDefinitionResponse](amazon_iot_greengrass/models/create_core_definition_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateCoreDefinitionErrorBody](amazon_iot_greengrass/errors/create_core_definition_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_iot_greengrass/models/bad_request_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_iot_greengrass/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_deployment(*, body: GreengrassV2DeploymentsRequest | GreengrassV2DeploymentsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateDeploymentResponse, CreateDeploymentErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a continuous deployment for a target, which is a Greengrass core device or group of core devices. When you add a new core device to a group of core devices that has a deployment, IoT Greengrass deploys that group's deployment to the new device. You can define one deployment for each target. When you create a new deployment for a target that has an existing deployment, you replace the previous deployment. IoT Greengrass applies the new deployment to the target devices. Every deployment has a revision number that indicates how many deployment revisions you define for a target. Use this operation to create a new revision of an existing deployment. For more information, see the Create deployments in the IoT Greengrass V2 Developer Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.greengrass.with_raw_response.create_deployment()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateDeploymentResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateDeploymentErrorBody
```

**Async**

```python
result = await async_client.greengrass.with_raw_response.create_deployment()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateDeploymentResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateDeploymentErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[GreengrassV2DeploymentsRequest](amazon_iot_greengrass/models/greengrass_v2_deployments_request.py) \| [GreengrassV2DeploymentsRequestDict](amazon_iot_greengrass/models/greengrass_v2_deployments_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_greengrass/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_greengrass/core/results.py)&#91;[CreateDeploymentResponse](amazon_iot_greengrass/models/create_deployment_response.py), [CreateDeploymentErrorBody](amazon_iot_greengrass/errors/create_deployment_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateDeploymentResponse](amazon_iot_greengrass/models/create_deployment_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateDeploymentErrorBody](amazon_iot_greengrass/errors/create_deployment_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RequestAlreadyInProgressException](amazon_iot_greengrass/models/request_already_in_progress_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_iot_greengrass/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_iot_greengrass/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_iot_greengrass/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_iot_greengrass/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_iot_greengrass/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_iot_greengrass/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_device_definition(*, x_amzn_client_token: str | None = None, body: GreengrassDefinitionDevicesRequest | GreengrassDefinitionDevicesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateDeviceDefinitionResponse, CreateDeviceDefinitionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a device definition. You may provide the initial version of the device definition now or use ''CreateDeviceDefinitionVersion'' at a later time.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.greengrass.with_raw_response.create_device_definition()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateDeviceDefinitionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateDeviceDefinitionErrorBody
```

**Async**

```python
result = await async_client.greengrass.with_raw_response.create_device_definition()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateDeviceDefinitionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateDeviceDefinitionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amzn_client_token</code> | <code>str \| None</code> | A client token used to correlate requests and responses.<br>**Default**: <code>None</code> |
| <code>body</code> | <code>[GreengrassDefinitionDevicesRequest](amazon_iot_greengrass/models/greengrass_definition_devices_request.py) \| [GreengrassDefinitionDevicesRequestDict](amazon_iot_greengrass/models/greengrass_definition_devices_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_greengrass/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_greengrass/core/results.py)&#91;[CreateDeviceDefinitionResponse](amazon_iot_greengrass/models/create_device_definition_response.py), [CreateDeviceDefinitionErrorBody](amazon_iot_greengrass/errors/create_device_definition_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateDeviceDefinitionResponse](amazon_iot_greengrass/models/create_device_definition_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateDeviceDefinitionErrorBody](amazon_iot_greengrass/errors/create_device_definition_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_iot_greengrass/models/bad_request_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_iot_greengrass/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_function_definition(*, x_amzn_client_token: str | None = None, body: GreengrassDefinitionFunctionsRequest | GreengrassDefinitionFunctionsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateFunctionDefinitionResponse, CreateFunctionDefinitionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a Lambda function definition which contains a list of Lambda functions and their configurations to be used in a group. You can create an initial version of the definition by providing a list of Lambda functions and their configurations now, or use ''CreateFunctionDefinitionVersion'' later.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.greengrass.with_raw_response.create_function_definition()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateFunctionDefinitionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateFunctionDefinitionErrorBody
```

**Async**

```python
result = await async_client.greengrass.with_raw_response.create_function_definition()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateFunctionDefinitionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateFunctionDefinitionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amzn_client_token</code> | <code>str \| None</code> | A client token used to correlate requests and responses.<br>**Default**: <code>None</code> |
| <code>body</code> | <code>[GreengrassDefinitionFunctionsRequest](amazon_iot_greengrass/models/greengrass_definition_functions_request.py) \| [GreengrassDefinitionFunctionsRequestDict](amazon_iot_greengrass/models/greengrass_definition_functions_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_greengrass/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_greengrass/core/results.py)&#91;[CreateFunctionDefinitionResponse](amazon_iot_greengrass/models/create_function_definition_response.py), [CreateFunctionDefinitionErrorBody](amazon_iot_greengrass/errors/create_function_definition_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateFunctionDefinitionResponse](amazon_iot_greengrass/models/create_function_definition_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateFunctionDefinitionErrorBody](amazon_iot_greengrass/errors/create_function_definition_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_iot_greengrass/models/bad_request_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_iot_greengrass/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_group(*, x_amzn_client_token: str | None = None, body: GreengrassGroupsRequest | GreengrassGroupsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateGroupResponse, CreateGroupErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a group. You may provide the initial version of the group or use ''CreateGroupVersion'' at a later time. Tip: You can use the ''gg_group_setup'' package (https://github.com/awslabs/aws-greengrass-group-setup) as a library or command-line application to create and deploy Greengrass groups.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.greengrass.with_raw_response.create_group()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateGroupResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateGroupErrorBody
```

**Async**

```python
result = await async_client.greengrass.with_raw_response.create_group()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateGroupResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateGroupErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amzn_client_token</code> | <code>str \| None</code> | A client token used to correlate requests and responses.<br>**Default**: <code>None</code> |
| <code>body</code> | <code>[GreengrassGroupsRequest](amazon_iot_greengrass/models/greengrass_groups_request.py) \| [GreengrassGroupsRequestDict](amazon_iot_greengrass/models/greengrass_groups_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_greengrass/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_greengrass/core/results.py)&#91;[CreateGroupResponse](amazon_iot_greengrass/models/create_group_response.py), [CreateGroupErrorBody](amazon_iot_greengrass/errors/create_group_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateGroupResponse](amazon_iot_greengrass/models/create_group_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateGroupErrorBody](amazon_iot_greengrass/errors/create_group_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_iot_greengrass/models/bad_request_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_iot_greengrass/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_logger_definition(*, x_amzn_client_token: str | None = None, body: GreengrassDefinitionLoggersRequest | GreengrassDefinitionLoggersRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateLoggerDefinitionResponse, CreateLoggerDefinitionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a logger definition. You may provide the initial version of the logger definition now or use ''CreateLoggerDefinitionVersion'' at a later time.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.greengrass.with_raw_response.create_logger_definition()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateLoggerDefinitionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateLoggerDefinitionErrorBody
```

**Async**

```python
result = await async_client.greengrass.with_raw_response.create_logger_definition()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateLoggerDefinitionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateLoggerDefinitionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amzn_client_token</code> | <code>str \| None</code> | A client token used to correlate requests and responses.<br>**Default**: <code>None</code> |
| <code>body</code> | <code>[GreengrassDefinitionLoggersRequest](amazon_iot_greengrass/models/greengrass_definition_loggers_request.py) \| [GreengrassDefinitionLoggersRequestDict](amazon_iot_greengrass/models/greengrass_definition_loggers_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_greengrass/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_greengrass/core/results.py)&#91;[CreateLoggerDefinitionResponse](amazon_iot_greengrass/models/create_logger_definition_response.py), [CreateLoggerDefinitionErrorBody](amazon_iot_greengrass/errors/create_logger_definition_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateLoggerDefinitionResponse](amazon_iot_greengrass/models/create_logger_definition_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateLoggerDefinitionErrorBody](amazon_iot_greengrass/errors/create_logger_definition_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_iot_greengrass/models/bad_request_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_iot_greengrass/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_resource_definition(*, x_amzn_client_token: str | None = None, body: GreengrassDefinitionResourcesRequest | GreengrassDefinitionResourcesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateResourceDefinitionResponse, CreateResourceDefinitionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a resource definition which contains a list of resources to be used in a group. You can create an initial version of the definition by providing a list of resources now, or use ''CreateResourceDefinitionVersion'' later.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.greengrass.with_raw_response.create_resource_definition()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateResourceDefinitionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateResourceDefinitionErrorBody
```

**Async**

```python
result = await async_client.greengrass.with_raw_response.create_resource_definition()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateResourceDefinitionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateResourceDefinitionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amzn_client_token</code> | <code>str \| None</code> | A client token used to correlate requests and responses.<br>**Default**: <code>None</code> |
| <code>body</code> | <code>[GreengrassDefinitionResourcesRequest](amazon_iot_greengrass/models/greengrass_definition_resources_request.py) \| [GreengrassDefinitionResourcesRequestDict](amazon_iot_greengrass/models/greengrass_definition_resources_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_greengrass/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_greengrass/core/results.py)&#91;[CreateResourceDefinitionResponse](amazon_iot_greengrass/models/create_resource_definition_response.py), [CreateResourceDefinitionErrorBody](amazon_iot_greengrass/errors/create_resource_definition_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateResourceDefinitionResponse](amazon_iot_greengrass/models/create_resource_definition_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateResourceDefinitionErrorBody](amazon_iot_greengrass/errors/create_resource_definition_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_iot_greengrass/models/bad_request_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_iot_greengrass/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_software_update_job(*, x_amzn_client_token: str | None = None, body: GreengrassUpdatesRequest | GreengrassUpdatesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateSoftwareUpdateJobResponse, CreateSoftwareUpdateJobErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a software update for a core or group of cores (specified as an IoT thing group.) Use this to update the OTA Agent as well as the Greengrass core software. It makes use of the IoT Jobs feature which provides additional commands to manage a Greengrass core software update job.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.greengrass.with_raw_response.create_software_update_job()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateSoftwareUpdateJobResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateSoftwareUpdateJobErrorBody
```

**Async**

```python
result = await async_client.greengrass.with_raw_response.create_software_update_job()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateSoftwareUpdateJobResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateSoftwareUpdateJobErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amzn_client_token</code> | <code>str \| None</code> | A client token used to correlate requests and responses.<br>**Default**: <code>None</code> |
| <code>body</code> | <code>[GreengrassUpdatesRequest](amazon_iot_greengrass/models/greengrass_updates_request.py) \| [GreengrassUpdatesRequestDict](amazon_iot_greengrass/models/greengrass_updates_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_greengrass/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_greengrass/core/results.py)&#91;[CreateSoftwareUpdateJobResponse](amazon_iot_greengrass/models/create_software_update_job_response.py), [CreateSoftwareUpdateJobErrorBody](amazon_iot_greengrass/errors/create_software_update_job_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateSoftwareUpdateJobResponse](amazon_iot_greengrass/models/create_software_update_job_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateSoftwareUpdateJobErrorBody](amazon_iot_greengrass/errors/create_software_update_job_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_iot_greengrass/models/bad_request_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_iot_greengrass/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_iot_greengrass/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_subscription_definition(*, x_amzn_client_token: str | None = None, body: GreengrassDefinitionSubscriptionsRequest | GreengrassDefinitionSubscriptionsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateSubscriptionDefinitionResponse, CreateSubscriptionDefinitionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a subscription definition. You may provide the initial version of the subscription definition now or use ''CreateSubscriptionDefinitionVersion'' at a later time.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.greengrass.with_raw_response.create_subscription_definition()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateSubscriptionDefinitionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateSubscriptionDefinitionErrorBody
```

**Async**

```python
result = await async_client.greengrass.with_raw_response.create_subscription_definition()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateSubscriptionDefinitionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateSubscriptionDefinitionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amzn_client_token</code> | <code>str \| None</code> | A client token used to correlate requests and responses.<br>**Default**: <code>None</code> |
| <code>body</code> | <code>[GreengrassDefinitionSubscriptionsRequest](amazon_iot_greengrass/models/greengrass_definition_subscriptions_request.py) \| [GreengrassDefinitionSubscriptionsRequestDict](amazon_iot_greengrass/models/greengrass_definition_subscriptions_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_greengrass/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_greengrass/core/results.py)&#91;[CreateSubscriptionDefinitionResponse](amazon_iot_greengrass/models/create_subscription_definition_response.py), [CreateSubscriptionDefinitionErrorBody](amazon_iot_greengrass/errors/create_subscription_definition_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateSubscriptionDefinitionResponse](amazon_iot_greengrass/models/create_subscription_definition_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateSubscriptionDefinitionErrorBody](amazon_iot_greengrass/errors/create_subscription_definition_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_iot_greengrass/models/bad_request_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_iot_greengrass/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_component(arn: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[str, DeleteComponentErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a version of a component from IoT Greengrass. This operation deletes the component's recipe and artifacts. As a result, deployments that refer to this component version will fail. If you have deployments that use this component version, you can remove the component from the deployment or update the deployment to use a valid version.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.greengrass.with_raw_response.delete_component("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteComponentErrorBody
```

**Async**

```python
result = await async_client.greengrass.with_raw_response.delete_component("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteComponentErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>arn</code> | <code>str</code> | The ARN of the component version. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_greengrass/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_greengrass/core/results.py)&#91;str, [DeleteComponentErrorBody](amazon_iot_greengrass/errors/delete_component_error.py)&#93;</code>

**On `Success`**: `payload` is <code>str</code> -- Success

**On `Failure`**: `error` is <code>[DeleteComponentErrorBody](amazon_iot_greengrass/errors/delete_component_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_iot_greengrass/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_iot_greengrass/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_iot_greengrass/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_iot_greengrass/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_iot_greengrass/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_iot_greengrass/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_iot_greengrass/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_connector_definition(connector_definition_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], DeleteConnectorDefinitionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a connector definition.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.greengrass.with_raw_response.delete_connector_definition("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteConnectorDefinitionErrorBody
```

**Async**

```python
result = await async_client.greengrass.with_raw_response.delete_connector_definition("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteConnectorDefinitionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>connector_definition_id</code> | <code>str</code> | The ID of the connector definition. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_greengrass/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_greengrass/core/results.py)&#91;dict&#91;str, Any&#93;, [DeleteConnectorDefinitionErrorBody](amazon_iot_greengrass/errors/delete_connector_definition_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[DeleteConnectorDefinitionErrorBody](amazon_iot_greengrass/errors/delete_connector_definition_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_iot_greengrass/models/bad_request_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_iot_greengrass/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_core_definition(core_definition_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], DeleteCoreDefinitionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a core definition.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.greengrass.with_raw_response.delete_core_definition("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteCoreDefinitionErrorBody
```

**Async**

```python
result = await async_client.greengrass.with_raw_response.delete_core_definition("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteCoreDefinitionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>core_definition_id</code> | <code>str</code> | The ID of the core definition. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_greengrass/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_greengrass/core/results.py)&#91;dict&#91;str, Any&#93;, [DeleteCoreDefinitionErrorBody](amazon_iot_greengrass/errors/delete_core_definition_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[DeleteCoreDefinitionErrorBody](amazon_iot_greengrass/errors/delete_core_definition_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_iot_greengrass/models/bad_request_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_iot_greengrass/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_core_device(core_device_thing_name: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[str, DeleteCoreDeviceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a Greengrass core device, which is an IoT thing. This operation removes the core device from the list of core devices. This operation doesn't delete the IoT thing. For more information about how to delete the IoT thing, see DeleteThing in the IoT API Reference.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.greengrass.with_raw_response.delete_core_device("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteCoreDeviceErrorBody
```

**Async**

```python
result = await async_client.greengrass.with_raw_response.delete_core_device("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteCoreDeviceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>core_device_thing_name</code> | <code>str</code> | The name of the core device. This is also the name of the IoT thing. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_greengrass/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_greengrass/core/results.py)&#91;str, [DeleteCoreDeviceErrorBody](amazon_iot_greengrass/errors/delete_core_device_error.py)&#93;</code>

**On `Success`**: `payload` is <code>str</code> -- Success

**On `Failure`**: `error` is <code>[DeleteCoreDeviceErrorBody](amazon_iot_greengrass/errors/delete_core_device_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_iot_greengrass/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_iot_greengrass/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_iot_greengrass/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_iot_greengrass/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_iot_greengrass/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_iot_greengrass/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_iot_greengrass/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_deployment(deployment_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[str, DeleteDeploymentErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a deployment. To delete an active deployment, you must first cancel it. For more information, see CancelDeployment. Deleting a deployment doesn't affect core devices that run that deployment, because core devices store the deployment's configuration on the device. Additionally, core devices can roll back to a previous deployment that has been deleted.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.greengrass.with_raw_response.delete_deployment("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteDeploymentErrorBody
```

**Async**

```python
result = await async_client.greengrass.with_raw_response.delete_deployment("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteDeploymentErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>deployment_id</code> | <code>str</code> | The ID of the deployment. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_greengrass/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_greengrass/core/results.py)&#91;str, [DeleteDeploymentErrorBody](amazon_iot_greengrass/errors/delete_deployment_error.py)&#93;</code>

**On `Success`**: `payload` is <code>str</code> -- Success

**On `Failure`**: `error` is <code>[DeleteDeploymentErrorBody](amazon_iot_greengrass/errors/delete_deployment_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_iot_greengrass/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_iot_greengrass/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_iot_greengrass/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_iot_greengrass/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_iot_greengrass/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_iot_greengrass/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_iot_greengrass/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_device_definition(device_definition_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], DeleteDeviceDefinitionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a device definition.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.greengrass.with_raw_response.delete_device_definition("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteDeviceDefinitionErrorBody
```

**Async**

```python
result = await async_client.greengrass.with_raw_response.delete_device_definition("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteDeviceDefinitionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>device_definition_id</code> | <code>str</code> | The ID of the device definition. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_greengrass/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_greengrass/core/results.py)&#91;dict&#91;str, Any&#93;, [DeleteDeviceDefinitionErrorBody](amazon_iot_greengrass/errors/delete_device_definition_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[DeleteDeviceDefinitionErrorBody](amazon_iot_greengrass/errors/delete_device_definition_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_iot_greengrass/models/bad_request_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_iot_greengrass/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_function_definition(function_definition_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], DeleteFunctionDefinitionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a Lambda function definition.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.greengrass.with_raw_response.delete_function_definition("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteFunctionDefinitionErrorBody
```

**Async**

```python
result = await async_client.greengrass.with_raw_response.delete_function_definition("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteFunctionDefinitionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>function_definition_id</code> | <code>str</code> | The ID of the Lambda function definition. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_greengrass/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_greengrass/core/results.py)&#91;dict&#91;str, Any&#93;, [DeleteFunctionDefinitionErrorBody](amazon_iot_greengrass/errors/delete_function_definition_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[DeleteFunctionDefinitionErrorBody](amazon_iot_greengrass/errors/delete_function_definition_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_iot_greengrass/models/bad_request_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_iot_greengrass/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_group(group_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], DeleteGroupErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a group.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.greengrass.with_raw_response.delete_group("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteGroupErrorBody
```

**Async**

```python
result = await async_client.greengrass.with_raw_response.delete_group("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteGroupErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>group_id</code> | <code>str</code> | The ID of the Greengrass group. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_greengrass/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_greengrass/core/results.py)&#91;dict&#91;str, Any&#93;, [DeleteGroupErrorBody](amazon_iot_greengrass/errors/delete_group_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[DeleteGroupErrorBody](amazon_iot_greengrass/errors/delete_group_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_iot_greengrass/models/bad_request_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_iot_greengrass/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_logger_definition(logger_definition_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], DeleteLoggerDefinitionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a logger definition.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.greengrass.with_raw_response.delete_logger_definition("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteLoggerDefinitionErrorBody
```

**Async**

```python
result = await async_client.greengrass.with_raw_response.delete_logger_definition("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteLoggerDefinitionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>logger_definition_id</code> | <code>str</code> | The ID of the logger definition. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_greengrass/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_greengrass/core/results.py)&#91;dict&#91;str, Any&#93;, [DeleteLoggerDefinitionErrorBody](amazon_iot_greengrass/errors/delete_logger_definition_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[DeleteLoggerDefinitionErrorBody](amazon_iot_greengrass/errors/delete_logger_definition_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_iot_greengrass/models/bad_request_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_iot_greengrass/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_resource_definition(resource_definition_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], DeleteResourceDefinitionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a resource definition.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.greengrass.with_raw_response.delete_resource_definition("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteResourceDefinitionErrorBody
```

**Async**

```python
result = await async_client.greengrass.with_raw_response.delete_resource_definition("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteResourceDefinitionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>resource_definition_id</code> | <code>str</code> | The ID of the resource definition. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_greengrass/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_greengrass/core/results.py)&#91;dict&#91;str, Any&#93;, [DeleteResourceDefinitionErrorBody](amazon_iot_greengrass/errors/delete_resource_definition_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[DeleteResourceDefinitionErrorBody](amazon_iot_greengrass/errors/delete_resource_definition_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_iot_greengrass/models/bad_request_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_iot_greengrass/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_subscription_definition(subscription_definition_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], DeleteSubscriptionDefinitionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a subscription definition.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.greengrass.with_raw_response.delete_subscription_definition("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteSubscriptionDefinitionErrorBody
```

**Async**

```python
result = await async_client.greengrass.with_raw_response.delete_subscription_definition("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteSubscriptionDefinitionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>subscription_definition_id</code> | <code>str</code> | The ID of the subscription definition. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_greengrass/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_greengrass/core/results.py)&#91;dict&#91;str, Any&#93;, [DeleteSubscriptionDefinitionErrorBody](amazon_iot_greengrass/errors/delete_subscription_definition_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[DeleteSubscriptionDefinitionErrorBody](amazon_iot_greengrass/errors/delete_subscription_definition_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_iot_greengrass/models/bad_request_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_iot_greengrass/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_component(arn: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DescribeComponentResponse, DescribeComponentErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves metadata for a version of a component.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.greengrass.with_raw_response.describe_component("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeComponentResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeComponentErrorBody
```

**Async**

```python
result = await async_client.greengrass.with_raw_response.describe_component("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DescribeComponentResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DescribeComponentErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>arn</code> | <code>str</code> | The ARN of the component version. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_greengrass/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_greengrass/core/results.py)&#91;[DescribeComponentResponse](amazon_iot_greengrass/models/describe_component_response.py), [DescribeComponentErrorBody](amazon_iot_greengrass/errors/describe_component_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DescribeComponentResponse](amazon_iot_greengrass/models/describe_component_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DescribeComponentErrorBody](amazon_iot_greengrass/errors/describe_component_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_iot_greengrass/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_iot_greengrass/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_iot_greengrass/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_iot_greengrass/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_iot_greengrass/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_iot_greengrass/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def disassociate_service_role_from_account(*, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DisassociateServiceRoleFromAccountResponse, DisassociateServiceRoleFromAccountErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Disassociates the Greengrass service role from IoT Greengrass for your Amazon Web Services account in this Amazon Web Services Region. Without a service role, IoT Greengrass can't verify the identity of client devices or manage core device connectivity information. For more information, see Greengrass service role in the IoT Greengrass Version 2 Developer Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.greengrass.with_raw_response.disassociate_service_role_from_account()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DisassociateServiceRoleFromAccountResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DisassociateServiceRoleFromAccountErrorBody
```

**Async**

```python
result = await async_client.greengrass.with_raw_response.disassociate_service_role_from_account()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DisassociateServiceRoleFromAccountResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DisassociateServiceRoleFromAccountErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_greengrass/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_greengrass/core/results.py)&#91;[DisassociateServiceRoleFromAccountResponse](amazon_iot_greengrass/models/disassociate_service_role_from_account_response.py), [DisassociateServiceRoleFromAccountErrorBody](amazon_iot_greengrass/errors/disassociate_service_role_from_account_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DisassociateServiceRoleFromAccountResponse](amazon_iot_greengrass/models/disassociate_service_role_from_account_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DisassociateServiceRoleFromAccountErrorBody](amazon_iot_greengrass/errors/disassociate_service_role_from_account_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 500 | <code>[InternalServerException](amazon_iot_greengrass/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_iot_greengrass/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_component(arn: str, *, recipe_output_format: RecipeOutputFormatGetComponentOrStr | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetComponentResponse, GetComponentErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets the recipe for a version of a component.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.greengrass.with_raw_response.get_component("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetComponentResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetComponentErrorBody
```

**Async**

```python
result = await async_client.greengrass.with_raw_response.get_component("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetComponentResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetComponentErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>arn</code> | <code>str</code> | The ARN of the component version. |
| <code>recipe_output_format</code> | <code>[RecipeOutputFormatGetComponentOrStr](amazon_iot_greengrass/models/enums/recipe_output_format_get_component.py) \| None</code> | The format of the recipe.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_greengrass/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_greengrass/core/results.py)&#91;[GetComponentResponse](amazon_iot_greengrass/models/get_component_response.py), [GetComponentErrorBody](amazon_iot_greengrass/errors/get_component_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetComponentResponse](amazon_iot_greengrass/models/get_component_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetComponentErrorBody](amazon_iot_greengrass/errors/get_component_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_iot_greengrass/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_iot_greengrass/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_iot_greengrass/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_iot_greengrass/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_iot_greengrass/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_iot_greengrass/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_component_version_artifact(arn: str, artifact_name: str, *, s3_endpoint_type: S3EndpointTypeOrStr | None = None, x_amz_iot_endpoint_type: XAmzIotEndpointTypeOrStr | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetComponentVersionArtifactResponse, GetComponentVersionArtifactErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets the pre-signed URL to download a public or a Lambda component artifact. Core devices call this operation to identify the URL that they can use to download an artifact to install.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.greengrass.with_raw_response.get_component_version_artifact(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetComponentVersionArtifactResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetComponentVersionArtifactErrorBody
```

**Async**

```python
result = await async_client.greengrass.with_raw_response.get_component_version_artifact(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetComponentVersionArtifactResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetComponentVersionArtifactErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>arn</code> | <code>str</code> | The ARN of the component version. Specify the ARN of a public or a Lambda component version. |
| <code>artifact_name</code> | <code>str</code> | The name of the artifact. You can use the GetComponent operation to download the component recipe, which includes the URI of the artifact. The artifact name is the section of the URI after the scheme. For example, in the artifact URI greengrass:SomeArtifact.zip, the artifact name is SomeArtifact.zip. |
| <code>s3_endpoint_type</code> | <code>[S3EndpointTypeOrStr](amazon_iot_greengrass/models/enums/s3_endpoint_type.py) \| None</code> | Specifies the endpoint to use when getting Amazon S3 pre-signed URLs. All Amazon Web Services Regions except US East (N. Virginia) use REGIONAL in all cases. In the US East (N. Virginia) Region the default is GLOBAL, but you can change it to REGIONAL with this parameter.<br>**Default**: <code>None</code> |
| <code>x_amz_iot_endpoint_type</code> | <code>[XAmzIotEndpointTypeOrStr](amazon_iot_greengrass/models/enums/x_amz_iot_endpoint_type.py) \| None</code> | Determines if the Amazon S3 URL returned is a FIPS pre-signed URL endpoint. Specify fips if you want the returned Amazon S3 pre-signed URL to point to an Amazon S3 FIPS endpoint. If you don't specify a value, the default is standard.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_greengrass/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_greengrass/core/results.py)&#91;[GetComponentVersionArtifactResponse](amazon_iot_greengrass/models/get_component_version_artifact_response.py), [GetComponentVersionArtifactErrorBody](amazon_iot_greengrass/errors/get_component_version_artifact_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetComponentVersionArtifactResponse](amazon_iot_greengrass/models/get_component_version_artifact_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetComponentVersionArtifactErrorBody](amazon_iot_greengrass/errors/get_component_version_artifact_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_iot_greengrass/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_iot_greengrass/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_iot_greengrass/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_iot_greengrass/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_iot_greengrass/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_iot_greengrass/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_connectivity_info(thing_name: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetConnectivityInfoResponse, GetConnectivityInfoErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves connectivity information for a Greengrass core device. Connectivity information includes endpoints and ports where client devices can connect to an MQTT broker on the core device. When a client device calls the IoT Greengrass discovery API, IoT Greengrass returns connectivity information for all of the core devices where the client device can connect. For more information, see Connect client devices to core devices in the IoT Greengrass Version 2 Developer Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.greengrass.with_raw_response.get_connectivity_info("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetConnectivityInfoResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetConnectivityInfoErrorBody
```

**Async**

```python
result = await async_client.greengrass.with_raw_response.get_connectivity_info("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetConnectivityInfoResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetConnectivityInfoErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>thing_name</code> | <code>str</code> | The name of the core device. This is also the name of the IoT thing. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_greengrass/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_greengrass/core/results.py)&#91;[GetConnectivityInfoResponse](amazon_iot_greengrass/models/get_connectivity_info_response.py), [GetConnectivityInfoErrorBody](amazon_iot_greengrass/errors/get_connectivity_info_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetConnectivityInfoResponse](amazon_iot_greengrass/models/get_connectivity_info_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetConnectivityInfoErrorBody](amazon_iot_greengrass/errors/get_connectivity_info_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_iot_greengrass/models/validation_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_iot_greengrass/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_iot_greengrass/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_connectivity_info1(thing_name: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GreengrassGetConnectivityInfoResponse, GetConnectivityInfo1ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves the connectivity information for a core.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.greengrass.with_raw_response.get_connectivity_info1("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GreengrassGetConnectivityInfoResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetConnectivityInfo1ErrorBody
```

**Async**

```python
result = await async_client.greengrass.with_raw_response.get_connectivity_info1("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GreengrassGetConnectivityInfoResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetConnectivityInfo1ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>thing_name</code> | <code>str</code> | The thing name. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_greengrass/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_greengrass/core/results.py)&#91;[GreengrassGetConnectivityInfoResponse](amazon_iot_greengrass/models/greengrass_get_connectivity_info_response.py), [GetConnectivityInfo1ErrorBody](amazon_iot_greengrass/errors/get_connectivity_info1_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GreengrassGetConnectivityInfoResponse](amazon_iot_greengrass/models/greengrass_get_connectivity_info_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetConnectivityInfo1ErrorBody](amazon_iot_greengrass/errors/get_connectivity_info1_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_iot_greengrass/models/bad_request_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_iot_greengrass/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_iot_greengrass/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_connector_definition(connector_definition_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetConnectorDefinitionResponse, GetConnectorDefinitionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves information about a connector definition.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.greengrass.with_raw_response.get_connector_definition("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetConnectorDefinitionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetConnectorDefinitionErrorBody
```

**Async**

```python
result = await async_client.greengrass.with_raw_response.get_connector_definition("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetConnectorDefinitionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetConnectorDefinitionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>connector_definition_id</code> | <code>str</code> | The ID of the connector definition. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_greengrass/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_greengrass/core/results.py)&#91;[GetConnectorDefinitionResponse](amazon_iot_greengrass/models/get_connector_definition_response.py), [GetConnectorDefinitionErrorBody](amazon_iot_greengrass/errors/get_connector_definition_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetConnectorDefinitionResponse](amazon_iot_greengrass/models/get_connector_definition_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetConnectorDefinitionErrorBody](amazon_iot_greengrass/errors/get_connector_definition_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_iot_greengrass/models/bad_request_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_iot_greengrass/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_core_definition(core_definition_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetCoreDefinitionResponse, GetCoreDefinitionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves information about a core definition version.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.greengrass.with_raw_response.get_core_definition("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetCoreDefinitionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetCoreDefinitionErrorBody
```

**Async**

```python
result = await async_client.greengrass.with_raw_response.get_core_definition("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetCoreDefinitionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetCoreDefinitionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>core_definition_id</code> | <code>str</code> | The ID of the core definition. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_greengrass/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_greengrass/core/results.py)&#91;[GetCoreDefinitionResponse](amazon_iot_greengrass/models/get_core_definition_response.py), [GetCoreDefinitionErrorBody](amazon_iot_greengrass/errors/get_core_definition_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetCoreDefinitionResponse](amazon_iot_greengrass/models/get_core_definition_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetCoreDefinitionErrorBody](amazon_iot_greengrass/errors/get_core_definition_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_iot_greengrass/models/bad_request_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_iot_greengrass/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_core_device(core_device_thing_name: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetCoreDeviceResponse, GetCoreDeviceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves metadata for a Greengrass core device. IoT Greengrass relies on individual devices to send status updates to the Amazon Web Services Cloud. If the IoT Greengrass Core software isn't running on the device, or if device isn't connected to the Amazon Web Services Cloud, then the reported status of that device might not reflect its current status. The status timestamp indicates when the device status was last updated. Core devices send status updates at the following times: When the IoT Greengrass Core software starts When the core device receives a deployment from the Amazon Web Services Cloud When the status of any component on the core device becomes BROKEN At a regular interval that you can configure, which defaults to 24 hours For IoT Greengrass Core v2.7.0, the core device sends status updates upon local deployment and cloud deployment

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.greengrass.with_raw_response.get_core_device("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetCoreDeviceResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetCoreDeviceErrorBody
```

**Async**

```python
result = await async_client.greengrass.with_raw_response.get_core_device("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetCoreDeviceResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetCoreDeviceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>core_device_thing_name</code> | <code>str</code> | The name of the core device. This is also the name of the IoT thing. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_greengrass/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_greengrass/core/results.py)&#91;[GetCoreDeviceResponse](amazon_iot_greengrass/models/get_core_device_response.py), [GetCoreDeviceErrorBody](amazon_iot_greengrass/errors/get_core_device_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetCoreDeviceResponse](amazon_iot_greengrass/models/get_core_device_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetCoreDeviceErrorBody](amazon_iot_greengrass/errors/get_core_device_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_iot_greengrass/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_iot_greengrass/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_iot_greengrass/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_iot_greengrass/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_iot_greengrass/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_iot_greengrass/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_deployment(deployment_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetDeploymentResponse, GetDeploymentErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets a deployment. Deployments define the components that run on Greengrass core devices.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.greengrass.with_raw_response.get_deployment("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetDeploymentResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetDeploymentErrorBody
```

**Async**

```python
result = await async_client.greengrass.with_raw_response.get_deployment("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetDeploymentResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetDeploymentErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>deployment_id</code> | <code>str</code> | The ID of the deployment. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_greengrass/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_greengrass/core/results.py)&#91;[GetDeploymentResponse](amazon_iot_greengrass/models/get_deployment_response.py), [GetDeploymentErrorBody](amazon_iot_greengrass/errors/get_deployment_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetDeploymentResponse](amazon_iot_greengrass/models/get_deployment_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetDeploymentErrorBody](amazon_iot_greengrass/errors/get_deployment_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_iot_greengrass/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_iot_greengrass/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_iot_greengrass/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_iot_greengrass/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_iot_greengrass/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_iot_greengrass/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_device_definition(device_definition_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetDeviceDefinitionResponse, GetDeviceDefinitionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves information about a device definition.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.greengrass.with_raw_response.get_device_definition("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetDeviceDefinitionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetDeviceDefinitionErrorBody
```

**Async**

```python
result = await async_client.greengrass.with_raw_response.get_device_definition("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetDeviceDefinitionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetDeviceDefinitionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>device_definition_id</code> | <code>str</code> | The ID of the device definition. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_greengrass/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_greengrass/core/results.py)&#91;[GetDeviceDefinitionResponse](amazon_iot_greengrass/models/get_device_definition_response.py), [GetDeviceDefinitionErrorBody](amazon_iot_greengrass/errors/get_device_definition_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetDeviceDefinitionResponse](amazon_iot_greengrass/models/get_device_definition_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetDeviceDefinitionErrorBody](amazon_iot_greengrass/errors/get_device_definition_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_iot_greengrass/models/bad_request_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_iot_greengrass/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_function_definition(function_definition_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetFunctionDefinitionResponse, GetFunctionDefinitionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves information about a Lambda function definition, including its creation time and latest version.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.greengrass.with_raw_response.get_function_definition("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetFunctionDefinitionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetFunctionDefinitionErrorBody
```

**Async**

```python
result = await async_client.greengrass.with_raw_response.get_function_definition("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetFunctionDefinitionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetFunctionDefinitionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>function_definition_id</code> | <code>str</code> | The ID of the Lambda function definition. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_greengrass/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_greengrass/core/results.py)&#91;[GetFunctionDefinitionResponse](amazon_iot_greengrass/models/get_function_definition_response.py), [GetFunctionDefinitionErrorBody](amazon_iot_greengrass/errors/get_function_definition_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetFunctionDefinitionResponse](amazon_iot_greengrass/models/get_function_definition_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetFunctionDefinitionErrorBody](amazon_iot_greengrass/errors/get_function_definition_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_iot_greengrass/models/bad_request_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_iot_greengrass/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_group(group_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetGroupResponse, GetGroupErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves information about a group.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.greengrass.with_raw_response.get_group("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetGroupResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetGroupErrorBody
```

**Async**

```python
result = await async_client.greengrass.with_raw_response.get_group("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetGroupResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetGroupErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>group_id</code> | <code>str</code> | The ID of the Greengrass group. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_greengrass/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_greengrass/core/results.py)&#91;[GetGroupResponse](amazon_iot_greengrass/models/get_group_response.py), [GetGroupErrorBody](amazon_iot_greengrass/errors/get_group_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetGroupResponse](amazon_iot_greengrass/models/get_group_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetGroupErrorBody](amazon_iot_greengrass/errors/get_group_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_iot_greengrass/models/bad_request_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_iot_greengrass/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_logger_definition(logger_definition_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetLoggerDefinitionResponse, GetLoggerDefinitionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves information about a logger definition.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.greengrass.with_raw_response.get_logger_definition("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetLoggerDefinitionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetLoggerDefinitionErrorBody
```

**Async**

```python
result = await async_client.greengrass.with_raw_response.get_logger_definition("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetLoggerDefinitionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetLoggerDefinitionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>logger_definition_id</code> | <code>str</code> | The ID of the logger definition. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_greengrass/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_greengrass/core/results.py)&#91;[GetLoggerDefinitionResponse](amazon_iot_greengrass/models/get_logger_definition_response.py), [GetLoggerDefinitionErrorBody](amazon_iot_greengrass/errors/get_logger_definition_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetLoggerDefinitionResponse](amazon_iot_greengrass/models/get_logger_definition_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetLoggerDefinitionErrorBody](amazon_iot_greengrass/errors/get_logger_definition_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_iot_greengrass/models/bad_request_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_iot_greengrass/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_resource_definition(resource_definition_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetResourceDefinitionResponse, GetResourceDefinitionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves information about a resource definition, including its creation time and latest version.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.greengrass.with_raw_response.get_resource_definition("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetResourceDefinitionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetResourceDefinitionErrorBody
```

**Async**

```python
result = await async_client.greengrass.with_raw_response.get_resource_definition("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetResourceDefinitionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetResourceDefinitionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>resource_definition_id</code> | <code>str</code> | The ID of the resource definition. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_greengrass/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_greengrass/core/results.py)&#91;[GetResourceDefinitionResponse](amazon_iot_greengrass/models/get_resource_definition_response.py), [GetResourceDefinitionErrorBody](amazon_iot_greengrass/errors/get_resource_definition_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetResourceDefinitionResponse](amazon_iot_greengrass/models/get_resource_definition_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetResourceDefinitionErrorBody](amazon_iot_greengrass/errors/get_resource_definition_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_iot_greengrass/models/bad_request_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_iot_greengrass/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_service_role_for_account(*, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetServiceRoleForAccountResponse, GetServiceRoleForAccountErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets the service role associated with IoT Greengrass for your Amazon Web Services account in this Amazon Web Services Region. IoT Greengrass uses this role to verify the identity of client devices and manage core device connectivity information. For more information, see Greengrass service role in the IoT Greengrass Version 2 Developer Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.greengrass.with_raw_response.get_service_role_for_account()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetServiceRoleForAccountResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetServiceRoleForAccountErrorBody
```

**Async**

```python
result = await async_client.greengrass.with_raw_response.get_service_role_for_account()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetServiceRoleForAccountResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetServiceRoleForAccountErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_greengrass/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_greengrass/core/results.py)&#91;[GetServiceRoleForAccountResponse](amazon_iot_greengrass/models/get_service_role_for_account_response.py), [GetServiceRoleForAccountErrorBody](amazon_iot_greengrass/errors/get_service_role_for_account_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetServiceRoleForAccountResponse](amazon_iot_greengrass/models/get_service_role_for_account_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetServiceRoleForAccountErrorBody](amazon_iot_greengrass/errors/get_service_role_for_account_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 500 | <code>[InternalServerException](amazon_iot_greengrass/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_iot_greengrass/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_subscription_definition(subscription_definition_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetSubscriptionDefinitionResponse, GetSubscriptionDefinitionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves information about a subscription definition.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.greengrass.with_raw_response.get_subscription_definition("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetSubscriptionDefinitionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetSubscriptionDefinitionErrorBody
```

**Async**

```python
result = await async_client.greengrass.with_raw_response.get_subscription_definition("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetSubscriptionDefinitionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetSubscriptionDefinitionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>subscription_definition_id</code> | <code>str</code> | The ID of the subscription definition. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_greengrass/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_greengrass/core/results.py)&#91;[GetSubscriptionDefinitionResponse](amazon_iot_greengrass/models/get_subscription_definition_response.py), [GetSubscriptionDefinitionErrorBody](amazon_iot_greengrass/errors/get_subscription_definition_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetSubscriptionDefinitionResponse](amazon_iot_greengrass/models/get_subscription_definition_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetSubscriptionDefinitionErrorBody](amazon_iot_greengrass/errors/get_subscription_definition_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_iot_greengrass/models/bad_request_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_iot_greengrass/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_bulk_deployments(*, max_results: str | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListBulkDeploymentsResponse, ListBulkDeploymentsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of bulk deployments.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.greengrass.with_raw_response.list_bulk_deployments()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListBulkDeploymentsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListBulkDeploymentsErrorBody
```

**Async**

```python
result = await async_client.greengrass.with_raw_response.list_bulk_deployments()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListBulkDeploymentsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListBulkDeploymentsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>max_results</code> | <code>str \| None</code> | The maximum number of results to be returned per request.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | The token for the next set of results, or ''null'' if there are no additional results.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_greengrass/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_greengrass/core/results.py)&#91;[ListBulkDeploymentsResponse](amazon_iot_greengrass/models/list_bulk_deployments_response.py), [ListBulkDeploymentsErrorBody](amazon_iot_greengrass/errors/list_bulk_deployments_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListBulkDeploymentsResponse](amazon_iot_greengrass/models/list_bulk_deployments_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListBulkDeploymentsErrorBody](amazon_iot_greengrass/errors/list_bulk_deployments_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_iot_greengrass/models/bad_request_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_iot_greengrass/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_client_devices_associated_with_core_device(core_device_thing_name: str, *, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListClientDevicesAssociatedWithCoreDeviceResponse, ListClientDevicesAssociatedWithCoreDeviceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves a paginated list of client devices that are associated with a core device.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.greengrass.with_raw_response.list_client_devices_associated_with_core_device("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListClientDevicesAssociatedWithCoreDeviceResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListClientDevicesAssociatedWithCoreDeviceErrorBody
```

**Async**

```python
result = await async_client.greengrass.with_raw_response.list_client_devices_associated_with_core_device(
    "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListClientDevicesAssociatedWithCoreDeviceResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListClientDevicesAssociatedWithCoreDeviceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>core_device_thing_name</code> | <code>str</code> | The name of the core device. This is also the name of the IoT thing. |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of results to be returned per paginated request.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | The token to be used for the next set of paginated results.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_greengrass/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_greengrass/core/results.py)&#91;[ListClientDevicesAssociatedWithCoreDeviceResponse](amazon_iot_greengrass/models/list_client_devices_associated_with_core_device_response.py), [ListClientDevicesAssociatedWithCoreDeviceErrorBody](amazon_iot_greengrass/errors/list_client_devices_associated_with_core_device_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListClientDevicesAssociatedWithCoreDeviceResponse](amazon_iot_greengrass/models/list_client_devices_associated_with_core_device_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListClientDevicesAssociatedWithCoreDeviceErrorBody](amazon_iot_greengrass/errors/list_client_devices_associated_with_core_device_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_iot_greengrass/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_iot_greengrass/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_iot_greengrass/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_iot_greengrass/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_iot_greengrass/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_iot_greengrass/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_component_versions(arn: str, *, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListComponentVersionsResponse, ListComponentVersionsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves a paginated list of all versions for a component. Greater versions are listed first.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.greengrass.with_raw_response.list_component_versions("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListComponentVersionsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListComponentVersionsErrorBody
```

**Async**

```python
result = await async_client.greengrass.with_raw_response.list_component_versions("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListComponentVersionsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListComponentVersionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>arn</code> | <code>str</code> | The ARN of the component. |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of results to be returned per paginated request.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | The token to be used for the next set of paginated results.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_greengrass/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_greengrass/core/results.py)&#91;[ListComponentVersionsResponse](amazon_iot_greengrass/models/list_component_versions_response.py), [ListComponentVersionsErrorBody](amazon_iot_greengrass/errors/list_component_versions_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListComponentVersionsResponse](amazon_iot_greengrass/models/list_component_versions_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListComponentVersionsErrorBody](amazon_iot_greengrass/errors/list_component_versions_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_iot_greengrass/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_iot_greengrass/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_iot_greengrass/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_iot_greengrass/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_iot_greengrass/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_iot_greengrass/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_components(*, scope: ScopeOrStr | None = None, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListComponentsResponse, ListComponentsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves a paginated list of component summaries. This list includes components that you have permission to view.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.greengrass.with_raw_response.list_components()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListComponentsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListComponentsErrorBody
```

**Async**

```python
result = await async_client.greengrass.with_raw_response.list_components()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListComponentsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListComponentsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>scope</code> | <code>[ScopeOrStr](amazon_iot_greengrass/models/enums/scope.py) \| None</code> | The scope of the components to list. Default: PRIVATE<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of results to be returned per paginated request.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | The token to be used for the next set of paginated results.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_greengrass/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_greengrass/core/results.py)&#91;[ListComponentsResponse](amazon_iot_greengrass/models/list_components_response.py), [ListComponentsErrorBody](amazon_iot_greengrass/errors/list_components_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListComponentsResponse](amazon_iot_greengrass/models/list_components_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListComponentsErrorBody](amazon_iot_greengrass/errors/list_components_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_iot_greengrass/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_iot_greengrass/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_iot_greengrass/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_iot_greengrass/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_iot_greengrass/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_iot_greengrass/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_connector_definitions(*, max_results: str | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListConnectorDefinitionsResponse, RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves a list of connector definitions.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.greengrass.with_raw_response.list_connector_definitions()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListConnectorDefinitionsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.greengrass.with_raw_response.list_connector_definitions()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListConnectorDefinitionsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>max_results</code> | <code>str \| None</code> | The maximum number of results to be returned per request.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | The token for the next set of results, or ''null'' if there are no additional results.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_greengrass/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_greengrass/core/results.py)&#91;[ListConnectorDefinitionsResponse](amazon_iot_greengrass/models/list_connector_definitions_response.py), [RawError](amazon_iot_greengrass/core/results.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListConnectorDefinitionsResponse](amazon_iot_greengrass/models/list_connector_definitions_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[RawError](amazon_iot_greengrass/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_core_definitions(*, max_results: str | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListCoreDefinitionsResponse, RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves a list of core definitions.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.greengrass.with_raw_response.list_core_definitions()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListCoreDefinitionsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.greengrass.with_raw_response.list_core_definitions()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListCoreDefinitionsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>max_results</code> | <code>str \| None</code> | The maximum number of results to be returned per request.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | The token for the next set of results, or ''null'' if there are no additional results.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_greengrass/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_greengrass/core/results.py)&#91;[ListCoreDefinitionsResponse](amazon_iot_greengrass/models/list_core_definitions_response.py), [RawError](amazon_iot_greengrass/core/results.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListCoreDefinitionsResponse](amazon_iot_greengrass/models/list_core_definitions_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[RawError](amazon_iot_greengrass/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_core_devices(*, thing_group_arn: str | None = None, status: StatusListCoreDevicesOrStr | None = None, max_results: int | None = None, next_token: str | None = None, runtime: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListCoreDevicesResponse, ListCoreDevicesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves a paginated list of Greengrass core devices. IoT Greengrass relies on individual devices to send status updates to the Amazon Web Services Cloud. If the IoT Greengrass Core software isn't running on the device, or if device isn't connected to the Amazon Web Services Cloud, then the reported status of that device might not reflect its current status. The status timestamp indicates when the device status was last updated. Core devices send status updates at the following times: When the IoT Greengrass Core software starts When the core device receives a deployment from the Amazon Web Services Cloud For Greengrass nucleus 2.12.2 and earlier, the core device sends status updates when the status of any component on the core device becomes ERRORED or BROKEN. For Greengrass nucleus 2.12.3 and later, the core device sends status updates when the status of any component on the core device becomes ERRORED, BROKEN, RUNNING, or FINISHED. At a regular interval that you can configure, which defaults to 24 hours For IoT Greengrass Core v2.7.0, the core device sends status updates upon local deployment and cloud deployment

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.greengrass.with_raw_response.list_core_devices()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListCoreDevicesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListCoreDevicesErrorBody
```

**Async**

```python
result = await async_client.greengrass.with_raw_response.list_core_devices()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListCoreDevicesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListCoreDevicesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>thing_group_arn</code> | <code>str \| None</code> | The ARN of the IoT thing group by which to filter. If you specify this parameter, the list includes only core devices that have successfully deployed a deployment that targets the thing group. When you remove a core device from a thing group, the list continues to include that core device.<br>**Default**: <code>None</code> |
| <code>status</code> | <code>[StatusListCoreDevicesOrStr](amazon_iot_greengrass/models/enums/status_list_core_devices.py) \| None</code> | The core device status by which to filter. If you specify this parameter, the list includes only core devices that have this status. Choose one of the following options: HEALTHY – The IoT Greengrass Core software and all components run on the core device without issue. UNHEALTHY – The IoT Greengrass Core software or a component is in a failed state on the core device.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of results to be returned per paginated request.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | The token to be used for the next set of paginated results.<br>**Default**: <code>None</code> |
| <code>runtime</code> | <code>str \| None</code> | The runtime to be used by the core device. The runtime can be: aws_nucleus_classic aws_nucleus_lite<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_greengrass/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_greengrass/core/results.py)&#91;[ListCoreDevicesResponse](amazon_iot_greengrass/models/list_core_devices_response.py), [ListCoreDevicesErrorBody](amazon_iot_greengrass/errors/list_core_devices_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListCoreDevicesResponse](amazon_iot_greengrass/models/list_core_devices_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListCoreDevicesErrorBody](amazon_iot_greengrass/errors/list_core_devices_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_iot_greengrass/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_iot_greengrass/models/access_denied_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_iot_greengrass/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_iot_greengrass/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_iot_greengrass/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_deployments(*, target_arn: str | None = None, history_filter: HistoryFilterOrStr | None = None, parent_target_arn: str | None = None, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListDeploymentsResponse, ListDeploymentsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves a paginated list of deployments.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.greengrass.with_raw_response.list_deployments()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListDeploymentsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListDeploymentsErrorBody
```

**Async**

```python
result = await async_client.greengrass.with_raw_response.list_deployments()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListDeploymentsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListDeploymentsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>target_arn</code> | <code>str \| None</code> | The ARN of the target IoT thing or thing group.<br>**Default**: <code>None</code> |
| <code>history_filter</code> | <code>[HistoryFilterOrStr](amazon_iot_greengrass/models/enums/history_filter.py) \| None</code> | The filter for the list of deployments. Choose one of the following options: ALL – The list includes all deployments. LATEST_ONLY – The list includes only the latest revision of each deployment. Default: LATEST_ONLY<br>**Default**: <code>None</code> |
| <code>parent_target_arn</code> | <code>str \| None</code> | The parent deployment's target ARN within a subdeployment.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of results to be returned per paginated request. Default: 50<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | The token to be used for the next set of paginated results.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_greengrass/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_greengrass/core/results.py)&#91;[ListDeploymentsResponse](amazon_iot_greengrass/models/list_deployments_response.py), [ListDeploymentsErrorBody](amazon_iot_greengrass/errors/list_deployments_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListDeploymentsResponse](amazon_iot_greengrass/models/list_deployments_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListDeploymentsErrorBody](amazon_iot_greengrass/errors/list_deployments_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_iot_greengrass/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_iot_greengrass/models/access_denied_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_iot_greengrass/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_iot_greengrass/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_iot_greengrass/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_device_definitions(*, max_results: str | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListDeviceDefinitionsResponse, RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves a list of device definitions.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.greengrass.with_raw_response.list_device_definitions()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListDeviceDefinitionsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.greengrass.with_raw_response.list_device_definitions()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListDeviceDefinitionsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>max_results</code> | <code>str \| None</code> | The maximum number of results to be returned per request.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | The token for the next set of results, or ''null'' if there are no additional results.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_greengrass/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_greengrass/core/results.py)&#91;[ListDeviceDefinitionsResponse](amazon_iot_greengrass/models/list_device_definitions_response.py), [RawError](amazon_iot_greengrass/core/results.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListDeviceDefinitionsResponse](amazon_iot_greengrass/models/list_device_definitions_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[RawError](amazon_iot_greengrass/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_effective_deployments(core_device_thing_name: str, *, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListEffectiveDeploymentsResponse, ListEffectiveDeploymentsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves a paginated list of deployment jobs that IoT Greengrass sends to Greengrass core devices.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.greengrass.with_raw_response.list_effective_deployments("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListEffectiveDeploymentsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListEffectiveDeploymentsErrorBody
```

**Async**

```python
result = await async_client.greengrass.with_raw_response.list_effective_deployments("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListEffectiveDeploymentsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListEffectiveDeploymentsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>core_device_thing_name</code> | <code>str</code> | The name of the core device. This is also the name of the IoT thing. |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of results to be returned per paginated request.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | The token to be used for the next set of paginated results.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_greengrass/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_greengrass/core/results.py)&#91;[ListEffectiveDeploymentsResponse](amazon_iot_greengrass/models/list_effective_deployments_response.py), [ListEffectiveDeploymentsErrorBody](amazon_iot_greengrass/errors/list_effective_deployments_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListEffectiveDeploymentsResponse](amazon_iot_greengrass/models/list_effective_deployments_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListEffectiveDeploymentsErrorBody](amazon_iot_greengrass/errors/list_effective_deployments_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_iot_greengrass/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_iot_greengrass/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_iot_greengrass/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_iot_greengrass/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_iot_greengrass/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_iot_greengrass/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_function_definitions(*, max_results: str | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListFunctionDefinitionsResponse, RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves a list of Lambda function definitions.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.greengrass.with_raw_response.list_function_definitions()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListFunctionDefinitionsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.greengrass.with_raw_response.list_function_definitions()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListFunctionDefinitionsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>max_results</code> | <code>str \| None</code> | The maximum number of results to be returned per request.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | The token for the next set of results, or ''null'' if there are no additional results.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_greengrass/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_greengrass/core/results.py)&#91;[ListFunctionDefinitionsResponse](amazon_iot_greengrass/models/list_function_definitions_response.py), [RawError](amazon_iot_greengrass/core/results.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListFunctionDefinitionsResponse](amazon_iot_greengrass/models/list_function_definitions_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[RawError](amazon_iot_greengrass/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_groups(*, max_results: str | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListGroupsResponse, RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves a list of groups.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.greengrass.with_raw_response.list_groups()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListGroupsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.greengrass.with_raw_response.list_groups()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListGroupsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>max_results</code> | <code>str \| None</code> | The maximum number of results to be returned per request.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | The token for the next set of results, or ''null'' if there are no additional results.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_greengrass/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_greengrass/core/results.py)&#91;[ListGroupsResponse](amazon_iot_greengrass/models/list_groups_response.py), [RawError](amazon_iot_greengrass/core/results.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListGroupsResponse](amazon_iot_greengrass/models/list_groups_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[RawError](amazon_iot_greengrass/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_installed_components(core_device_thing_name: str, *, max_results: int | None = None, next_token: str | None = None, topology_filter: TopologyFilterOrStr | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListInstalledComponentsResponse, ListInstalledComponentsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves a paginated list of the components that a Greengrass core device runs. By default, this list doesn't include components that are deployed as dependencies of other components. To include dependencies in the response, set the topologyFilter parameter to ALL. IoT Greengrass relies on individual devices to send status updates to the Amazon Web Services Cloud. If the IoT Greengrass Core software isn't running on the device, or if device isn't connected to the Amazon Web Services Cloud, then the reported status of that device might not reflect its current status. The status timestamp indicates when the device status was last updated. Core devices send status updates at the following times: When the IoT Greengrass Core software starts When the core device receives a deployment from the Amazon Web Services Cloud When the status of any component on the core device becomes BROKEN At a regular interval that you can configure, which defaults to 24 hours For IoT Greengrass Core v2.7.0, the core device sends status updates upon local deployment and cloud deployment

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.greengrass.with_raw_response.list_installed_components("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListInstalledComponentsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListInstalledComponentsErrorBody
```

**Async**

```python
result = await async_client.greengrass.with_raw_response.list_installed_components("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListInstalledComponentsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListInstalledComponentsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>core_device_thing_name</code> | <code>str</code> | The name of the core device. This is also the name of the IoT thing. |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of results to be returned per paginated request.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | The token to be used for the next set of paginated results.<br>**Default**: <code>None</code> |
| <code>topology_filter</code> | <code>[TopologyFilterOrStr](amazon_iot_greengrass/models/enums/topology_filter.py) \| None</code> | The filter for the list of components. Choose from the following options: ALL – The list includes all components installed on the core device. ROOT – The list includes only root components, which are components that you specify in a deployment. When you choose this option, the list doesn't include components that the core device installs as dependencies of other components. Default: ROOT<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_greengrass/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_greengrass/core/results.py)&#91;[ListInstalledComponentsResponse](amazon_iot_greengrass/models/list_installed_components_response.py), [ListInstalledComponentsErrorBody](amazon_iot_greengrass/errors/list_installed_components_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListInstalledComponentsResponse](amazon_iot_greengrass/models/list_installed_components_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListInstalledComponentsErrorBody](amazon_iot_greengrass/errors/list_installed_components_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_iot_greengrass/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_iot_greengrass/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_iot_greengrass/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_iot_greengrass/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_iot_greengrass/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_iot_greengrass/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_logger_definitions(*, max_results: str | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListLoggerDefinitionsResponse, RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves a list of logger definitions.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.greengrass.with_raw_response.list_logger_definitions()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListLoggerDefinitionsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.greengrass.with_raw_response.list_logger_definitions()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListLoggerDefinitionsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>max_results</code> | <code>str \| None</code> | The maximum number of results to be returned per request.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | The token for the next set of results, or ''null'' if there are no additional results.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_greengrass/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_greengrass/core/results.py)&#91;[ListLoggerDefinitionsResponse](amazon_iot_greengrass/models/list_logger_definitions_response.py), [RawError](amazon_iot_greengrass/core/results.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListLoggerDefinitionsResponse](amazon_iot_greengrass/models/list_logger_definitions_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[RawError](amazon_iot_greengrass/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_resource_definitions(*, max_results: str | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListResourceDefinitionsResponse, RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves a list of resource definitions.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.greengrass.with_raw_response.list_resource_definitions()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListResourceDefinitionsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.greengrass.with_raw_response.list_resource_definitions()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListResourceDefinitionsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>max_results</code> | <code>str \| None</code> | The maximum number of results to be returned per request.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | The token for the next set of results, or ''null'' if there are no additional results.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_greengrass/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_greengrass/core/results.py)&#91;[ListResourceDefinitionsResponse](amazon_iot_greengrass/models/list_resource_definitions_response.py), [RawError](amazon_iot_greengrass/core/results.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListResourceDefinitionsResponse](amazon_iot_greengrass/models/list_resource_definitions_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[RawError](amazon_iot_greengrass/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_subscription_definitions(*, max_results: str | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListSubscriptionDefinitionsResponse, RawError]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves a list of subscription definitions.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.greengrass.with_raw_response.list_subscription_definitions()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListSubscriptionDefinitionsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

**Async**

```python
result = await async_client.greengrass.with_raw_response.list_subscription_definitions()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListSubscriptionDefinitionsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>max_results</code> | <code>str \| None</code> | The maximum number of results to be returned per request.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | The token for the next set of results, or ''null'' if there are no additional results.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_greengrass/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_greengrass/core/results.py)&#91;[ListSubscriptionDefinitionsResponse](amazon_iot_greengrass/models/list_subscription_definitions_response.py), [RawError](amazon_iot_greengrass/core/results.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListSubscriptionDefinitionsResponse](amazon_iot_greengrass/models/list_subscription_definitions_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[RawError](amazon_iot_greengrass/core/results.py)</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def resolve_component_candidates(*, body: GreengrassV2ResolveComponentCandidatesRequest | GreengrassV2ResolveComponentCandidatesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ResolveComponentCandidatesResponse, ResolveComponentCandidatesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves a list of components that meet the component, version, and platform requirements of a deployment. Greengrass core devices call this operation when they receive a deployment to identify the components to install. This operation identifies components that meet all dependency requirements for a deployment. If the requirements conflict, then this operation returns an error and the deployment fails. For example, this occurs if component A requires version >2.0.0 and component B requires version of a component dependency. When you specify the component candidates to resolve, IoT Greengrass compares each component's digest from the core device with the component's digest in the Amazon Web Services Cloud. If the digests don't match, then IoT Greengrass specifies to use the version from the Amazon Web Services Cloud. To use this operation, you must use the data plane API endpoint and authenticate with an IoT device certificate. For more information, see IoT Greengrass endpoints and quotas.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.greengrass.with_raw_response.resolve_component_candidates()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ResolveComponentCandidatesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ResolveComponentCandidatesErrorBody
```

**Async**

```python
result = await async_client.greengrass.with_raw_response.resolve_component_candidates()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ResolveComponentCandidatesResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ResolveComponentCandidatesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[GreengrassV2ResolveComponentCandidatesRequest](amazon_iot_greengrass/models/greengrass_v2_resolve_component_candidates_request.py) \| [GreengrassV2ResolveComponentCandidatesRequestDict](amazon_iot_greengrass/models/greengrass_v2_resolve_component_candidates_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_greengrass/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_greengrass/core/results.py)&#91;[ResolveComponentCandidatesResponse](amazon_iot_greengrass/models/resolve_component_candidates_response.py), [ResolveComponentCandidatesErrorBody](amazon_iot_greengrass/errors/resolve_component_candidates_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ResolveComponentCandidatesResponse](amazon_iot_greengrass/models/resolve_component_candidates_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ResolveComponentCandidatesErrorBody](amazon_iot_greengrass/errors/resolve_component_candidates_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_iot_greengrass/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_iot_greengrass/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_iot_greengrass/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_iot_greengrass/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_iot_greengrass/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_iot_greengrass/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_iot_greengrass/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def start_bulk_deployment(*, x_amzn_client_token: str | None = None, body: GreengrassBulkDeploymentsRequest | GreengrassBulkDeploymentsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[StartBulkDeploymentResponse, StartBulkDeploymentErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deploys multiple groups in one operation. This action starts the bulk deployment of a specified set of group versions. Each group version deployment will be triggered with an adaptive rate that has a fixed upper limit. We recommend that you include an ''X-Amzn-Client-Token'' token in every ''StartBulkDeployment'' request. These requests are idempotent with respect to the token and the request parameters.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.greengrass.with_raw_response.start_bulk_deployment()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type StartBulkDeploymentResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartBulkDeploymentErrorBody
```

**Async**

```python
result = await async_client.greengrass.with_raw_response.start_bulk_deployment()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type StartBulkDeploymentResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartBulkDeploymentErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amzn_client_token</code> | <code>str \| None</code> | A client token used to correlate requests and responses.<br>**Default**: <code>None</code> |
| <code>body</code> | <code>[GreengrassBulkDeploymentsRequest](amazon_iot_greengrass/models/greengrass_bulk_deployments_request.py) \| [GreengrassBulkDeploymentsRequestDict](amazon_iot_greengrass/models/greengrass_bulk_deployments_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_greengrass/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_greengrass/core/results.py)&#91;[StartBulkDeploymentResponse](amazon_iot_greengrass/models/start_bulk_deployment_response.py), [StartBulkDeploymentErrorBody](amazon_iot_greengrass/errors/start_bulk_deployment_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[StartBulkDeploymentResponse](amazon_iot_greengrass/models/start_bulk_deployment_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[StartBulkDeploymentErrorBody](amazon_iot_greengrass/errors/start_bulk_deployment_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_iot_greengrass/models/bad_request_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_iot_greengrass/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_connectivity_info(thing_name: str, *, body: GreengrassThingsConnectivityInfoRequest | GreengrassThingsConnectivityInfoRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[UpdateConnectivityInfoResponse, UpdateConnectivityInfoErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates connectivity information for a Greengrass core device. Connectivity information includes endpoints and ports where client devices can connect to an MQTT broker on the core device. When a client device calls the IoT Greengrass discovery API, IoT Greengrass returns connectivity information for all of the core devices where the client device can connect. For more information, see Connect client devices to core devices in the IoT Greengrass Version 2 Developer Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.greengrass.with_raw_response.update_connectivity_info("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateConnectivityInfoResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateConnectivityInfoErrorBody
```

**Async**

```python
result = await async_client.greengrass.with_raw_response.update_connectivity_info("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateConnectivityInfoResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateConnectivityInfoErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>thing_name</code> | <code>str</code> | The name of the core device. This is also the name of the IoT thing. |
| <code>body</code> | <code>[GreengrassThingsConnectivityInfoRequest](amazon_iot_greengrass/models/greengrass_things_connectivity_info_request.py) \| [GreengrassThingsConnectivityInfoRequestDict](amazon_iot_greengrass/models/greengrass_things_connectivity_info_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_greengrass/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_greengrass/core/results.py)&#91;[UpdateConnectivityInfoResponse](amazon_iot_greengrass/models/update_connectivity_info_response.py), [UpdateConnectivityInfoErrorBody](amazon_iot_greengrass/errors/update_connectivity_info_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[UpdateConnectivityInfoResponse](amazon_iot_greengrass/models/update_connectivity_info_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdateConnectivityInfoErrorBody](amazon_iot_greengrass/errors/update_connectivity_info_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_iot_greengrass/models/validation_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_iot_greengrass/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_iot_greengrass/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_connectivity_info1(thing_name: str, *, body: GreengrassThingsConnectivityInfoRequestUpdateConnectivityInfo | GreengrassThingsConnectivityInfoRequestUpdateConnectivityInfoDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GreengrassUpdateConnectivityInfoResponse, UpdateConnectivityInfo1ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the connectivity information for the core. Any devices that belong to the group which has this core will receive this information in order to find the location of the core and connect to it.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.greengrass.with_raw_response.update_connectivity_info1("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GreengrassUpdateConnectivityInfoResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateConnectivityInfo1ErrorBody
```

**Async**

```python
result = await async_client.greengrass.with_raw_response.update_connectivity_info1("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GreengrassUpdateConnectivityInfoResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateConnectivityInfo1ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>thing_name</code> | <code>str</code> | The thing name. |
| <code>body</code> | <code>[GreengrassThingsConnectivityInfoRequestUpdateConnectivityInfo](amazon_iot_greengrass/models/greengrass_things_connectivity_info_request_update_connectivity_info.py) \| [GreengrassThingsConnectivityInfoRequestUpdateConnectivityInfoDict](amazon_iot_greengrass/models/greengrass_things_connectivity_info_request_update_connectivity_info.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_greengrass/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_greengrass/core/results.py)&#91;[GreengrassUpdateConnectivityInfoResponse](amazon_iot_greengrass/models/greengrass_update_connectivity_info_response.py), [UpdateConnectivityInfo1ErrorBody](amazon_iot_greengrass/errors/update_connectivity_info1_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GreengrassUpdateConnectivityInfoResponse](amazon_iot_greengrass/models/greengrass_update_connectivity_info_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdateConnectivityInfo1ErrorBody](amazon_iot_greengrass/errors/update_connectivity_info1_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_iot_greengrass/models/bad_request_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_iot_greengrass/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_iot_greengrass/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_connector_definition(connector_definition_id: str, *, body: GreengrassDefinitionConnectorsRequestUpdateConnectorDefinition | GreengrassDefinitionConnectorsRequestUpdateConnectorDefinitionDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], UpdateConnectorDefinitionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates a connector definition.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.greengrass.with_raw_response.update_connector_definition("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateConnectorDefinitionErrorBody
```

**Async**

```python
result = await async_client.greengrass.with_raw_response.update_connector_definition("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateConnectorDefinitionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>connector_definition_id</code> | <code>str</code> | The ID of the connector definition. |
| <code>body</code> | <code>[GreengrassDefinitionConnectorsRequestUpdateConnectorDefinition](amazon_iot_greengrass/models/greengrass_definition_connectors_request_update_connector_definition.py) \| [GreengrassDefinitionConnectorsRequestUpdateConnectorDefinitionDict](amazon_iot_greengrass/models/greengrass_definition_connectors_request_update_connector_definition.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_greengrass/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_greengrass/core/results.py)&#91;dict&#91;str, Any&#93;, [UpdateConnectorDefinitionErrorBody](amazon_iot_greengrass/errors/update_connector_definition_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[UpdateConnectorDefinitionErrorBody](amazon_iot_greengrass/errors/update_connector_definition_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_iot_greengrass/models/bad_request_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_iot_greengrass/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_core_definition(core_definition_id: str, *, body: GreengrassDefinitionCoresRequestUpdateCoreDefinition | GreengrassDefinitionCoresRequestUpdateCoreDefinitionDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], UpdateCoreDefinitionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates a core definition.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.greengrass.with_raw_response.update_core_definition("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateCoreDefinitionErrorBody
```

**Async**

```python
result = await async_client.greengrass.with_raw_response.update_core_definition("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateCoreDefinitionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>core_definition_id</code> | <code>str</code> | The ID of the core definition. |
| <code>body</code> | <code>[GreengrassDefinitionCoresRequestUpdateCoreDefinition](amazon_iot_greengrass/models/greengrass_definition_cores_request_update_core_definition.py) \| [GreengrassDefinitionCoresRequestUpdateCoreDefinitionDict](amazon_iot_greengrass/models/greengrass_definition_cores_request_update_core_definition.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_greengrass/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_greengrass/core/results.py)&#91;dict&#91;str, Any&#93;, [UpdateCoreDefinitionErrorBody](amazon_iot_greengrass/errors/update_core_definition_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[UpdateCoreDefinitionErrorBody](amazon_iot_greengrass/errors/update_core_definition_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_iot_greengrass/models/bad_request_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_iot_greengrass/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_device_definition(device_definition_id: str, *, body: GreengrassDefinitionDevicesRequestUpdateDeviceDefinition | GreengrassDefinitionDevicesRequestUpdateDeviceDefinitionDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], UpdateDeviceDefinitionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates a device definition.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.greengrass.with_raw_response.update_device_definition("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateDeviceDefinitionErrorBody
```

**Async**

```python
result = await async_client.greengrass.with_raw_response.update_device_definition("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateDeviceDefinitionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>device_definition_id</code> | <code>str</code> | The ID of the device definition. |
| <code>body</code> | <code>[GreengrassDefinitionDevicesRequestUpdateDeviceDefinition](amazon_iot_greengrass/models/greengrass_definition_devices_request_update_device_definition.py) \| [GreengrassDefinitionDevicesRequestUpdateDeviceDefinitionDict](amazon_iot_greengrass/models/greengrass_definition_devices_request_update_device_definition.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_greengrass/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_greengrass/core/results.py)&#91;dict&#91;str, Any&#93;, [UpdateDeviceDefinitionErrorBody](amazon_iot_greengrass/errors/update_device_definition_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[UpdateDeviceDefinitionErrorBody](amazon_iot_greengrass/errors/update_device_definition_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_iot_greengrass/models/bad_request_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_iot_greengrass/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_function_definition(function_definition_id: str, *, body: GreengrassDefinitionFunctionsRequestUpdateFunctionDefinition | GreengrassDefinitionFunctionsRequestUpdateFunctionDefinitionDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], UpdateFunctionDefinitionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates a Lambda function definition.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.greengrass.with_raw_response.update_function_definition("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateFunctionDefinitionErrorBody
```

**Async**

```python
result = await async_client.greengrass.with_raw_response.update_function_definition("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateFunctionDefinitionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>function_definition_id</code> | <code>str</code> | The ID of the Lambda function definition. |
| <code>body</code> | <code>[GreengrassDefinitionFunctionsRequestUpdateFunctionDefinition](amazon_iot_greengrass/models/greengrass_definition_functions_request_update_function_definition.py) \| [GreengrassDefinitionFunctionsRequestUpdateFunctionDefinitionDict](amazon_iot_greengrass/models/greengrass_definition_functions_request_update_function_definition.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_greengrass/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_greengrass/core/results.py)&#91;dict&#91;str, Any&#93;, [UpdateFunctionDefinitionErrorBody](amazon_iot_greengrass/errors/update_function_definition_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[UpdateFunctionDefinitionErrorBody](amazon_iot_greengrass/errors/update_function_definition_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_iot_greengrass/models/bad_request_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_iot_greengrass/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_group(group_id: str, *, body: GreengrassGroupsRequestUpdateGroup | GreengrassGroupsRequestUpdateGroupDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], UpdateGroupErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates a group.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.greengrass.with_raw_response.update_group("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateGroupErrorBody
```

**Async**

```python
result = await async_client.greengrass.with_raw_response.update_group("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateGroupErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>group_id</code> | <code>str</code> | The ID of the Greengrass group. |
| <code>body</code> | <code>[GreengrassGroupsRequestUpdateGroup](amazon_iot_greengrass/models/greengrass_groups_request_update_group.py) \| [GreengrassGroupsRequestUpdateGroupDict](amazon_iot_greengrass/models/greengrass_groups_request_update_group.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_greengrass/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_greengrass/core/results.py)&#91;dict&#91;str, Any&#93;, [UpdateGroupErrorBody](amazon_iot_greengrass/errors/update_group_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[UpdateGroupErrorBody](amazon_iot_greengrass/errors/update_group_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_iot_greengrass/models/bad_request_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_iot_greengrass/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_logger_definition(logger_definition_id: str, *, body: GreengrassDefinitionLoggersRequestUpdateLoggerDefinition | GreengrassDefinitionLoggersRequestUpdateLoggerDefinitionDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], UpdateLoggerDefinitionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates a logger definition.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.greengrass.with_raw_response.update_logger_definition("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateLoggerDefinitionErrorBody
```

**Async**

```python
result = await async_client.greengrass.with_raw_response.update_logger_definition("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateLoggerDefinitionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>logger_definition_id</code> | <code>str</code> | The ID of the logger definition. |
| <code>body</code> | <code>[GreengrassDefinitionLoggersRequestUpdateLoggerDefinition](amazon_iot_greengrass/models/greengrass_definition_loggers_request_update_logger_definition.py) \| [GreengrassDefinitionLoggersRequestUpdateLoggerDefinitionDict](amazon_iot_greengrass/models/greengrass_definition_loggers_request_update_logger_definition.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_greengrass/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_greengrass/core/results.py)&#91;dict&#91;str, Any&#93;, [UpdateLoggerDefinitionErrorBody](amazon_iot_greengrass/errors/update_logger_definition_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[UpdateLoggerDefinitionErrorBody](amazon_iot_greengrass/errors/update_logger_definition_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_iot_greengrass/models/bad_request_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_iot_greengrass/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_resource_definition(resource_definition_id: str, *, body: GreengrassDefinitionResourcesRequestUpdateResourceDefinition | GreengrassDefinitionResourcesRequestUpdateResourceDefinitionDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], UpdateResourceDefinitionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates a resource definition.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.greengrass.with_raw_response.update_resource_definition("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateResourceDefinitionErrorBody
```

**Async**

```python
result = await async_client.greengrass.with_raw_response.update_resource_definition("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateResourceDefinitionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>resource_definition_id</code> | <code>str</code> | The ID of the resource definition. |
| <code>body</code> | <code>[GreengrassDefinitionResourcesRequestUpdateResourceDefinition](amazon_iot_greengrass/models/greengrass_definition_resources_request_update_resource_definition.py) \| [GreengrassDefinitionResourcesRequestUpdateResourceDefinitionDict](amazon_iot_greengrass/models/greengrass_definition_resources_request_update_resource_definition.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_greengrass/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_greengrass/core/results.py)&#91;dict&#91;str, Any&#93;, [UpdateResourceDefinitionErrorBody](amazon_iot_greengrass/errors/update_resource_definition_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[UpdateResourceDefinitionErrorBody](amazon_iot_greengrass/errors/update_resource_definition_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_iot_greengrass/models/bad_request_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_iot_greengrass/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_subscription_definition(subscription_definition_id: str, *, body: GreengrassDefinitionSubscriptionsRequestUpdateSubscriptionDefinition | GreengrassDefinitionSubscriptionsRequestUpdateSubscriptionDefinitionDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], UpdateSubscriptionDefinitionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates a subscription definition.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.greengrass.with_raw_response.update_subscription_definition("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateSubscriptionDefinitionErrorBody
```

**Async**

```python
result = await async_client.greengrass.with_raw_response.update_subscription_definition("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateSubscriptionDefinitionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>subscription_definition_id</code> | <code>str</code> | The ID of the subscription definition. |
| <code>body</code> | <code>[GreengrassDefinitionSubscriptionsRequestUpdateSubscriptionDefinition](amazon_iot_greengrass/models/greengrass_definition_subscriptions_request_update_subscription_definition.py) \| [GreengrassDefinitionSubscriptionsRequestUpdateSubscriptionDefinitionDict](amazon_iot_greengrass/models/greengrass_definition_subscriptions_request_update_subscription_definition.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_greengrass/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_greengrass/core/results.py)&#91;dict&#91;str, Any&#93;, [UpdateSubscriptionDefinitionErrorBody](amazon_iot_greengrass/errors/update_subscription_definition_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[UpdateSubscriptionDefinitionErrorBody](amazon_iot_greengrass/errors/update_subscription_definition_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_iot_greengrass/models/bad_request_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_iot_greengrass/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Operations

> Source: [Operations](amazon_iot_greengrass/apis/operations.py)

<details>
<summary><code>def get_bulk_deployment_status(bulk_deployment_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetBulkDeploymentStatusResponse, GetBulkDeploymentStatusErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the status of a bulk deployment.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_bulk_deployment_status("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetBulkDeploymentStatusResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetBulkDeploymentStatusErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_bulk_deployment_status("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetBulkDeploymentStatusResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetBulkDeploymentStatusErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>bulk_deployment_id</code> | <code>str</code> | The ID of the bulk deployment. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_greengrass/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_greengrass/core/results.py)&#91;[GetBulkDeploymentStatusResponse](amazon_iot_greengrass/models/get_bulk_deployment_status_response.py), [GetBulkDeploymentStatusErrorBody](amazon_iot_greengrass/errors/get_bulk_deployment_status_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetBulkDeploymentStatusResponse](amazon_iot_greengrass/models/get_bulk_deployment_status_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetBulkDeploymentStatusErrorBody](amazon_iot_greengrass/errors/get_bulk_deployment_status_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_iot_greengrass/models/bad_request_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_iot_greengrass/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_deployment_status(deployment_id: str, group_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetDeploymentStatusResponse, GetDeploymentStatusErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the status of a deployment.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_deployment_status("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetDeploymentStatusResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetDeploymentStatusErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_deployment_status(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetDeploymentStatusResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetDeploymentStatusErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>deployment_id</code> | <code>str</code> | The ID of the deployment. |
| <code>group_id</code> | <code>str</code> | The ID of the Greengrass group. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_greengrass/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_greengrass/core/results.py)&#91;[GetDeploymentStatusResponse](amazon_iot_greengrass/models/get_deployment_status_response.py), [GetDeploymentStatusErrorBody](amazon_iot_greengrass/errors/get_deployment_status_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetDeploymentStatusResponse](amazon_iot_greengrass/models/get_deployment_status_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetDeploymentStatusErrorBody](amazon_iot_greengrass/errors/get_deployment_status_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_iot_greengrass/models/bad_request_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_iot_greengrass/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_thing_runtime_configuration(thing_name: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetThingRuntimeConfigurationResponse, GetThingRuntimeConfigurationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Get the runtime configuration of a thing.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_thing_runtime_configuration("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetThingRuntimeConfigurationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetThingRuntimeConfigurationErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_thing_runtime_configuration("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetThingRuntimeConfigurationResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetThingRuntimeConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>thing_name</code> | <code>str</code> | The thing name. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_greengrass/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_greengrass/core/results.py)&#91;[GetThingRuntimeConfigurationResponse](amazon_iot_greengrass/models/get_thing_runtime_configuration_response.py), [GetThingRuntimeConfigurationErrorBody](amazon_iot_greengrass/errors/get_thing_runtime_configuration_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetThingRuntimeConfigurationResponse](amazon_iot_greengrass/models/get_thing_runtime_configuration_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetThingRuntimeConfigurationErrorBody](amazon_iot_greengrass/errors/get_thing_runtime_configuration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_iot_greengrass/models/bad_request_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_iot_greengrass/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_iot_greengrass/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_bulk_deployment_detailed_reports(bulk_deployment_id: str, *, max_results: str | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListBulkDeploymentDetailedReportsResponse, ListBulkDeploymentDetailedReportsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets a paginated list of the deployments that have been started in a bulk deployment operation, and their current deployment status.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_bulk_deployment_detailed_reports("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListBulkDeploymentDetailedReportsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListBulkDeploymentDetailedReportsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_bulk_deployment_detailed_reports("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListBulkDeploymentDetailedReportsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListBulkDeploymentDetailedReportsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>bulk_deployment_id</code> | <code>str</code> | The ID of the bulk deployment. |
| <code>max_results</code> | <code>str \| None</code> | The maximum number of results to be returned per request.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | The token for the next set of results, or ''null'' if there are no additional results.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_greengrass/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_greengrass/core/results.py)&#91;[ListBulkDeploymentDetailedReportsResponse](amazon_iot_greengrass/models/list_bulk_deployment_detailed_reports_response.py), [ListBulkDeploymentDetailedReportsErrorBody](amazon_iot_greengrass/errors/list_bulk_deployment_detailed_reports_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListBulkDeploymentDetailedReportsResponse](amazon_iot_greengrass/models/list_bulk_deployment_detailed_reports_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListBulkDeploymentDetailedReportsErrorBody](amazon_iot_greengrass/errors/list_bulk_deployment_detailed_reports_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_iot_greengrass/models/bad_request_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_iot_greengrass/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def reset_deployments(group_id: str, *, x_amzn_client_token: str | None = None, body: GreengrassGroupsDeploymentsResetRequest | GreengrassGroupsDeploymentsResetRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ResetDeploymentsResponse, ResetDeploymentsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Resets a group's deployments.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.reset_deployments("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ResetDeploymentsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ResetDeploymentsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.reset_deployments("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ResetDeploymentsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ResetDeploymentsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>group_id</code> | <code>str</code> | The ID of the Greengrass group. |
| <code>x_amzn_client_token</code> | <code>str \| None</code> | A client token used to correlate requests and responses.<br>**Default**: <code>None</code> |
| <code>body</code> | <code>[GreengrassGroupsDeploymentsResetRequest](amazon_iot_greengrass/models/greengrass_groups_deployments_reset_request.py) \| [GreengrassGroupsDeploymentsResetRequestDict](amazon_iot_greengrass/models/greengrass_groups_deployments_reset_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_greengrass/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_greengrass/core/results.py)&#91;[ResetDeploymentsResponse](amazon_iot_greengrass/models/reset_deployments_response.py), [ResetDeploymentsErrorBody](amazon_iot_greengrass/errors/reset_deployments_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ResetDeploymentsResponse](amazon_iot_greengrass/models/reset_deployments_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ResetDeploymentsErrorBody](amazon_iot_greengrass/errors/reset_deployments_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_iot_greengrass/models/bad_request_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_iot_greengrass/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def stop_bulk_deployment(bulk_deployment_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], StopBulkDeploymentErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Stops the execution of a bulk deployment. This action returns a status of ''Stopping'' until the deployment is stopped. You cannot start a new bulk deployment while a previous deployment is in the ''Stopping'' state. This action doesn't rollback completed deployments or cancel pending deployments.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.stop_bulk_deployment("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StopBulkDeploymentErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.stop_bulk_deployment("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StopBulkDeploymentErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>bulk_deployment_id</code> | <code>str</code> | The ID of the bulk deployment. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_greengrass/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_greengrass/core/results.py)&#91;dict&#91;str, Any&#93;, [StopBulkDeploymentErrorBody](amazon_iot_greengrass/errors/stop_bulk_deployment_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[StopBulkDeploymentErrorBody](amazon_iot_greengrass/errors/stop_bulk_deployment_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_iot_greengrass/models/bad_request_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_iot_greengrass/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_thing_runtime_configuration(thing_name: str, *, body: GreengrassThingsRuntimeconfigRequest | GreengrassThingsRuntimeconfigRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], UpdateThingRuntimeConfigurationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the runtime configuration of a thing.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.update_thing_runtime_configuration("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateThingRuntimeConfigurationErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.update_thing_runtime_configuration("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateThingRuntimeConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>thing_name</code> | <code>str</code> | The thing name. |
| <code>body</code> | <code>[GreengrassThingsRuntimeconfigRequest](amazon_iot_greengrass/models/greengrass_things_runtimeconfig_request.py) \| [GreengrassThingsRuntimeconfigRequestDict](amazon_iot_greengrass/models/greengrass_things_runtimeconfig_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_greengrass/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_greengrass/core/results.py)&#91;dict&#91;str, Any&#93;, [UpdateThingRuntimeConfigurationErrorBody](amazon_iot_greengrass/errors/update_thing_runtime_configuration_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[UpdateThingRuntimeConfigurationErrorBody](amazon_iot_greengrass/errors/update_thing_runtime_configuration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_iot_greengrass/models/bad_request_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_iot_greengrass/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_iot_greengrass/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Role

> Source: [Role](amazon_iot_greengrass/apis/role.py)

<details>
<summary><code>def associate_role_to_group(group_id: str, *, body: GreengrassGroupsRoleRequest | GreengrassGroupsRoleRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[AssociateRoleToGroupResponse, AssociateRoleToGroupErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Associates a role with a group. Your Greengrass core will use the role to access AWS cloud services. The role's permissions should allow Greengrass core Lambda functions to perform actions against the cloud.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.role.with_raw_response.associate_role_to_group("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type AssociateRoleToGroupResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AssociateRoleToGroupErrorBody
```

**Async**

```python
result = await async_client.role.with_raw_response.associate_role_to_group("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type AssociateRoleToGroupResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AssociateRoleToGroupErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>group_id</code> | <code>str</code> | The ID of the Greengrass group. |
| <code>body</code> | <code>[GreengrassGroupsRoleRequest](amazon_iot_greengrass/models/greengrass_groups_role_request.py) \| [GreengrassGroupsRoleRequestDict](amazon_iot_greengrass/models/greengrass_groups_role_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_greengrass/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_greengrass/core/results.py)&#91;[AssociateRoleToGroupResponse](amazon_iot_greengrass/models/associate_role_to_group_response.py), [AssociateRoleToGroupErrorBody](amazon_iot_greengrass/errors/associate_role_to_group_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[AssociateRoleToGroupResponse](amazon_iot_greengrass/models/associate_role_to_group_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[AssociateRoleToGroupErrorBody](amazon_iot_greengrass/errors/associate_role_to_group_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_iot_greengrass/models/bad_request_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_iot_greengrass/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_iot_greengrass/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def disassociate_role_from_group(group_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DisassociateRoleFromGroupResponse, DisassociateRoleFromGroupErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Disassociates the role from a group.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.role.with_raw_response.disassociate_role_from_group("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DisassociateRoleFromGroupResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DisassociateRoleFromGroupErrorBody
```

**Async**

```python
result = await async_client.role.with_raw_response.disassociate_role_from_group("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DisassociateRoleFromGroupResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DisassociateRoleFromGroupErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>group_id</code> | <code>str</code> | The ID of the Greengrass group. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_greengrass/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_greengrass/core/results.py)&#91;[DisassociateRoleFromGroupResponse](amazon_iot_greengrass/models/disassociate_role_from_group_response.py), [DisassociateRoleFromGroupErrorBody](amazon_iot_greengrass/errors/disassociate_role_from_group_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DisassociateRoleFromGroupResponse](amazon_iot_greengrass/models/disassociate_role_from_group_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[DisassociateRoleFromGroupErrorBody](amazon_iot_greengrass/errors/disassociate_role_from_group_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_iot_greengrass/models/bad_request_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_iot_greengrass/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_iot_greengrass/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_associated_role(group_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetAssociatedRoleResponse, GetAssociatedRoleErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves the role associated with a particular group.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.role.with_raw_response.get_associated_role("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetAssociatedRoleResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetAssociatedRoleErrorBody
```

**Async**

```python
result = await async_client.role.with_raw_response.get_associated_role("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetAssociatedRoleResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetAssociatedRoleErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>group_id</code> | <code>str</code> | The ID of the Greengrass group. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_greengrass/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_greengrass/core/results.py)&#91;[GetAssociatedRoleResponse](amazon_iot_greengrass/models/get_associated_role_response.py), [GetAssociatedRoleErrorBody](amazon_iot_greengrass/errors/get_associated_role_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetAssociatedRoleResponse](amazon_iot_greengrass/models/get_associated_role_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetAssociatedRoleErrorBody](amazon_iot_greengrass/errors/get_associated_role_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_iot_greengrass/models/bad_request_exception.py)</code> |
| 500 | <code>[InternalServerErrorException](amazon_iot_greengrass/models/internal_server_error_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_iot_greengrass/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Tags

> Source: [Tags](amazon_iot_greengrass/apis/tags.py)

<details>
<summary><code>def list_tags_for_resource(resource_arn: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListTagsForResourceResponse, ListTagsForResourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves the list of tags for an IoT Greengrass resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.tags.with_raw_response.list_tags_for_resource("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListTagsForResourceResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTagsForResourceErrorBody
```

**Async**

```python
result = await async_client.tags.with_raw_response.list_tags_for_resource("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListTagsForResourceResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTagsForResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>resource_arn</code> | <code>str</code> | The ARN of the resource. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_greengrass/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_greengrass/core/results.py)&#91;[ListTagsForResourceResponse](amazon_iot_greengrass/models/list_tags_for_resource_response.py), [ListTagsForResourceErrorBody](amazon_iot_greengrass/errors/list_tags_for_resource_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListTagsForResourceResponse](amazon_iot_greengrass/models/list_tags_for_resource_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListTagsForResourceErrorBody](amazon_iot_greengrass/errors/list_tags_for_resource_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_iot_greengrass/models/validation_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_iot_greengrass/models/resource_not_found_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_iot_greengrass/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_iot_greengrass/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_tags_for_resource1(resource_arn: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GreengrassListTagsForResourceResponse, ListTagsForResource1ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves a list of resource tags for a resource arn.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.tags.with_raw_response.list_tags_for_resource1("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GreengrassListTagsForResourceResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTagsForResource1ErrorBody
```

**Async**

```python
result = await async_client.tags.with_raw_response.list_tags_for_resource1("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GreengrassListTagsForResourceResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTagsForResource1ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>resource_arn</code> | <code>str</code> | The Amazon Resource Name (ARN) of the resource. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_greengrass/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_greengrass/core/results.py)&#91;[GreengrassListTagsForResourceResponse](amazon_iot_greengrass/models/greengrass_list_tags_for_resource_response.py), [ListTagsForResource1ErrorBody](amazon_iot_greengrass/errors/list_tags_for_resource1_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GreengrassListTagsForResourceResponse](amazon_iot_greengrass/models/greengrass_list_tags_for_resource_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListTagsForResource1ErrorBody](amazon_iot_greengrass/errors/list_tags_for_resource1_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_iot_greengrass/models/bad_request_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_iot_greengrass/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def tag_resource(resource_arn: str, *, body: TagsRequest | TagsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], TagResourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Adds tags to an IoT Greengrass resource. If a tag already exists for the resource, this operation updates the tag's value.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.tags.with_raw_response.tag_resource("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TagResourceErrorBody
```

**Async**

```python
result = await async_client.tags.with_raw_response.tag_resource("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TagResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>resource_arn</code> | <code>str</code> | The ARN of the resource to tag. |
| <code>body</code> | <code>[TagsRequest](amazon_iot_greengrass/models/tags_request.py) \| [TagsRequestDict](amazon_iot_greengrass/models/tags_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_greengrass/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_greengrass/core/results.py)&#91;dict&#91;str, Any&#93;, [TagResourceErrorBody](amazon_iot_greengrass/errors/tag_resource_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[TagResourceErrorBody](amazon_iot_greengrass/errors/tag_resource_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_iot_greengrass/models/validation_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_iot_greengrass/models/resource_not_found_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_iot_greengrass/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_iot_greengrass/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def tag_resource1(resource_arn: str, *, body: GreengrassListTagsForResourceResponse | GreengrassListTagsForResourceResponseDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[str, TagResource1ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Adds tags to a Greengrass resource. Valid resources are 'Group', 'ConnectorDefinition', 'CoreDefinition', 'DeviceDefinition', 'FunctionDefinition', 'LoggerDefinition', 'SubscriptionDefinition', 'ResourceDefinition', and 'BulkDeployment'.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.tags.with_raw_response.tag_resource1("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TagResource1ErrorBody
```

**Async**

```python
result = await async_client.tags.with_raw_response.tag_resource1("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TagResource1ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>resource_arn</code> | <code>str</code> | The Amazon Resource Name (ARN) of the resource. |
| <code>body</code> | <code>[GreengrassListTagsForResourceResponse](amazon_iot_greengrass/models/greengrass_list_tags_for_resource_response.py) \| [GreengrassListTagsForResourceResponseDict](amazon_iot_greengrass/models/greengrass_list_tags_for_resource_response.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_greengrass/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_greengrass/core/results.py)&#91;str, [TagResource1ErrorBody](amazon_iot_greengrass/errors/tag_resource1_error.py)&#93;</code>

**On `Success`**: `payload` is <code>str</code> -- Success

**On `Failure`**: `error` is <code>[TagResource1ErrorBody](amazon_iot_greengrass/errors/tag_resource1_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_iot_greengrass/models/bad_request_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_iot_greengrass/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def untag_resource(resource_arn: str, tag_keys: list[str], *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], UntagResourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Removes a tag from an IoT Greengrass resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.tags.with_raw_response.untag_resource("some example string", ["some example string"])
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UntagResourceErrorBody
```

**Async**

```python
result = await async_client.tags.with_raw_response.untag_resource("some example string", ["some example string"])
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UntagResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>resource_arn</code> | <code>str</code> | The ARN of the resource to untag. |
| <code>tag_keys</code> | <code>list&#91;str&#93;</code> | A list of keys for tags to remove from the resource. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_greengrass/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_greengrass/core/results.py)&#91;dict&#91;str, Any&#93;, [UntagResourceErrorBody](amazon_iot_greengrass/errors/untag_resource_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[UntagResourceErrorBody](amazon_iot_greengrass/errors/untag_resource_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_iot_greengrass/models/validation_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_iot_greengrass/models/resource_not_found_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_iot_greengrass/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_iot_greengrass/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def untag_resource1(resource_arn: str, tag_keys: list[str], *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[str, UntagResource1ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Remove resource tags from a Greengrass Resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.tags.with_raw_response.untag_resource1("some example string", ["some example string"])
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UntagResource1ErrorBody
```

**Async**

```python
result = await async_client.tags.with_raw_response.untag_resource1("some example string", ["some example string"])
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UntagResource1ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>resource_arn</code> | <code>str</code> | The Amazon Resource Name (ARN) of the resource. |
| <code>tag_keys</code> | <code>list&#91;str&#93;</code> | An array of tag keys to delete |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_greengrass/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_greengrass/core/results.py)&#91;str, [UntagResource1ErrorBody](amazon_iot_greengrass/errors/untag_resource1_error.py)&#93;</code>

**On `Success`**: `payload` is <code>str</code> -- Success

**On `Failure`**: `error` is <code>[UntagResource1ErrorBody](amazon_iot_greengrass/errors/untag_resource1_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_iot_greengrass/models/bad_request_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_iot_greengrass/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Versions

> Source: [Versions](amazon_iot_greengrass/apis/versions.py)

<details>
<summary><code>def create_connector_definition_version(connector_definition_id: str, *, x_amzn_client_token: str | None = None, body: ConnectorDefinitionVersion | ConnectorDefinitionVersionDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateConnectorDefinitionVersionResponse, CreateConnectorDefinitionVersionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a version of a connector definition which has already been defined.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.versions.with_raw_response.create_connector_definition_version("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateConnectorDefinitionVersionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateConnectorDefinitionVersionErrorBody
```

**Async**

```python
result = await async_client.versions.with_raw_response.create_connector_definition_version("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateConnectorDefinitionVersionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateConnectorDefinitionVersionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>connector_definition_id</code> | <code>str</code> | The ID of the connector definition. |
| <code>x_amzn_client_token</code> | <code>str \| None</code> | A client token used to correlate requests and responses.<br>**Default**: <code>None</code> |
| <code>body</code> | <code>[ConnectorDefinitionVersion](amazon_iot_greengrass/models/connector_definition_version.py) \| [ConnectorDefinitionVersionDict](amazon_iot_greengrass/models/connector_definition_version.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_greengrass/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_greengrass/core/results.py)&#91;[CreateConnectorDefinitionVersionResponse](amazon_iot_greengrass/models/create_connector_definition_version_response.py), [CreateConnectorDefinitionVersionErrorBody](amazon_iot_greengrass/errors/create_connector_definition_version_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateConnectorDefinitionVersionResponse](amazon_iot_greengrass/models/create_connector_definition_version_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateConnectorDefinitionVersionErrorBody](amazon_iot_greengrass/errors/create_connector_definition_version_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_iot_greengrass/models/bad_request_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_iot_greengrass/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_core_definition_version(core_definition_id: str, *, x_amzn_client_token: str | None = None, body: CoreDefinitionVersion | CoreDefinitionVersionDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateCoreDefinitionVersionResponse, CreateCoreDefinitionVersionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a version of a core definition that has already been defined. Greengrass groups must each contain exactly one Greengrass core.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.versions.with_raw_response.create_core_definition_version("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateCoreDefinitionVersionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateCoreDefinitionVersionErrorBody
```

**Async**

```python
result = await async_client.versions.with_raw_response.create_core_definition_version("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateCoreDefinitionVersionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateCoreDefinitionVersionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>core_definition_id</code> | <code>str</code> | The ID of the core definition. |
| <code>x_amzn_client_token</code> | <code>str \| None</code> | A client token used to correlate requests and responses.<br>**Default**: <code>None</code> |
| <code>body</code> | <code>[CoreDefinitionVersion](amazon_iot_greengrass/models/core_definition_version.py) \| [CoreDefinitionVersionDict](amazon_iot_greengrass/models/core_definition_version.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_greengrass/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_greengrass/core/results.py)&#91;[CreateCoreDefinitionVersionResponse](amazon_iot_greengrass/models/create_core_definition_version_response.py), [CreateCoreDefinitionVersionErrorBody](amazon_iot_greengrass/errors/create_core_definition_version_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateCoreDefinitionVersionResponse](amazon_iot_greengrass/models/create_core_definition_version_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateCoreDefinitionVersionErrorBody](amazon_iot_greengrass/errors/create_core_definition_version_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_iot_greengrass/models/bad_request_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_iot_greengrass/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_device_definition_version(device_definition_id: str, *, x_amzn_client_token: str | None = None, body: DeviceDefinitionVersion | DeviceDefinitionVersionDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateDeviceDefinitionVersionResponse, CreateDeviceDefinitionVersionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a version of a device definition that has already been defined.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.versions.with_raw_response.create_device_definition_version("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateDeviceDefinitionVersionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateDeviceDefinitionVersionErrorBody
```

**Async**

```python
result = await async_client.versions.with_raw_response.create_device_definition_version("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateDeviceDefinitionVersionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateDeviceDefinitionVersionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>device_definition_id</code> | <code>str</code> | The ID of the device definition. |
| <code>x_amzn_client_token</code> | <code>str \| None</code> | A client token used to correlate requests and responses.<br>**Default**: <code>None</code> |
| <code>body</code> | <code>[DeviceDefinitionVersion](amazon_iot_greengrass/models/device_definition_version.py) \| [DeviceDefinitionVersionDict](amazon_iot_greengrass/models/device_definition_version.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_greengrass/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_greengrass/core/results.py)&#91;[CreateDeviceDefinitionVersionResponse](amazon_iot_greengrass/models/create_device_definition_version_response.py), [CreateDeviceDefinitionVersionErrorBody](amazon_iot_greengrass/errors/create_device_definition_version_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateDeviceDefinitionVersionResponse](amazon_iot_greengrass/models/create_device_definition_version_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateDeviceDefinitionVersionErrorBody](amazon_iot_greengrass/errors/create_device_definition_version_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_iot_greengrass/models/bad_request_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_iot_greengrass/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_function_definition_version(function_definition_id: str, *, x_amzn_client_token: str | None = None, body: FunctionDefinitionVersion | FunctionDefinitionVersionDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateFunctionDefinitionVersionResponse, CreateFunctionDefinitionVersionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a version of a Lambda function definition that has already been defined.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.versions.with_raw_response.create_function_definition_version("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateFunctionDefinitionVersionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateFunctionDefinitionVersionErrorBody
```

**Async**

```python
result = await async_client.versions.with_raw_response.create_function_definition_version("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateFunctionDefinitionVersionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateFunctionDefinitionVersionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>function_definition_id</code> | <code>str</code> | The ID of the Lambda function definition. |
| <code>x_amzn_client_token</code> | <code>str \| None</code> | A client token used to correlate requests and responses.<br>**Default**: <code>None</code> |
| <code>body</code> | <code>[FunctionDefinitionVersion](amazon_iot_greengrass/models/function_definition_version.py) \| [FunctionDefinitionVersionDict](amazon_iot_greengrass/models/function_definition_version.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_greengrass/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_greengrass/core/results.py)&#91;[CreateFunctionDefinitionVersionResponse](amazon_iot_greengrass/models/create_function_definition_version_response.py), [CreateFunctionDefinitionVersionErrorBody](amazon_iot_greengrass/errors/create_function_definition_version_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateFunctionDefinitionVersionResponse](amazon_iot_greengrass/models/create_function_definition_version_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateFunctionDefinitionVersionErrorBody](amazon_iot_greengrass/errors/create_function_definition_version_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_iot_greengrass/models/bad_request_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_iot_greengrass/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_group_version(group_id: str, *, x_amzn_client_token: str | None = None, body: GroupVersion | GroupVersionDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateGroupVersionResponse, CreateGroupVersionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a version of a group which has already been defined.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.versions.with_raw_response.create_group_version("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateGroupVersionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateGroupVersionErrorBody
```

**Async**

```python
result = await async_client.versions.with_raw_response.create_group_version("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateGroupVersionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateGroupVersionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>group_id</code> | <code>str</code> | The ID of the Greengrass group. |
| <code>x_amzn_client_token</code> | <code>str \| None</code> | A client token used to correlate requests and responses.<br>**Default**: <code>None</code> |
| <code>body</code> | <code>[GroupVersion](amazon_iot_greengrass/models/group_version.py) \| [GroupVersionDict](amazon_iot_greengrass/models/group_version.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_greengrass/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_greengrass/core/results.py)&#91;[CreateGroupVersionResponse](amazon_iot_greengrass/models/create_group_version_response.py), [CreateGroupVersionErrorBody](amazon_iot_greengrass/errors/create_group_version_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateGroupVersionResponse](amazon_iot_greengrass/models/create_group_version_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateGroupVersionErrorBody](amazon_iot_greengrass/errors/create_group_version_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_iot_greengrass/models/bad_request_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_iot_greengrass/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_logger_definition_version(logger_definition_id: str, *, x_amzn_client_token: str | None = None, body: LoggerDefinitionVersion | LoggerDefinitionVersionDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateLoggerDefinitionVersionResponse, CreateLoggerDefinitionVersionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a version of a logger definition that has already been defined.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.versions.with_raw_response.create_logger_definition_version("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateLoggerDefinitionVersionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateLoggerDefinitionVersionErrorBody
```

**Async**

```python
result = await async_client.versions.with_raw_response.create_logger_definition_version("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateLoggerDefinitionVersionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateLoggerDefinitionVersionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>logger_definition_id</code> | <code>str</code> | The ID of the logger definition. |
| <code>x_amzn_client_token</code> | <code>str \| None</code> | A client token used to correlate requests and responses.<br>**Default**: <code>None</code> |
| <code>body</code> | <code>[LoggerDefinitionVersion](amazon_iot_greengrass/models/logger_definition_version.py) \| [LoggerDefinitionVersionDict](amazon_iot_greengrass/models/logger_definition_version.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_greengrass/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_greengrass/core/results.py)&#91;[CreateLoggerDefinitionVersionResponse](amazon_iot_greengrass/models/create_logger_definition_version_response.py), [CreateLoggerDefinitionVersionErrorBody](amazon_iot_greengrass/errors/create_logger_definition_version_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateLoggerDefinitionVersionResponse](amazon_iot_greengrass/models/create_logger_definition_version_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateLoggerDefinitionVersionErrorBody](amazon_iot_greengrass/errors/create_logger_definition_version_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_iot_greengrass/models/bad_request_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_iot_greengrass/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_resource_definition_version(resource_definition_id: str, *, x_amzn_client_token: str | None = None, body: ResourceDefinitionVersion | ResourceDefinitionVersionDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateResourceDefinitionVersionResponse, CreateResourceDefinitionVersionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a version of a resource definition that has already been defined.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.versions.with_raw_response.create_resource_definition_version("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateResourceDefinitionVersionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateResourceDefinitionVersionErrorBody
```

**Async**

```python
result = await async_client.versions.with_raw_response.create_resource_definition_version("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateResourceDefinitionVersionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateResourceDefinitionVersionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>resource_definition_id</code> | <code>str</code> | The ID of the resource definition. |
| <code>x_amzn_client_token</code> | <code>str \| None</code> | A client token used to correlate requests and responses.<br>**Default**: <code>None</code> |
| <code>body</code> | <code>[ResourceDefinitionVersion](amazon_iot_greengrass/models/resource_definition_version.py) \| [ResourceDefinitionVersionDict](amazon_iot_greengrass/models/resource_definition_version.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_greengrass/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_greengrass/core/results.py)&#91;[CreateResourceDefinitionVersionResponse](amazon_iot_greengrass/models/create_resource_definition_version_response.py), [CreateResourceDefinitionVersionErrorBody](amazon_iot_greengrass/errors/create_resource_definition_version_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateResourceDefinitionVersionResponse](amazon_iot_greengrass/models/create_resource_definition_version_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateResourceDefinitionVersionErrorBody](amazon_iot_greengrass/errors/create_resource_definition_version_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_iot_greengrass/models/bad_request_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_iot_greengrass/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_subscription_definition_version(subscription_definition_id: str, *, x_amzn_client_token: str | None = None, body: SubscriptionDefinitionVersion | SubscriptionDefinitionVersionDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateSubscriptionDefinitionVersionResponse, CreateSubscriptionDefinitionVersionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a version of a subscription definition which has already been defined.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.versions.with_raw_response.create_subscription_definition_version("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateSubscriptionDefinitionVersionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateSubscriptionDefinitionVersionErrorBody
```

**Async**

```python
result = await async_client.versions.with_raw_response.create_subscription_definition_version("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateSubscriptionDefinitionVersionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateSubscriptionDefinitionVersionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>subscription_definition_id</code> | <code>str</code> | The ID of the subscription definition. |
| <code>x_amzn_client_token</code> | <code>str \| None</code> | A client token used to correlate requests and responses.<br>**Default**: <code>None</code> |
| <code>body</code> | <code>[SubscriptionDefinitionVersion](amazon_iot_greengrass/models/subscription_definition_version.py) \| [SubscriptionDefinitionVersionDict](amazon_iot_greengrass/models/subscription_definition_version.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_greengrass/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_greengrass/core/results.py)&#91;[CreateSubscriptionDefinitionVersionResponse](amazon_iot_greengrass/models/create_subscription_definition_version_response.py), [CreateSubscriptionDefinitionVersionErrorBody](amazon_iot_greengrass/errors/create_subscription_definition_version_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateSubscriptionDefinitionVersionResponse](amazon_iot_greengrass/models/create_subscription_definition_version_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateSubscriptionDefinitionVersionErrorBody](amazon_iot_greengrass/errors/create_subscription_definition_version_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_iot_greengrass/models/bad_request_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_iot_greengrass/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_connector_definition_version(connector_definition_id: str, connector_definition_version_id: str, *, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetConnectorDefinitionVersionResponse, GetConnectorDefinitionVersionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves information about a connector definition version, including the connectors that the version contains. Connectors are prebuilt modules that interact with local infrastructure, device protocols, AWS, and other cloud services.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.versions.with_raw_response.get_connector_definition_version(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetConnectorDefinitionVersionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetConnectorDefinitionVersionErrorBody
```

**Async**

```python
result = await async_client.versions.with_raw_response.get_connector_definition_version(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetConnectorDefinitionVersionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetConnectorDefinitionVersionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>connector_definition_id</code> | <code>str</code> | The ID of the connector definition. |
| <code>connector_definition_version_id</code> | <code>str</code> | The ID of the connector definition version. This value maps to the ''Version'' property of the corresponding ''VersionInformation'' object, which is returned by ''ListConnectorDefinitionVersions'' requests. If the version is the last one that was associated with a connector definition, the value also maps to the ''LatestVersion'' property of the corresponding ''DefinitionInformation'' object. |
| <code>next_token</code> | <code>str \| None</code> | The token for the next set of results, or ''null'' if there are no additional results.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_greengrass/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_greengrass/core/results.py)&#91;[GetConnectorDefinitionVersionResponse](amazon_iot_greengrass/models/get_connector_definition_version_response.py), [GetConnectorDefinitionVersionErrorBody](amazon_iot_greengrass/errors/get_connector_definition_version_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetConnectorDefinitionVersionResponse](amazon_iot_greengrass/models/get_connector_definition_version_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetConnectorDefinitionVersionErrorBody](amazon_iot_greengrass/errors/get_connector_definition_version_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_iot_greengrass/models/bad_request_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_iot_greengrass/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_core_definition_version(core_definition_id: str, core_definition_version_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetCoreDefinitionVersionResponse, GetCoreDefinitionVersionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves information about a core definition version.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.versions.with_raw_response.get_core_definition_version("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetCoreDefinitionVersionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetCoreDefinitionVersionErrorBody
```

**Async**

```python
result = await async_client.versions.with_raw_response.get_core_definition_version(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetCoreDefinitionVersionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetCoreDefinitionVersionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>core_definition_id</code> | <code>str</code> | The ID of the core definition. |
| <code>core_definition_version_id</code> | <code>str</code> | The ID of the core definition version. This value maps to the ''Version'' property of the corresponding ''VersionInformation'' object, which is returned by ''ListCoreDefinitionVersions'' requests. If the version is the last one that was associated with a core definition, the value also maps to the ''LatestVersion'' property of the corresponding ''DefinitionInformation'' object. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_greengrass/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_greengrass/core/results.py)&#91;[GetCoreDefinitionVersionResponse](amazon_iot_greengrass/models/get_core_definition_version_response.py), [GetCoreDefinitionVersionErrorBody](amazon_iot_greengrass/errors/get_core_definition_version_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetCoreDefinitionVersionResponse](amazon_iot_greengrass/models/get_core_definition_version_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetCoreDefinitionVersionErrorBody](amazon_iot_greengrass/errors/get_core_definition_version_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_iot_greengrass/models/bad_request_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_iot_greengrass/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_device_definition_version(device_definition_id: str, device_definition_version_id: str, *, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetDeviceDefinitionVersionResponse, GetDeviceDefinitionVersionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves information about a device definition version.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.versions.with_raw_response.get_device_definition_version("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetDeviceDefinitionVersionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetDeviceDefinitionVersionErrorBody
```

**Async**

```python
result = await async_client.versions.with_raw_response.get_device_definition_version(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetDeviceDefinitionVersionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetDeviceDefinitionVersionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>device_definition_id</code> | <code>str</code> | The ID of the device definition. |
| <code>device_definition_version_id</code> | <code>str</code> | The ID of the device definition version. This value maps to the ''Version'' property of the corresponding ''VersionInformation'' object, which is returned by ''ListDeviceDefinitionVersions'' requests. If the version is the last one that was associated with a device definition, the value also maps to the ''LatestVersion'' property of the corresponding ''DefinitionInformation'' object. |
| <code>next_token</code> | <code>str \| None</code> | The token for the next set of results, or ''null'' if there are no additional results.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_greengrass/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_greengrass/core/results.py)&#91;[GetDeviceDefinitionVersionResponse](amazon_iot_greengrass/models/get_device_definition_version_response.py), [GetDeviceDefinitionVersionErrorBody](amazon_iot_greengrass/errors/get_device_definition_version_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetDeviceDefinitionVersionResponse](amazon_iot_greengrass/models/get_device_definition_version_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetDeviceDefinitionVersionErrorBody](amazon_iot_greengrass/errors/get_device_definition_version_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_iot_greengrass/models/bad_request_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_iot_greengrass/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_function_definition_version(function_definition_id: str, function_definition_version_id: str, *, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetFunctionDefinitionVersionResponse, GetFunctionDefinitionVersionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves information about a Lambda function definition version, including which Lambda functions are included in the version and their configurations.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.versions.with_raw_response.get_function_definition_version("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetFunctionDefinitionVersionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetFunctionDefinitionVersionErrorBody
```

**Async**

```python
result = await async_client.versions.with_raw_response.get_function_definition_version(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetFunctionDefinitionVersionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetFunctionDefinitionVersionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>function_definition_id</code> | <code>str</code> | The ID of the Lambda function definition. |
| <code>function_definition_version_id</code> | <code>str</code> | The ID of the function definition version. This value maps to the ''Version'' property of the corresponding ''VersionInformation'' object, which is returned by ''ListFunctionDefinitionVersions'' requests. If the version is the last one that was associated with a function definition, the value also maps to the ''LatestVersion'' property of the corresponding ''DefinitionInformation'' object. |
| <code>next_token</code> | <code>str \| None</code> | The token for the next set of results, or ''null'' if there are no additional results.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_greengrass/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_greengrass/core/results.py)&#91;[GetFunctionDefinitionVersionResponse](amazon_iot_greengrass/models/get_function_definition_version_response.py), [GetFunctionDefinitionVersionErrorBody](amazon_iot_greengrass/errors/get_function_definition_version_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetFunctionDefinitionVersionResponse](amazon_iot_greengrass/models/get_function_definition_version_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetFunctionDefinitionVersionErrorBody](amazon_iot_greengrass/errors/get_function_definition_version_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_iot_greengrass/models/bad_request_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_iot_greengrass/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_group_version(group_id: str, group_version_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetGroupVersionResponse, GetGroupVersionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves information about a group version.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.versions.with_raw_response.get_group_version("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetGroupVersionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetGroupVersionErrorBody
```

**Async**

```python
result = await async_client.versions.with_raw_response.get_group_version("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetGroupVersionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetGroupVersionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>group_id</code> | <code>str</code> | The ID of the Greengrass group. |
| <code>group_version_id</code> | <code>str</code> | The ID of the group version. This value maps to the ''Version'' property of the corresponding ''VersionInformation'' object, which is returned by ''ListGroupVersions'' requests. If the version is the last one that was associated with a group, the value also maps to the ''LatestVersion'' property of the corresponding ''GroupInformation'' object. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_greengrass/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_greengrass/core/results.py)&#91;[GetGroupVersionResponse](amazon_iot_greengrass/models/get_group_version_response.py), [GetGroupVersionErrorBody](amazon_iot_greengrass/errors/get_group_version_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetGroupVersionResponse](amazon_iot_greengrass/models/get_group_version_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetGroupVersionErrorBody](amazon_iot_greengrass/errors/get_group_version_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_iot_greengrass/models/bad_request_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_iot_greengrass/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_logger_definition_version(logger_definition_id: str, logger_definition_version_id: str, *, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetLoggerDefinitionVersionResponse, GetLoggerDefinitionVersionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves information about a logger definition version.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.versions.with_raw_response.get_logger_definition_version("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetLoggerDefinitionVersionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetLoggerDefinitionVersionErrorBody
```

**Async**

```python
result = await async_client.versions.with_raw_response.get_logger_definition_version(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetLoggerDefinitionVersionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetLoggerDefinitionVersionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>logger_definition_id</code> | <code>str</code> | The ID of the logger definition. |
| <code>logger_definition_version_id</code> | <code>str</code> | The ID of the logger definition version. This value maps to the ''Version'' property of the corresponding ''VersionInformation'' object, which is returned by ''ListLoggerDefinitionVersions'' requests. If the version is the last one that was associated with a logger definition, the value also maps to the ''LatestVersion'' property of the corresponding ''DefinitionInformation'' object. |
| <code>next_token</code> | <code>str \| None</code> | The token for the next set of results, or ''null'' if there are no additional results.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_greengrass/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_greengrass/core/results.py)&#91;[GetLoggerDefinitionVersionResponse](amazon_iot_greengrass/models/get_logger_definition_version_response.py), [GetLoggerDefinitionVersionErrorBody](amazon_iot_greengrass/errors/get_logger_definition_version_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetLoggerDefinitionVersionResponse](amazon_iot_greengrass/models/get_logger_definition_version_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetLoggerDefinitionVersionErrorBody](amazon_iot_greengrass/errors/get_logger_definition_version_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_iot_greengrass/models/bad_request_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_iot_greengrass/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_resource_definition_version(resource_definition_id: str, resource_definition_version_id: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetResourceDefinitionVersionResponse, GetResourceDefinitionVersionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves information about a resource definition version, including which resources are included in the version.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.versions.with_raw_response.get_resource_definition_version("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetResourceDefinitionVersionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetResourceDefinitionVersionErrorBody
```

**Async**

```python
result = await async_client.versions.with_raw_response.get_resource_definition_version(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetResourceDefinitionVersionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetResourceDefinitionVersionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>resource_definition_id</code> | <code>str</code> | The ID of the resource definition. |
| <code>resource_definition_version_id</code> | <code>str</code> | The ID of the resource definition version. This value maps to the ''Version'' property of the corresponding ''VersionInformation'' object, which is returned by ''ListResourceDefinitionVersions'' requests. If the version is the last one that was associated with a resource definition, the value also maps to the ''LatestVersion'' property of the corresponding ''DefinitionInformation'' object. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_greengrass/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_greengrass/core/results.py)&#91;[GetResourceDefinitionVersionResponse](amazon_iot_greengrass/models/get_resource_definition_version_response.py), [GetResourceDefinitionVersionErrorBody](amazon_iot_greengrass/errors/get_resource_definition_version_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetResourceDefinitionVersionResponse](amazon_iot_greengrass/models/get_resource_definition_version_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetResourceDefinitionVersionErrorBody](amazon_iot_greengrass/errors/get_resource_definition_version_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_iot_greengrass/models/bad_request_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_iot_greengrass/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_subscription_definition_version(subscription_definition_id: str, subscription_definition_version_id: str, *, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetSubscriptionDefinitionVersionResponse, GetSubscriptionDefinitionVersionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves information about a subscription definition version.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.versions.with_raw_response.get_subscription_definition_version(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetSubscriptionDefinitionVersionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetSubscriptionDefinitionVersionErrorBody
```

**Async**

```python
result = await async_client.versions.with_raw_response.get_subscription_definition_version(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetSubscriptionDefinitionVersionResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetSubscriptionDefinitionVersionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>subscription_definition_id</code> | <code>str</code> | The ID of the subscription definition. |
| <code>subscription_definition_version_id</code> | <code>str</code> | The ID of the subscription definition version. This value maps to the ''Version'' property of the corresponding ''VersionInformation'' object, which is returned by ''ListSubscriptionDefinitionVersions'' requests. If the version is the last one that was associated with a subscription definition, the value also maps to the ''LatestVersion'' property of the corresponding ''DefinitionInformation'' object. |
| <code>next_token</code> | <code>str \| None</code> | The token for the next set of results, or ''null'' if there are no additional results.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_greengrass/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_greengrass/core/results.py)&#91;[GetSubscriptionDefinitionVersionResponse](amazon_iot_greengrass/models/get_subscription_definition_version_response.py), [GetSubscriptionDefinitionVersionErrorBody](amazon_iot_greengrass/errors/get_subscription_definition_version_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetSubscriptionDefinitionVersionResponse](amazon_iot_greengrass/models/get_subscription_definition_version_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetSubscriptionDefinitionVersionErrorBody](amazon_iot_greengrass/errors/get_subscription_definition_version_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_iot_greengrass/models/bad_request_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_iot_greengrass/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_component_versions2(arn: str, *, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListComponentVersionsResponse, ListComponentVersions2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves a paginated list of all versions for a component. Greater versions are listed first.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.versions.with_raw_response.list_component_versions2("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListComponentVersionsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListComponentVersions2ErrorBody
```

**Async**

```python
result = await async_client.versions.with_raw_response.list_component_versions2("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListComponentVersionsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListComponentVersions2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>arn</code> | <code>str</code> | The ARN of the component. |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of results to be returned per paginated request.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | The token to be used for the next set of paginated results.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_greengrass/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_greengrass/core/results.py)&#91;[ListComponentVersionsResponse](amazon_iot_greengrass/models/list_component_versions_response.py), [ListComponentVersions2ErrorBody](amazon_iot_greengrass/errors/list_component_versions2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListComponentVersionsResponse](amazon_iot_greengrass/models/list_component_versions_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListComponentVersions2ErrorBody](amazon_iot_greengrass/errors/list_component_versions2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_iot_greengrass/models/validation_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_iot_greengrass/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_iot_greengrass/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_iot_greengrass/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_iot_greengrass/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_iot_greengrass/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_connector_definition_versions(connector_definition_id: str, *, max_results: str | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListConnectorDefinitionVersionsResponse, ListConnectorDefinitionVersionsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the versions of a connector definition, which are containers for connectors. Connectors run on the Greengrass core and contain built-in integration with local infrastructure, device protocols, AWS, and other cloud services.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.versions.with_raw_response.list_connector_definition_versions("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListConnectorDefinitionVersionsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListConnectorDefinitionVersionsErrorBody
```

**Async**

```python
result = await async_client.versions.with_raw_response.list_connector_definition_versions("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListConnectorDefinitionVersionsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListConnectorDefinitionVersionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>connector_definition_id</code> | <code>str</code> | The ID of the connector definition. |
| <code>max_results</code> | <code>str \| None</code> | The maximum number of results to be returned per request.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | The token for the next set of results, or ''null'' if there are no additional results.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_greengrass/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_greengrass/core/results.py)&#91;[ListConnectorDefinitionVersionsResponse](amazon_iot_greengrass/models/list_connector_definition_versions_response.py), [ListConnectorDefinitionVersionsErrorBody](amazon_iot_greengrass/errors/list_connector_definition_versions_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListConnectorDefinitionVersionsResponse](amazon_iot_greengrass/models/list_connector_definition_versions_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListConnectorDefinitionVersionsErrorBody](amazon_iot_greengrass/errors/list_connector_definition_versions_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_iot_greengrass/models/bad_request_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_iot_greengrass/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_core_definition_versions(core_definition_id: str, *, max_results: str | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListCoreDefinitionVersionsResponse, ListCoreDefinitionVersionsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the versions of a core definition.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.versions.with_raw_response.list_core_definition_versions("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListCoreDefinitionVersionsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListCoreDefinitionVersionsErrorBody
```

**Async**

```python
result = await async_client.versions.with_raw_response.list_core_definition_versions("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListCoreDefinitionVersionsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListCoreDefinitionVersionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>core_definition_id</code> | <code>str</code> | The ID of the core definition. |
| <code>max_results</code> | <code>str \| None</code> | The maximum number of results to be returned per request.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | The token for the next set of results, or ''null'' if there are no additional results.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_greengrass/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_greengrass/core/results.py)&#91;[ListCoreDefinitionVersionsResponse](amazon_iot_greengrass/models/list_core_definition_versions_response.py), [ListCoreDefinitionVersionsErrorBody](amazon_iot_greengrass/errors/list_core_definition_versions_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListCoreDefinitionVersionsResponse](amazon_iot_greengrass/models/list_core_definition_versions_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListCoreDefinitionVersionsErrorBody](amazon_iot_greengrass/errors/list_core_definition_versions_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_iot_greengrass/models/bad_request_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_iot_greengrass/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_device_definition_versions(device_definition_id: str, *, max_results: str | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListDeviceDefinitionVersionsResponse, ListDeviceDefinitionVersionsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the versions of a device definition.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.versions.with_raw_response.list_device_definition_versions("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListDeviceDefinitionVersionsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListDeviceDefinitionVersionsErrorBody
```

**Async**

```python
result = await async_client.versions.with_raw_response.list_device_definition_versions("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListDeviceDefinitionVersionsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListDeviceDefinitionVersionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>device_definition_id</code> | <code>str</code> | The ID of the device definition. |
| <code>max_results</code> | <code>str \| None</code> | The maximum number of results to be returned per request.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | The token for the next set of results, or ''null'' if there are no additional results.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_greengrass/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_greengrass/core/results.py)&#91;[ListDeviceDefinitionVersionsResponse](amazon_iot_greengrass/models/list_device_definition_versions_response.py), [ListDeviceDefinitionVersionsErrorBody](amazon_iot_greengrass/errors/list_device_definition_versions_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListDeviceDefinitionVersionsResponse](amazon_iot_greengrass/models/list_device_definition_versions_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListDeviceDefinitionVersionsErrorBody](amazon_iot_greengrass/errors/list_device_definition_versions_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_iot_greengrass/models/bad_request_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_iot_greengrass/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_function_definition_versions(function_definition_id: str, *, max_results: str | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListFunctionDefinitionVersionsResponse, ListFunctionDefinitionVersionsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the versions of a Lambda function definition.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.versions.with_raw_response.list_function_definition_versions("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListFunctionDefinitionVersionsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListFunctionDefinitionVersionsErrorBody
```

**Async**

```python
result = await async_client.versions.with_raw_response.list_function_definition_versions("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListFunctionDefinitionVersionsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListFunctionDefinitionVersionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>function_definition_id</code> | <code>str</code> | The ID of the Lambda function definition. |
| <code>max_results</code> | <code>str \| None</code> | The maximum number of results to be returned per request.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | The token for the next set of results, or ''null'' if there are no additional results.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_greengrass/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_greengrass/core/results.py)&#91;[ListFunctionDefinitionVersionsResponse](amazon_iot_greengrass/models/list_function_definition_versions_response.py), [ListFunctionDefinitionVersionsErrorBody](amazon_iot_greengrass/errors/list_function_definition_versions_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListFunctionDefinitionVersionsResponse](amazon_iot_greengrass/models/list_function_definition_versions_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListFunctionDefinitionVersionsErrorBody](amazon_iot_greengrass/errors/list_function_definition_versions_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_iot_greengrass/models/bad_request_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_iot_greengrass/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_group_versions(group_id: str, *, max_results: str | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListGroupVersionsResponse, ListGroupVersionsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the versions of a group.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.versions.with_raw_response.list_group_versions("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListGroupVersionsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListGroupVersionsErrorBody
```

**Async**

```python
result = await async_client.versions.with_raw_response.list_group_versions("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListGroupVersionsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListGroupVersionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>group_id</code> | <code>str</code> | The ID of the Greengrass group. |
| <code>max_results</code> | <code>str \| None</code> | The maximum number of results to be returned per request.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | The token for the next set of results, or ''null'' if there are no additional results.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_greengrass/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_greengrass/core/results.py)&#91;[ListGroupVersionsResponse](amazon_iot_greengrass/models/list_group_versions_response.py), [ListGroupVersionsErrorBody](amazon_iot_greengrass/errors/list_group_versions_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListGroupVersionsResponse](amazon_iot_greengrass/models/list_group_versions_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListGroupVersionsErrorBody](amazon_iot_greengrass/errors/list_group_versions_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_iot_greengrass/models/bad_request_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_iot_greengrass/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_logger_definition_versions(logger_definition_id: str, *, max_results: str | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListLoggerDefinitionVersionsResponse, ListLoggerDefinitionVersionsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the versions of a logger definition.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.versions.with_raw_response.list_logger_definition_versions("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListLoggerDefinitionVersionsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListLoggerDefinitionVersionsErrorBody
```

**Async**

```python
result = await async_client.versions.with_raw_response.list_logger_definition_versions("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListLoggerDefinitionVersionsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListLoggerDefinitionVersionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>logger_definition_id</code> | <code>str</code> | The ID of the logger definition. |
| <code>max_results</code> | <code>str \| None</code> | The maximum number of results to be returned per request.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | The token for the next set of results, or ''null'' if there are no additional results.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_greengrass/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_greengrass/core/results.py)&#91;[ListLoggerDefinitionVersionsResponse](amazon_iot_greengrass/models/list_logger_definition_versions_response.py), [ListLoggerDefinitionVersionsErrorBody](amazon_iot_greengrass/errors/list_logger_definition_versions_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListLoggerDefinitionVersionsResponse](amazon_iot_greengrass/models/list_logger_definition_versions_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListLoggerDefinitionVersionsErrorBody](amazon_iot_greengrass/errors/list_logger_definition_versions_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_iot_greengrass/models/bad_request_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_iot_greengrass/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_resource_definition_versions(resource_definition_id: str, *, max_results: str | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListResourceDefinitionVersionsResponse, ListResourceDefinitionVersionsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the versions of a resource definition.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.versions.with_raw_response.list_resource_definition_versions("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListResourceDefinitionVersionsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListResourceDefinitionVersionsErrorBody
```

**Async**

```python
result = await async_client.versions.with_raw_response.list_resource_definition_versions("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListResourceDefinitionVersionsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListResourceDefinitionVersionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>resource_definition_id</code> | <code>str</code> | The ID of the resource definition. |
| <code>max_results</code> | <code>str \| None</code> | The maximum number of results to be returned per request.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | The token for the next set of results, or ''null'' if there are no additional results.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_greengrass/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_greengrass/core/results.py)&#91;[ListResourceDefinitionVersionsResponse](amazon_iot_greengrass/models/list_resource_definition_versions_response.py), [ListResourceDefinitionVersionsErrorBody](amazon_iot_greengrass/errors/list_resource_definition_versions_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListResourceDefinitionVersionsResponse](amazon_iot_greengrass/models/list_resource_definition_versions_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListResourceDefinitionVersionsErrorBody](amazon_iot_greengrass/errors/list_resource_definition_versions_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_iot_greengrass/models/bad_request_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_iot_greengrass/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_subscription_definition_versions(subscription_definition_id: str, *, max_results: str | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListSubscriptionDefinitionVersionsResponse, ListSubscriptionDefinitionVersionsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the versions of a subscription definition.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.versions.with_raw_response.list_subscription_definition_versions("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListSubscriptionDefinitionVersionsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListSubscriptionDefinitionVersionsErrorBody
```

**Async**

```python
result = await async_client.versions.with_raw_response.list_subscription_definition_versions("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListSubscriptionDefinitionVersionsResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListSubscriptionDefinitionVersionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>subscription_definition_id</code> | <code>str</code> | The ID of the subscription definition. |
| <code>max_results</code> | <code>str \| None</code> | The maximum number of results to be returned per request.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | The token for the next set of results, or ''null'' if there are no additional results.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iot_greengrass/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_iot_greengrass/core/results.py)&#91;[ListSubscriptionDefinitionVersionsResponse](amazon_iot_greengrass/models/list_subscription_definition_versions_response.py), [ListSubscriptionDefinitionVersionsErrorBody](amazon_iot_greengrass/errors/list_subscription_definition_versions_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListSubscriptionDefinitionVersionsResponse](amazon_iot_greengrass/models/list_subscription_definition_versions_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListSubscriptionDefinitionVersionsErrorBody](amazon_iot_greengrass/errors/list_subscription_definition_versions_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[BadRequestException](amazon_iot_greengrass/models/bad_request_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_iot_greengrass/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

