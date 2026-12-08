from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .lambda_function_recipe_source import LambdaFunctionRecipeSource, LambdaFunctionRecipeSourceDict


class GreengrassV2CreateComponentVersionRequest(SdkBaseModel):
    inline_recipe: Optional[str] = Field(default=UNSET, alias="inlineRecipe")
    """The recipe to use to create the component. The recipe defines the component's metadata, parameters, dependencies,
    lifecycle, artifacts, and platform compatibility. You must specify either inlineRecipe or lambdaFunction."""

    lambda_function: Optional[LambdaFunctionRecipeSource] = Field(default=UNSET, alias="lambdaFunction")
    tags: Optional[dict[str, str]] = UNSET
    """A list of key-value pairs that contain metadata for the resource. For more information, see Tag your resources in
    the IoT Greengrass V2 Developer Guide."""

    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """A unique, case-sensitive identifier that you can provide to ensure that the request is idempotent. Idempotency
    means that the request is successfully processed only once, even if you send the request multiple times. When a
    request succeeds, and you specify the same client token for subsequent successful requests, the IoT Greengrass V2
    service returns the successful response that it caches from the previous request. IoT Greengrass V2 caches
    successful responses for idempotent requests for up to 8 hours."""


class GreengrassV2CreateComponentVersionRequestDict(TypedDict):
    inline_recipe: NotRequired[str]
    lambda_function: NotRequired[LambdaFunctionRecipeSourceDict]
    tags: NotRequired[dict[str, str]]
    client_token: NotRequired[str]
