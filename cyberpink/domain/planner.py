"""Recommendation: turns a character and its build (archetype and weapon classes) into a purchase order."""
from __future__ import annotations

from collections import Counter

from collections.abc import Collection, Iterable, Mapping, Sequence
from dataclasses import dataclass

from .catalog import (ALL_THINGS_CYBER, AMBIDEXTROUS, ATTRIBUTES, BUILT_DIFFERENT, CELLULAR_ADAPTER, LICENSE_TO_CHROME, RENAISSANCE_PUNK, Build, Catalog, Implant,
                      Perk)
from .character import AttributeSpend, Character, Sheet


@dataclass(frozen=True)
class Step:
    attribute: str
    from_value: int
    to_value: int
    milestone: int


@dataclass(frozen=True)
class AttributeRow:
    attribute: str
    from_value: int
    to_value: int
    opened_milestones: tuple[int, ...]
    current_milestone: int | None
    spend: AttributeSpend | None

    @property
    def rises(self) -> bool:
        return self.to_value > self.from_value


@dataclass(frozen=True)
class AttributePlan:
    rows: tuple[AttributeRow, ...]
    free_points: int
    next_target: tuple[str, int] | None

    @property
    def target(self) -> dict[str, int]:
        return {row.attribute: row.to_value for row in self.rows}


@dataclass(frozen=True)
class Roadmap:
    order: tuple[Perk, ...]
    remainder: int

    @property
    def points(self) -> int:
        return sum(v.points for v in self.order)


# Order the slots are shown in.
SLOT_ORDER = ("Córtex frontal", "Braços", "Esqueleto", "Sistema nervoso", "Pele", "Sistema operacional", "Rosto", "Mãos", "Circulatório", "Pernas")


@dataclass(frozen=True)
class PlannedImplant:
    implant: Implant
    cost: int
    note: str = ""


@dataclass(frozen=True)
class CyberwarePlan:
    """The best implant for every slot of the build, grouped by slot, without cutting by capacity."""
    items: tuple[PlannedImplant, ...]
    used: int
    capacity: int
    estimated: bool
    discounted: bool

    @property
    def over(self) -> int:
        return max(0, self.used - self.capacity)

    def by_slot(self) -> list[tuple[str, list[PlannedImplant]]]:
        groups: dict[str, list[PlannedImplant]] = {}
        for item in self.items:
            groups.setdefault(item.implant.slot, []).append(item)
        return list(groups.items())


@dataclass(frozen=True)
class Plan:
    build: Build
    attributes: AttributePlan
    perks: Roadmap
    relic: Roadmap
    cyberware: CyberwarePlan

    @property
    def names(self) -> set[str]:
        return {v.name for v in (*self.perks.order, *self.relic.order)}


def distribute_attributes(milestones: Iterable[tuple[str, int]], current: Mapping[str, int], available: int) -> tuple[list[Step], int]:
    """Raises the attributes through the build milestones, in order, until the points run out."""
    values, steps = dict(current), []
    for attribute, milestone in milestones:
        if available <= 0:
            break
        if values[attribute] < milestone:
            step = min(milestone - values[attribute], available)
            steps.append(Step(attribute, values[attribute], values[attribute] + step, milestone))
            values[attribute] += step
            available -= step
    return steps, available


def order_perks(catalog: Catalog, scores: Mapping[str, float], attributes: Mapping[str, int], total: float, owned: Sequence[Perk] = ()) -> tuple[list[Perk], float]:
    """Always buys the bundle (perk and prerequisites) with the highest average score per point."""
    order, names = list(owned), {v.name for v in owned}
    remainder = total - sum(v.points for v in owned)
    candidates = [v for v in catalog.perks.values() if not v.is_relic and scores.get(v.name, 0) >= catalog.min_score and v.attribute <= attributes[v.tree]]
    while remainder > 0:
        best = None
        for position, perk in enumerate(candidates):
            if perk.name in names:
                continue
            bundle = catalog.bundle(perk.name, names)
            cost = sum(v.points for v in bundle)
            if cost > remainder or any(v.attribute > attributes[v.tree] for v in bundle):
                continue
            value = round(sum(scores.get(v.name, 0) * v.points for v in bundle) / cost, 6)
            key = (-value, perk.attribute, position)
            if best is None or key < best[0]:
                best = (key, bundle, cost)
        if best is None:
            break
        order += best[1]
        names |= {v.name for v in best[1]}
        remainder -= best[2]
    return order, remainder


