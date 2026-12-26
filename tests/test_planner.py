import random

import pytest

from cyberpink.domain.catalog import ATTRIBUTES, OTHER_WEAPON_FACTOR
from cyberpink.domain.character import Character
from cyberpink.domain.planner import Planner


def draw(catalog, seed):
    r = random.Random(seed)
    classes = r.sample(list(catalog.weapon_classes), r.randint(1, 2))
    p = Character("V", level=r.randint(1, 60), archetype=r.choice(list(catalog.archetypes)), weapon_class_1=classes[0], weapon_class_2=classes[1] if len(classes) > 1 else None,
                  attribute_points=r.randint(0, 40), relic_points=r.randint(0, 15))
    p.attributes = {a: r.randint(3, 20) for a in ATTRIBUTES}
    for name in r.sample(list(catalog.perks), 8):
        bundle = catalog.bundle(name, p.perks)
        if all(v.is_relic or v.attribute <= p.attributes[v.tree] for v in bundle):
            p.perks |= {v.name for v in bundle}
    owned = [catalog.perks[n] for n in p.perks]
    p.perk_points = max(sum(v.points for v in owned if not v.is_relic), r.randint(0, 83))
    p.relic_points = max(sum(v.points for v in owned if v.is_relic), p.relic_points)
    p.implants = set(r.sample(list(catalog.implants), r.randint(0, 4)))
    return p


@pytest.mark.parametrize("seed", range(60))
def test_plan_respects_the_game_rules(catalog, seed):
    p = draw(catalog, seed)
    plan = Planner(catalog).plan(p)
    seen = set()
    for v in (*plan.perks.order, *plan.relic.order):
        assert set(v.requires) <= seen
        assert v.is_relic or v.attribute <= p.attributes[v.tree]
        seen.add(v.name)
    assert p.perks <= seen
    assert plan.perks.points + plan.perks.remainder == p.perk_points
    assert plan.relic.points + plan.relic.remainder == p.relic_points
    assert min(plan.perks.remainder, plan.relic.remainder, plan.attributes.free_points) >= 0
    assert {i.implant.name for i in plan.cyberware.items} >= p.implants


def test_marking_what_the_plan_asked_does_not_change_the_plan(catalog):
    p = Character("V", level=44, archetype="stealth", weapon_class_1="precision", perk_points=42)
    p.attributes = dict(zip(ATTRIBUTES, (3, 3, 15, 16, 20)))
    before = Planner(catalog).plan(p).perks
    p.perks = {v.name for v in before.order[:20]}
    assert Planner(catalog).plan(p).perks == before


def test_painkiller_does_not_appear_with_body_3(catalog):
    p = Character("V", level=44, archetype="stealth", weapon_class_1="precision", perk_points=42, attribute_points=8)
    p.attributes = dict(zip(ATTRIBUTES, (3, 3, 15, 16, 20)))
    assert "Painkiller" not in Planner(catalog).plan(p).names


def test_without_an_archetype_or_a_weapon_class_there_is_no_plan(catalog):
    assert Planner(catalog).plan(Character("V")) is None
    assert Planner(catalog).plan(Character("V", archetype="netrunner")) is None
    assert Planner(catalog).plan(Character("V", weapon_class_1="smart")) is None


def test_build_composes_archetype_and_weapon_classes(catalog):
    archetype, handguns, smart = catalog.archetypes["netrunner"], catalog.weapon_classes["handguns"], catalog.weapon_classes["smart"]
    build = catalog.build("netrunner", ("handguns", "smart"))
    assert build.milestones[:len(archetype.milestones)] == archetype.milestones
    for attribute, milestone in build.milestones[len(archetype.milestones):]:
        assert (attribute, milestone) in handguns.milestones + smart.milestones
        assert not any(a == attribute and m >= milestone for a, m in archetype.milestones)
    weapon_parts = [i for i in handguns.implants + smart.implants if catalog.implants[i].slot in ("Braços", "Mãos")]
    assert set(build.implants[:len(set(weapon_parts))]) == set(weapon_parts)
    assert [i for i in build.implants if i in archetype.implants and i not in weapon_parts] == [i for i in archetype.implants if i not in weapon_parts]
    assert set(handguns.implants + smart.implants) <= set(build.implants)
    assert len(build.implants) == len(set(build.implants))
    assert all(w not in catalog.weapons or {"handguns", "smart"} & set(catalog.weapons[w].classes) for w in build.weapons)
    assert set(handguns.weapons) <= set(build.weapons)
    assert build.queues == archetype.queues and build.relic == archetype.relic


def test_build_scores_penalize_other_weapons_and_add_the_chosen_class(catalog):
    archetype, handguns = catalog.archetypes["netrunner"], catalog.weapon_classes["handguns"]
    build = catalog.build("netrunner", ("handguns",))
    other = next(n for n, v in catalog.perks.items() if v.weapons and "handguns" not in v.weapons and n in archetype.scores)
    assert build.scores.get(other, 0) == round(archetype.scores[other] * OTHER_WEAPON_FACTOR, 3)
    for pistol, score in handguns.scores.items():
        assert build.scores[pistol] == round(archetype.scores.get(pistol, 0) + score, 3)
    general = next(n for n, v in catalog.perks.items() if not v.weapons and n in archetype.scores and n not in handguns.scores)
    assert build.scores[general] == archetype.scores[general]


def test_every_archetype_suggests_existing_weapon_classes(catalog):
    for archetype in catalog.archetypes.values():
        assert archetype.weapon_classes and set(archetype.weapon_classes) <= set(catalog.weapon_classes)
        assert catalog.build(archetype.key, archetype.weapon_classes[:2]) is not None
    assert {a.group for a in catalog.archetypes.values()} == {"main", "theme"}
