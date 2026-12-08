from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GreengrassBulkDeploymentsRequest(SdkBaseModel):
    execution_role_arn: str = Field(alias="ExecutionRoleArn")
    """The ARN of the execution role to associate with the bulk deployment operation. This IAM role must allow the
    ''greengrass:CreateDeployment'' action for all group versions that are listed in the input file. This IAM role must
    have access to the S3 bucket containing the input file."""

    input_file_uri: str = Field(alias="InputFileUri")
    """The URI of the input file contained in the S3 bucket. The execution role must have ''getObject'' permissions on
    this bucket to access the input file. The input file is a JSON-serialized, line delimited file with UTF-8 encoding
    that provides a list of group and version IDs and the deployment type. This file must be less than 100 MB.
    Currently, AWS IoT Greengrass supports only ''NewDeployment'' deployment types."""

    tags: Optional[dict[str, str]] = UNSET
    """Tag(s) to add to the new resource."""


class GreengrassBulkDeploymentsRequestDict(TypedDict):
    execution_role_arn: str
    input_file_uri: str
    tags: NotRequired[dict[str, str]]
