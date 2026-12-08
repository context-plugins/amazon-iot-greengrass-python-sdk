from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .connector import Connector, ConnectorDict


class ConnectorDefinitionVersion(SdkBaseModel):
    connectors: Optional[list[Connector]] = Field(default=UNSET, alias="Connectors")
    """A list of references to connectors in this version, with their corresponding configuration settings."""


class ConnectorDefinitionVersionDict(TypedDict):
    connectors: NotRequired[list[ConnectorDict]]
