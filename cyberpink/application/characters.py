"""Use cases: manage characters and edit one of them."""
from __future__ import annotations

from collections.abc import Callable
from copy import deepcopy

from ..domain.catalog import Catalog
from ..domain.character import Character, Field, Floor, Reset, Sheet
from ..domain.errors import DomainError
from ..domain.planner import Plan, Planner
from .ports import CharacterRepository


class CharacterService:
    def __init__(self, repository: CharacterRepository, catalog: Catalog) -> None:
        self._repository = repository
        self._catalog = catalog

    def list_all(self) -> list[Character]:
        return self._repository.list_all()

    def create(self, name: str, style: str | None = None) -> Character:
        character = Character(self._validate(name), style=style)
        self._repository.save(character)
        return character

    def duplicate(self, id: int) -> Character:
        clone = deepcopy(self._repository.get(id))
        clone.id, clone.name = None, f"{clone.name} (cópia)"
        self._repository.save(clone)
        return clone

    def rename(self, id: int, name: str) -> None:
        character = self._repository.get(id)
        character.name = self._validate(name)
        self._repository.save(character)

    def delete(self, id: int) -> None:
        self._repository.delete(id)

    def open(self, id: int) -> CharacterEditor:
        return CharacterEditor(self._repository.get(id), self._repository, self._catalog)

    @staticmethod
    def _validate(name: str) -> str:
        if not (name := (name or "").strip()):
            raise DomainError("Dê um nome ao personagem.")
        return name[:60]


class CharacterEditor:
    """An open character. Each accepted change is saved and produces a new plan."""

    def __init__(self, character: Character, repository: CharacterRepository, catalog: Catalog) -> None:
        self.character = character
        self._repository = repository
        self._sheet = Sheet(character, catalog)
        self._planner = Planner(catalog)
        self.plan: Plan | None = self._planner.plan(character)

    def floor(self, field: Field) -> Floor:
        return self._sheet.floor(field)

    def attribute_floor(self, attribute: str) -> Floor:
        return self._sheet.attribute_floor(attribute)

    def set_value(self, field: Field, value: int | None) -> None:
        self._change(lambda: self._sheet.set_value(field, value))

    def set_attribute(self, attribute: str, value: int | None) -> None:
        self._change(lambda: self._sheet.set_attribute(attribute, value))

    def spend_attribute(self, attribute: str, to_value: int) -> None:
        self._change(lambda: self._sheet.spend_attribute(attribute, to_value))

    def undo_attribute(self, attribute: str) -> None:
        self._change(lambda: self._sheet.undo_attribute(attribute))

    def mark_perk(self, name: str, has: bool) -> None:
        self._change(lambda: self._sheet.buy_perk(name) if has else self._sheet.refund_perk(name))

    def mark_implant(self, name: str, installed: bool) -> None:
        self._change(lambda: self._sheet.mark_implant(name, installed))

    def mark_weapon(self, name: str, has: bool) -> None:
        self._change(lambda: self._sheet.mark_weapon(name, has))

    def mark_pending(self, key: str, resolved: bool) -> None:
        self._change(lambda: (self.character.pending.add if resolved else self.character.pending.discard)(key))

    def choose_style(self, key: str) -> None:
        self._change(lambda: setattr(self.character, "style", key))

    def set_reset(self, reset: Reset) -> None:
        self._change(lambda: setattr(self.character, "reset", reset))

    def _change(self, action: Callable[[], object]) -> None:
        action()
        self._repository.save(self.character)
        self.plan = self._planner.plan(self.character)
