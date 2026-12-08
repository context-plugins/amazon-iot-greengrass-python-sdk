from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class VendorGuidance(str, Enum):
    """The vendor guidance state for the component version. This state indicates whether the component version has any
    issues that you should consider before you deploy it. The vendor guidance state can be: ACTIVE – This component
    version is available and recommended for use. DISCONTINUED – This component version has been discontinued by its
    publisher. You can deploy this component version, but we recommend that you use a different version of this
    component. DELETED – This component version has been deleted by its publisher, so you can't deploy it. If you have
    any existing deployments that specify th"""

    ACTIVE = "ACTIVE"
    DISCONTINUED = "DISCONTINUED"
    DELETED = "DELETED"

    __str__ = str.__str__


VendorGuidanceOrStr: TypeAlias = Annotated[VendorGuidance | str, open_enum_validator(VendorGuidance)]
