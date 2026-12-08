from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .core_model import CoreModel, CoreModelDict


class CoreDefinitionVersion(SdkBaseModel):
    cores: Optional[list[CoreModel]] = Field(default=UNSET, alias="Cores")
    """A list of cores in the core definition version."""


class CoreDefinitionVersionDict(TypedDict):
    cores: NotRequired[list[CoreModelDict]]
