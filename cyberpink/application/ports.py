"""What the application needs from the outside world. The adapters implement it."""
from __future__ import annotations

from abc import ABC, abstractmethod
from pathlib import Path

from ..domain.catalog import Catalog
from ..domain.character import Character


class CharacterRepository(ABC):
    @abstractmethod
    def list_all(self) -> list[Character]: ...

    @abstractmethod
    def get(self, id: int) -> Character:
        """Raises CharacterNotFound when there is none."""

    @abstractmethod
    def save(self, character: Character) -> None:
        """Creates or updates. On create, fills in the id."""

    @abstractmethod
    def delete(self, id: int) -> None: ...


class CatalogSource(ABC):
    @abstractmethod
    def load(self) -> Catalog: ...


class ImageStore(ABC):
    @abstractmethod
    def get(self, file: str) -> Path | None:
        """Local copy of the image, or None if it could not be fetched."""

    @abstractmethod
    def origin(self, file: str) -> str:
        """Public address of the image."""
