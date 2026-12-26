"""What exists in the game: perks, implants, weapons, hacks, vehicles, archetypes and weapon classes."""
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
# Weight of the perks of a weapon class that the build does not use.
OTHER_WEAPON_FACTOR = 0.5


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
    weapons: tuple[str, ...] = ()  # weapon classes the perk is for; empty = every weapon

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
    classes: tuple[str, ...] = ()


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
class Archetype:
    """How the character plays, apart from the weapons. Scores do not favor or penalize weapon perks."""
    key: str
    name: str
    group: str  # "main" or "theme"
    summary: str
    system: str
    difficulty: str
    cycle: str
    weakness: str
    variations: str
    weapon_classes: tuple[str, ...]  # suggested, best first
    milestones: tuple[tuple[str, int], ...]
    scores: Mapping[str, float]
    adoption: Mapping[str, int]
    relic: tuple[str, ...]
    implants: tuple[str, ...]
    weapons: tuple[str, ...]
    queues: tuple[HackQueue, ...]
    complete_sources: int
    partial_sources: int
    tier: str = ""  # ranking given by the sources, as written by the research
    attribute_order: tuple[str, ...] = ()  # attribute priority, most important first
    references: tuple[str, ...] = ()  # URLs of the research sources

    @property
    def sources(self) -> int:
        return self.complete_sources + self.partial_sources

    @property
    def confidence(self) -> str:
        return "Alta" if self.complete_sources >= 5 else "Média" if self.complete_sources >= 3 else "Baixa"


@dataclass(frozen=True)
class WeaponClass:
    """Scores of the perks of one weapon class, from the builds that use it, and the attributes they need."""
    key: str
    name: str
    summary: str
    implants: tuple[str, ...]
    weapons: tuple[str, ...]
    milestones: tuple[tuple[str, int], ...]
    scores: Mapping[str, float]
    adoption: Mapping[str, int]
    complete_sources: int
    partial_sources: int
    references: tuple[str, ...] = ()


@dataclass(frozen=True)
class Build:
    """An archetype played with one or two weapon classes; the plan is composed from both."""
    archetype: Archetype
    weapon_classes: tuple[WeaponClass, ...]
    milestones: tuple[tuple[str, int], ...]
    scores: Mapping[str, float]
    adoption: Mapping[str, int]
    implants: tuple[str, ...]
    weapons: tuple[str, ...]

    @property
    def name(self) -> str:
        return f"{self.archetype.name} com {' e '.join(c.name.lower() for c in self.weapon_classes)}"

    @property
    def relic(self) -> tuple[str, ...]:
        return self.archetype.relic

    @property
    def queues(self) -> tuple[HackQueue, ...]:
        return self.archetype.queues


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
    archetypes: Mapping[str, Archetype]
    weapon_classes: Mapping[str, WeaponClass]
    slots: Mapping[str, int]
    images: Mapping[str, Mapping[str, str]] = field(default_factory=dict)
    references: tuple[Reference, ...] = ()
    tips: tuple[str, ...] = ()

    def build(self, archetype: str | None, weapon_classes: Iterable[str | None]) -> Build | None:
        """Composes the archetype with the chosen weapon classes. Without both there is no build."""
        base = self.archetypes.get(archetype or "")
        chosen = tuple(self.weapon_classes[k] for k in dict.fromkeys(weapon_classes) if k in self.weapon_classes)
        if base is None or not chosen:
            return None
        keys = {c.key for c in chosen}
        covered = lambda attribute, milestone, done: any(a == attribute and m >= milestone for a, m in done)
        milestones = list(base.milestones)
        for c in chosen:
            milestones += [(a, m) for a, m in c.milestones if not covered(a, m, milestones)]
        scores = {}
        for name, perk in self.perks.items():
            other_weapon = bool(perk.weapons) and not keys & set(perk.weapons)
            score = base.scores.get(name, 0) * (OTHER_WEAPON_FACTOR if other_weapon else 1) + sum(c.scores.get(name, 0) for c in chosen)
            if score:
                scores[name] = round(score, 3)
        adoption = dict(base.adoption)
        for c in chosen:
            adoption |= {n: max(v, adoption.get(n, 0)) for n, v in c.adoption.items()}
        # Arms and hands are what wields the chosen weapon class (Mantis Blades, Gorilla Arms, Smart Link), so they come first.
        class_implants = [i for c in chosen for i in c.implants if i in self.implants]
        weapon_parts = [i for i in class_implants if self.implants[i].slot in ("Braços", "Mãos")]
        implants = tuple(dict.fromkeys([*weapon_parts, *base.implants, *class_implants]))
        fits = lambda w: w not in self.weapons or keys & set(self.weapons[w].classes)
        weapons = [w for w in base.weapons if fits(w)]
        weapons += [w for c in chosen for w in (*c.weapons, *(n for n, x in self.weapons.items() if c.key in x.classes))]
        return Build(base, chosen, tuple(milestones), scores, adoption, implants, tuple(dict.fromkeys(weapons)))

    @property
    def vehicles(self) -> dict[str, Car | Motorcycle]:
        """Cars and motorcycles by en-US name."""
        return {v.name: v for v in (*self.cars, *self.motorcycles)}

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
