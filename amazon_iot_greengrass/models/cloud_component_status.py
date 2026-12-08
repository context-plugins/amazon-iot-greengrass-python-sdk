from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.component_state import ComponentStateOrStr
from .enums.vendor_guidance import VendorGuidanceOrStr


class CloudComponentStatus(SdkBaseModel):
    component_state: Optional[ComponentStateOrStr] = Field(default=UNSET, alias="componentState")
    """The state of the component version."""

    message: Optional[str] = UNSET
    """A message that communicates details, such as errors, about the status of the component version."""

    errors: Optional[dict[str, str]] = UNSET
    """A dictionary of errors that communicate why the component version is in an error state. For example, if IoT
    Greengrass can't access an artifact for the component version, then errors contains the artifact's URI as a key, and
    the error message as the value for that key."""

    vendor_guidance: Optional[VendorGuidanceOrStr] = Field(default=UNSET, alias="vendorGuidance")
    """The vendor guidance state for the component version. This state indicates whether the component version has any
    issues that you should consider before you deploy it. The vendor guidance state can be: ACTIVE – This component
    version is available and recommended for use. DISCONTINUED – This component version has been discontinued by its
    publisher. You can deploy this component version, but we recommend that you use a different version of this
    component. DELETED – This component version has been deleted by its publisher, so you can't deploy it. If you have
    any existing deployments that specify th"""

    vendor_guidance_message: Optional[str] = Field(default=UNSET, alias="vendorGuidanceMessage")
    """A message that communicates details about the vendor guidance state of the component version. This message
    communicates why a component version is discontinued or deleted."""


class CloudComponentStatusDict(TypedDict):
    component_state: NotRequired[ComponentStateOrStr]
    message: NotRequired[str]
    errors: NotRequired[dict[str, str]]
    vendor_guidance: NotRequired[VendorGuidanceOrStr]
    vendor_guidance_message: NotRequired[str]
