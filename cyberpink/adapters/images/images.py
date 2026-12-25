"""Game images stored in the repository (cyberpink/assets/images). Nothing is downloaded."""
from __future__ import annotations

from collections.abc import Collection
from pathlib import Path

from ...application.ports import ImageStore


class Images(ImageStore):
    def __init__(self, folder: Path, allowed: Collection[str]) -> None:
        self._folder = folder
        self._allowed = frozenset(allowed)

    def get(self, file: str) -> Path | None:
        if file not in self._allowed:
            raise KeyError(file)
        local = self._folder / file
        return local if local.is_file() else None
