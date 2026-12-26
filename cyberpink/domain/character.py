"""The player's character and the rule that protects what was already spent."""
from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum

from .catalog import ATTRIBUTES, EDGERUNNER, MAX_ATTRIBUTE, MAX_LEVEL, MAX_STREET_CRED, MIN_ATTRIBUTE, Catalog, Perk
from .errors import BelowSpent, InvalidChoice, InvalidSpend

INITIAL_ATTRIBUTE_POINTS = 7
EDGERUNNER_SLACK = 50
MAX_WEAPON_CLASSES = 2


class Reset(str, Enum):
    UNKNOWN = "unknown"
    AVAILABLE = "available"
    USED = "used"


class Field(str, Enum):
    LEVEL = "level"
    STREET_CRED = "street_cred"
    ATTRIBUTE_POINTS = "attribute_points"
    PERK_POINTS = "perk_points"
    RELIC_POINTS = "relic_points"
    CAPACITY = "capacity"


LIMITS = {
    Field.LEVEL: (1, MAX_LEVEL),
    Field.STREET_CRED: (1, MAX_STREET_CRED),
    Field.ATTRIBUTE_POINTS: (0, 66),
    Field.PERK_POINTS: (0, 83),
    Field.RELIC_POINTS: (0, 15),
    Field.CAPACITY: (0, 450),
}


@dataclass(frozen=True)
class AttributeSpend:
    from_value: int
    to_value: int


@dataclass(frozen=True)
class Floor:
    """Lowest accepted value and the reason, to explain it to the player."""
    value: int
    reason: str = ""


@dataclass
class Character:
    name: str
    id: int | None = None
    level: int = 1
    street_cred: int = 1
    attributes: dict[str, int] = field(default_factory=lambda: dict.fromkeys(ATTRIBUTES, MIN_ATTRIBUTE))
    attribute_points: int = 0
    perk_points: int = 0
    relic_points: int = 0
    capacity: int | None = None
    reset: Reset = Reset.UNKNOWN
    archetype: str | None = None
    weapon_class_1: str | None = None
    weapon_class_2: str | None = None
    perks: set[str] = field(default_factory=set)
    implants: set[str] = field(default_factory=set)
    weapons: set[str] = field(default_factory=set)
    vehicles: set[str] = field(default_factory=set)
    spends: dict[str, AttributeSpend] = field(default_factory=dict)
    recorded_level: int = 1
    recorded_street_cred: int = 1

    @property
    def attribute_total(self) -> int:
        return sum(self.attributes.values())

    @property
    def attribute_cap(self) -> int:
        """Every character starts with 3 in each attribute and gains 7 points plus 1 per level."""
        return MIN_ATTRIBUTE * len(ATTRIBUTES) + INITIAL_ATTRIBUTE_POINTS + self.level - 1

    @property
    def weapon_classes(self) -> tuple[str, ...]:
        return tuple(c for c in (self.weapon_class_1, self.weapon_class_2) if c)

    @property
    def has_spent(self) -> bool:
        return bool(self.perks or self.implants or self.weapons or self.vehicles or self.spends)


