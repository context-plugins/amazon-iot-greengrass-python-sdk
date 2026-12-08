from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DeploymentType(str, Enum):
    """The type of the deployment."""

    NEW_DEPLOYMENT = "NewDeployment"
    REDEPLOYMENT = "Redeployment"
    RESET_DEPLOYMENT = "ResetDeployment"
    FORCE_RESET_DEPLOYMENT = "ForceResetDeployment"

    __str__ = str.__str__


DeploymentTypeOrStr: TypeAlias = Annotated[DeploymentType | str, open_enum_validator(DeploymentType)]
