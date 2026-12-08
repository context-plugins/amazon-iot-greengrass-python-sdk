from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GreengrassListTagsForResourceResponse(SdkBaseModel):
    tags: Optional[dict[str, str]] = UNSET


class GreengrassListTagsForResourceResponseDict(TypedDict):
    tags: NotRequired[dict[str, str]]