class Sheet:
    """Changes a character following the catalog: what was already spent can only grow."""

    def __init__(self, character: Character, catalog: Catalog) -> None:
        self.character = character
        self._catalog = catalog

    # ---------- floors ----------
    @property
    def perk_points_spent(self) -> int:
        return sum(v.points for v in self._perks(is_relic=False))

    @property
    def relic_points_spent(self) -> int:
        return sum(v.points for v in self._perks(is_relic=True))

    @property
    def capacity_used(self) -> int:
        return sum(self._catalog.implants[n].cost_with(self.character.perks) for n in self.character.implants)

    def floor(self, field: Field) -> Floor:
        p = self.character
        if field is Field.LEVEL:
            required = min(p.level, p.attribute_total - p.attribute_cap + p.level)
            if required > p.recorded_level:
                return Floor(required, "seus atributos já usam os pontos que esse nível dá")
            return Floor(p.recorded_level, "era o nível quando você marcou o último gasto, e ele não diminui no jogo")
        if field is Field.STREET_CRED:
            return Floor(p.recorded_street_cred, "era a credibilidade quando você marcou o último gasto, e ela não diminui no jogo")
        if field is Field.PERK_POINTS:
            return Floor(self.perk_points_spent, "já gastos nas vantagens marcadas; desmarque uma para reduzir")
        if field is Field.RELIC_POINTS:
            return Floor(self.relic_points_spent, "já gastos no Relic; desmarque um item para reduzir")
        if field is Field.CAPACITY:
            slack = EDGERUNNER_SLACK if EDGERUNNER in p.perks else 0
            return Floor(max(0, self.capacity_used - slack), "ocupados pelos implantes instalados; desmarque um para reduzir")
        return Floor(LIMITS[field][0])

    def attribute_floor(self, attribute: str) -> Floor:
        demanding_perks = [v for v in self._perks(is_relic=False) if v.tree == attribute]
        demanding = max(demanding_perks, key=lambda v: v.attribute, default=None)
        spend = self.character.spends.get(attribute)
        if spend and (demanding is None or spend.to_value > demanding.attribute):
            return Floor(spend.to_value, "você marcou esses pontos como gastos; use Desfazer no roteiro para reduzir")
        if demanding:
            return Floor(demanding.attribute, f"exigido por {demanding.title}, que você marcou; desmarque para reduzir")
        return Floor(MIN_ATTRIBUTE)

    # ---------- values ----------
    def set_value(self, field: Field, value: int | None) -> None:
        if value is None and field is Field.CAPACITY:
            self.character.capacity = None
            return
        minimum, maximum = LIMITS[field]
        value = min(maximum, max(minimum, value or 0))
        self._require_floor(field.value, value, self.floor(field), minimum)
        setattr(self.character, field.value, value)

    def set_attribute(self, attribute: str, value: int | None) -> None:
        value = min(MAX_ATTRIBUTE, max(MIN_ATTRIBUTE, value or 0))
        self._require_floor(self._catalog.attribute_title(attribute), value, self.attribute_floor(attribute), MIN_ATTRIBUTE)
        self.character.attributes[attribute] = value

    # ---------- spending ----------
    def spend_attribute(self, attribute: str, to_value: int) -> None:
        p, current = self.character, self.character.attributes[attribute]
        if to_value > MAX_ATTRIBUTE or to_value - current > p.attribute_points:
            raise InvalidSpend(f"Faltam pontos para levar {self._catalog.attribute_title(attribute)} a {to_value}.")
        previous = p.spends.get(attribute)
        p.spends[attribute] = AttributeSpend(previous.from_value if previous else current, to_value)
        p.attribute_points -= to_value - current
        p.attributes[attribute] = to_value
        self._record()

    def undo_attribute(self, attribute: str) -> None:
        p = self.character
        spend = p.spends.pop(attribute)
        restored = p.attributes[attribute] - (spend.to_value - spend.from_value)
        floor = self.attribute_floor(attribute)
        if restored < floor.value:
            p.spends[attribute] = spend
            raise BelowSpent(f"{self._catalog.attribute_title(attribute)} não pode ficar abaixo de {floor.value}: {floor.reason}.")
        p.attributes[attribute] = restored
        p.attribute_points += spend.to_value - spend.from_value
        self._record()

    def buy_perk(self, name: str) -> None:
        """Buys the perk and the prerequisites that are missing."""
        p, new_perks = self.character, self._catalog.bundle(name, self.character.perks)
        for v in new_perks:
            if not v.is_relic and v.attribute > p.attributes[v.tree]:
                raise InvalidSpend(f"{v.title} exige {self._catalog.attribute_title(v.tree)} {v.attribute}; você tem {p.attributes[v.tree]}.")
        cost, is_relic = sum(v.points for v in new_perks), new_perks[-1].is_relic
        used, total = (self.relic_points_spent, p.relic_points) if is_relic else (self.perk_points_spent, p.perk_points)
        if used + cost > total:
            raise InvalidSpend(f"{new_perks[-1].title} custa {cost} com os pré-requisitos; restam {total - used} de {total} pontos.")
        p.perks |= {v.name for v in new_perks}
        self._record()

    def refund_perk(self, name: str) -> None:
        """Refunds the perk and the ones that depend on it."""
        p = self.character
        p.perks -= self._catalog.dependents(name, p.perks)
        self._record()

    def mark_implant(self, name: str, installed: bool) -> None:
        self._mark(self.character.implants, name, installed)

    def mark_weapon(self, name: str, has: bool) -> None:
        self._mark(self.character.weapons, name, has)

    def mark_vehicle(self, name: str, has: bool) -> None:
        self._mark(self.character.vehicles, name, has)

    # ---------- build ----------
    def choose_archetype(self, key: str) -> None:
        """Without a weapon class yet, the first one suggested by the archetype comes chosen."""
        archetype = self._catalog.archetypes.get(key)
        if archetype is None:
            raise InvalidChoice("Esse arquétipo não existe.")
        self.character.archetype = key
        if not self.character.weapon_classes and archetype.weapon_classes:
            self.set_weapon_classes(archetype.weapon_classes[:1])

    def toggle_weapon_class(self, key: str) -> None:
        classes = list(self.character.weapon_classes)
        self.set_weapon_classes([c for c in classes if c != key] if key in classes else [*classes, key])

    def set_weapon_classes(self, keys: tuple[str, ...] | list[str]) -> None:
        keys = list(dict.fromkeys(keys))
        if any(k not in self._catalog.weapon_classes for k in keys):
            raise InvalidChoice("Essa classe de arma não existe.")
        if len(keys) > MAX_WEAPON_CLASSES:
            raise InvalidChoice(f"Escolha no máximo {MAX_WEAPON_CLASSES} classes de arma. Desmarque uma antes de marcar outra.")
        self.character.weapon_class_1, self.character.weapon_class_2 = (*keys, None, None)[:MAX_WEAPON_CLASSES]

    # ---------- internals ----------
    def _perks(self, is_relic: bool) -> list[Perk]:
        return [v for v in map(self._catalog.perks.__getitem__, self.character.perks) if v.is_relic is is_relic]

    def _mark(self, collection: set[str], name: str, checked: bool) -> None:
        collection.add(name) if checked else collection.discard(name)
        self._record()

    def _record(self) -> None:
        """Level and street cred at the time of the spend become the minimum; with no spends, they are free again."""
        p = self.character
        p.recorded_level = p.level if p.has_spent else 1
        p.recorded_street_cred = p.street_cred if p.has_spent else 1

    @staticmethod
    def _require_floor(label: str, value: int, floor: Floor, minimum: int) -> None:
        if value < floor.value and floor.value > minimum:
            raise BelowSpent(f"{LABELS.get(label, label)} não pode ficar abaixo de {floor.value}: {floor.reason}.")


LABELS = {"level": "Nível", "street_cred": "Credibilidade", "perk_points": "Vantagem", "relic_points": "Relic", "capacity": "Capacidade"}
