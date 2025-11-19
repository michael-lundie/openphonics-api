from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path


@dataclass
class Settings:
    project_name: str = "OpenPhonics API"
    version: str = "0.1.0"
    api_prefix: str = "/v1"
    data_file: Path = Path(__file__).resolve().parent.parent / "data" / "phonics.json"


def get_settings() -> Settings:
    return Settings()
