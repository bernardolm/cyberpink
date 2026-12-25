"""What exists in the game: perks, implants, weapons, hacks, vehicles and build styles."""
from __future__ import annotations

from collections.abc import Collection, Iterable, Mapping
from dataclasses import dataclass, field

ATTRIBUTES = ("Body", "Reflexes", "Intelligence", "Technical Ability", "Cool")
RELIC = "Relic"
MIN_ATTRIBUTE, MAX_ATTRIBUTE = 3, 20
MAX_LEVEL, MAX_STREET_CRED = 60, 50

# Items that change the purchase rules themselves.
ALL_THINGS_CYBER = "All Things Cyber"
LICENSE_TO_CHROME = "License to Chrome"
AMBIDEXTROUS = "Ambidextrous"
BUILT_DIFFERENT = "Built Different"
EDGERUNNER = "Edgerunner"
RENAISSANCE_PUNK = "Renaissance Punk"
CELLULAR_ADAPTER = "Cellular Adapter"
DISCOUNTED_SLOTS = ("Esqueleto", "Pele")


@dataclass(frozen=True)
class Item:
    name: str
    title: str


@dataclass(frozen=True)
class Quest:
    en: str
    pt: str


@dataclass(frozen=True)
class Guide:
    kind: str  # "text" or "video"
    title: str
    url: str


@dataclass(frozen=True)
class Acquisition:
    """How to get a weapon or vehicle: quests (both languages), a short manual and tutorial links."""
    quests: tuple[Quest, ...] = ()
    manual: str = ""
    guides: tuple[Guide, ...] = ()


@dataclass(frozen=True)
class Perk(Item):
    tree: str
    attribute: int
    ranks: int
    cost: int
    requires: tuple[str, ...]
    effect: str

    @property
    def points(self) -> int:
        return self.ranks * self.cost

    @property
    def is_relic(self) -> bool:
        return self.tree == RELIC


@dataclass(frozen=True)
class Implant(Item):
    slot: str
    cost: int
    function: str
    iconic: bool = False
    free_translation: bool = False

    def cost_with(self, perks: Collection[str]) -> int:
        has_discount = ALL_THINGS_CYBER in perks and self.slot in DISCOUNTED_SLOTS
        return int(self.cost * 0.8 + 0.5) if has_discount else self.cost


@dataclass(frozen=True)
class Weapon(Item):
    kind: str
    obtain: str
    availability: str
    acquisition: Acquisition = Acquisition()


@dataclass(frozen=True)
class Hack(Item):
    free_translation: bool = False


@dataclass(frozen=True)
class Car(Item):
    mph: int
    handling: str
    obtain: str
    acquisition: Acquisition = Acquisition()

    @property
    def kmh(self) -> int:
        return round(self.mph * 1.609)


@dataclass(frozen=True)
class Motorcycle(Item):
    power: int
    price: int
    obtain: str
    acquisition: Acquisition = Acquisition()


@dataclass(frozen=True)
class HackQueue:
    title: str
    sequence: str
    note: str


@dataclass(frozen=True)
class Style:
    key: str
    name: str
    summary: str
    system: str
    difficulty: str
    cycle: str
    weakness: str
    variations: str
    milestones: tuple[tuple[str, int], ...]
    scores: Mapping[str, float]
    adoption: Mapping[str, int]
    relic: tuple[str, ...]
    implants: tuple[str, ...]
    weapons: tuple[str, ...]
    queues: tuple[HackQueue, ...]
    complete_sources: int
    partial_sources: int

    @property
    def sources(self) -> int:
        return self.complete_sources + self.partial_sources

    @property
    def confidence(self) -> str:
        return "Alta" if self.complete_sources >= 5 else "Média" if self.complete_sources >= 3 else "Baixa"


@dataclass(frozen=True)
class Reference:
    title: str
    url: str
    group: str
    status: str
    usage: str = ""
    channel: str = ""
    views: int = 0
    likes: int = 0


@dataclass(frozen=True)
class Catalog:
    game_version: str
    research_date: str
    min_score: float
    attributes: Mapping[str, str]
    perks: Mapping[str, Perk]
    implants: Mapping[str, Implant]
    weapons: Mapping[str, Weapon]
    hacks: Mapping[str, Hack]
    cars: tuple[Car, ...]
    motorcycles: tuple[Motorcycle, ...]
    styles: Mapping[str, Style]
    slots: Mapping[str, int]
    images: Mapping[str, Mapping[str, str]] = field(default_factory=dict)
    references: tuple[Reference, ...] = ()

    def attribute_title(self, name: str) -> str:
        """The pt-BR name of an attribute (or of Relic), given its en-US name."""
        return self.attributes[name]

    def bundle(self, name: str, owned: Collection[str] = ()) -> list[Perk]:
        """The perk preceded by the prerequisites that are still missing."""
        output: list[str] = []

        def visit(current: str) -> None:
            for requirement in self.perks[current].requires:
                if requirement not in owned and requirement not in output:
                    visit(requirement)
            if current not in output:
                output.append(current)

        visit(name)
        return [self.perks[n] for n in output]

    def dependents(self, name: str, owned: Iterable[str]) -> set[str]:
        """The owned perks that stop being valid without this one."""
        return {n for n in owned if any(v.name == name for v in self.bundle(n))}

    def queue_hacks(self, sequence: str) -> list[Hack]:
        present = [(sequence.index(n), h) for n, h in self.hacks.items() if n in sequence]
        return [h for _, h in sorted(present, key=lambda pair: pair[0])]

    def translate_queue(self, sequence: str) -> str:
        for hack in sorted(self.hacks.values(), key=lambda h: -len(h.name)):
            sequence = sequence.replace(hack.name, hack.title)
        return sequence