class Planner:
    def __init__(self, catalog: Catalog) -> None:
        self._catalog = catalog

    def plan(self, character: Character) -> Plan | None:
        """Computes only from what the character already has. Without an archetype and a weapon class there is no plan."""
        build = self._catalog.build(character.archetype, character.weapon_classes)
        if build is None:
            return None
        return Plan(build, self._attributes(build, character), self._perks(build, character), self._relic(build, character), self._cyberware(build, character))

    def _attributes(self, build: Build, p: Character) -> AttributePlan:
        steps, free_points = distribute_attributes(build.milestones, p.attributes, p.attribute_points)
        rows = []
        for attribute in dict.fromkeys([*(d.attribute for d in steps), *ATTRIBUTES]):
            own = [d for d in steps if d.attribute == attribute]
            rows.append(AttributeRow(attribute, p.attributes[attribute], own[-1].to_value if own else p.attributes[attribute],
                                     tuple(d.milestone for d in own if d.to_value == d.milestone), next((d.milestone for d in own if d.to_value < d.milestone), None), p.spends.get(attribute)))
        final = {row.attribute: row.to_value for row in rows}
        return AttributePlan(tuple(rows), free_points, next(((a, m) for a, m in build.milestones if final[a] < m), None))

    def _perks(self, build: Build, p: Character) -> Roadmap:
        owned = self._in_order(n for n in self._catalog.perks if n in p.perks and not self._catalog.perks[n].is_relic)
        free, remainder = order_perks(self._catalog, build.scores, p.attributes, p.perk_points)
        if set(owned) <= set(free):
            return Roadmap(tuple(free), int(remainder))
        constrained, remainder = order_perks(self._catalog, build.scores, p.attributes, p.perk_points, owned)
        ideal, _ = order_perks(self._catalog, build.scores, p.attributes, float("inf"))
        position = {v.name: i for i, v in enumerate(ideal)}
        return Roadmap(tuple(self._in_order(v.name for v in sorted(constrained, key=lambda v: position.get(v.name, len(ideal))))), int(remainder))

    def _relic(self, build: Build, p: Character) -> Roadmap:
        relic = {n: v for n, v in self._catalog.perks.items() if v.is_relic}
        order = [relic[n] for n in relic if n in p.perks]
        remainder = p.relic_points - sum(v.points for v in order)
        # The archetype order first, then the Relic perks it does not list, in tree order.
        priority = list(dict.fromkeys([*(n for n in build.relic if n in relic), *relic]))
        for name in priority:
            owned = {v.name for v in order}
            if name not in owned and relic[name].points <= remainder and set(relic[name].requires) <= owned:
                order.append(relic[name])
                remainder -= relic[name].points
        return Roadmap(tuple(sorted(order, key=lambda v: priority.index(v.name))), remainder)

    def _cyberware(self, build: Build, p: Character) -> CyberwarePlan:
        slots = dict(self._catalog.slots)
        slots["Esqueleto"] += LICENSE_TO_CHROME in p.perks
        slots["Mãos"] += AMBIDEXTROUS in p.perks
        capacity = p.capacity if p.capacity is not None else max(Sheet(p, self._catalog).capacity_used, self._minimum_capacity(p))
        # Installed first, then the build priority: the best ones fill every slot, whatever the capacity.
        # Slots the build leaves empty get the implants most used across all archetypes.
        popular = Counter(n for a in self._catalog.archetypes.values() for n in a.implants)
        fallback = sorted(self._catalog.implants, key=lambda n: (-popular[n], n))
        priority = list(dict.fromkeys([*sorted(p.implants), *build.implants, *fallback]))
        chosen: list[PlannedImplant] = []
        for name in priority:
            implant = self._catalog.implants[name]
            if name not in p.implants and slots.get(implant.slot, 0) <= 0:
                continue
            slots[implant.slot] -= 1
            note = "exige Eu sou diferente" if name == CELLULAR_ADAPTER and BUILT_DIFFERENT not in p.perks else ""
            chosen.append(PlannedImplant(implant, implant.cost_with(p.perks), note))
        order = [*SLOT_ORDER, *(s for s in self._catalog.slots if s not in SLOT_ORDER)]
        chosen.sort(key=lambda i: (order.index(i.implant.slot), priority.index(i.implant.name)))
        return CyberwarePlan(tuple(chosen), sum(i.cost for i in chosen), capacity, p.capacity is None, ALL_THINGS_CYBER in p.perks)

    @staticmethod
    def _minimum_capacity(p: Character) -> int:
        """Level floor: without the Engineer skill or shards, which the app does not know about."""
        bonus = 4 * sum(value >= 9 for value in p.attributes.values()) if RENAISSANCE_PUNK in p.perks else 0
        return 24 + 3 * (p.level - 1) + bonus

    def _in_order(self, names: Iterable[str]) -> list[Perk]:
        """Each perk after its own prerequisites."""
        order: list[Perk] = []
        for name in names:
            owned: Collection[str] = {v.name for v in order}
            if name not in owned:
                order += self._catalog.bundle(name, owned)
        return order
