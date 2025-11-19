from __future__ import annotations

from typing import List, Optional

from pydantic import BaseModel, HttpUrl


class Phonic(BaseModel):
    id: str
    category: str
    ipa: str
    graphemes: List[str]
    label: str
    examples: List[str]
    description: Optional[str] = None
    audio_url: HttpUrl
