from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.input_payload_encoding_type import InputPayloadEncodingTypeOrStr
from .lambda_event_source import LambdaEventSource, LambdaEventSourceDict
from .lambda_linux_process_params import LambdaLinuxProcessParams, LambdaLinuxProcessParamsDict


class LambdaExecutionParameters(SdkBaseModel):
    event_sources: Optional[list[LambdaEventSource]] = Field(default=UNSET, alias="eventSources")
    """The list of event sources to which to subscribe to receive work messages. The Lambda function runs when it
    receives a message from an event source. You can subscribe this function to local publish/subscribe messages and
    Amazon Web Services IoT Core MQTT messages."""

    max_queue_size: Optional[int] = Field(default=UNSET, alias="maxQueueSize")
    """The maximum size of the message queue for the Lambda function component. The IoT Greengrass core stores messages
    in a FIFO (first-in-first-out) queue until it can run the Lambda function to consume each message."""

    max_instances_count: Optional[int] = Field(default=UNSET, alias="maxInstancesCount")
    """The maximum number of instances that a non-pinned Lambda function can run at the same time."""

    max_idle_time_in_seconds: Optional[int] = Field(default=UNSET, alias="maxIdleTimeInSeconds")
    """The maximum amount of time in seconds that a non-pinned Lambda function can idle before the IoT Greengrass Core
    software stops its process."""

    timeout_in_seconds: Optional[int] = Field(default=UNSET, alias="timeoutInSeconds")
    """The maximum amount of time in seconds that the Lambda function can process a work item."""

    status_timeout_in_seconds: Optional[int] = Field(default=UNSET, alias="statusTimeoutInSeconds")
    """The interval in seconds at which a pinned (also known as long-lived) Lambda function component sends status
    updates to the Lambda manager component."""

    pinned: Optional[bool] = UNSET
    """Whether or not the Lambda function is pinned, or long-lived. A pinned Lambda function starts when IoT Greengrass
    starts and keeps running in its own container. A non-pinned Lambda function starts only when it receives a work item
    and exists after it idles for maxIdleTimeInSeconds. If the function has multiple work items, the IoT Greengrass Core
    software creates multiple instances of the function. Default: true"""

    input_payload_encoding_type: Optional[InputPayloadEncodingTypeOrStr] = Field(
        default=UNSET, alias="inputPayloadEncodingType"
    )
    """The encoding type that the Lambda function supports. Default: json"""

    exec_args: Optional[list[str]] = Field(default=UNSET, alias="execArgs")
    """The list of arguments to pass to the Lambda function when it runs."""

    environment_variables: Optional[dict[str, str]] = Field(default=UNSET, alias="environmentVariables")
    """The map of environment variables that are available to the Lambda function when it runs."""

    linux_process_params: Optional[LambdaLinuxProcessParams] = Field(default=UNSET, alias="linuxProcessParams")


class LambdaExecutionParametersDict(TypedDict):
    event_sources: NotRequired[list[LambdaEventSourceDict]]
    max_queue_size: NotRequired[int]
    max_instances_count: NotRequired[int]
    max_idle_time_in_seconds: NotRequired[int]
    timeout_in_seconds: NotRequired[int]
    status_timeout_in_seconds: NotRequired[int]
    pinned: NotRequired[bool]
    input_payload_encoding_type: NotRequired[InputPayloadEncodingTypeOrStr]
    exec_args: NotRequired[list[str]]
    environment_variables: NotRequired[dict[str, str]]
    linux_process_params: NotRequired[LambdaLinuxProcessParamsDict]
