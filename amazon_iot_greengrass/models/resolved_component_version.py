from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.vendor_guidance import VendorGuidanceOrStr


class ResolvedComponentVersion(SdkBaseModel):
    arn: Optional[str] = UNSET
    """The ARN of the component version."""

    component_name: Optional[str] = Field(default=UNSET, alias="componentName")
    """The name of the component."""

    component_version: Optional[str] = Field(default=UNSET, alias="componentVersion")
    """The version of the component."""

    recipe: Optional[str] = UNSET
    """The recipe of the component version."""

    vendor_guidance: Optional[VendorGuidanceOrStr] = Field(default=UNSET, alias="vendorGuidance")
    """The vendor guidance state for the component version. This state indicates whether the component version has any
    issues that you should consider before you deploy it. The vendor guidance state can be: ACTIVE – This component
    version is available and recommended for use. DISCONTINUED – This component version has been discontinued by its
    publisher. You can deploy this component version, but we recommend that you use a different version of this
    component. DELETED – This component version has been deleted by its publisher, so you can't deploy it. If you have
    any existing deployments that specify th"""

    message: Optional[str] = UNSET
    """A message that communicates details about the vendor guidance state of the component version. This message
    communicates why a component version is discontinued or deleted."""


class ResolvedComponentVersionDict(TypedDict):
    arn: NotRequired[str]
    component_name: NotRequired[str]
    component_version: NotRequired[str]
    recipe: NotRequired[str]
    vendor_guidance: NotRequired[VendorGuidanceOrStr]
    message: NotRequired[str]
