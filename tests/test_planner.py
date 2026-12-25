import random

import pytest

from cyberpink.domain.catalog import ATTRIBUTES
from cyberpink.domain.character import Character
from cyberpink.domain.planner import Planner


def draw(catalog, seed):
    r = random.Random(seed)
    p = Character("V", level=r.randint(1, 60), style=r.choice(list(catalog.styles)), attribute_points=r.randint(0, 40), relic_points=r.randint(0, 15))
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
    assert {i.implant.name for i in plan.cyberware.inside} >= p.implants


def test_marking_what_the_plan_asked_does_not_change_the_plan(catalog):
    p = Character("V", level=44, style="ghost", perk_points=42)
    p.attributes = dict(zip(ATTRIBUTES, (3, 3, 15, 16, 20)))
    before = Planner(catalog).plan(p).perks
    p.perks = {v.name for v in before.order[:20]}
    assert Planner(catalog).plan(p).perks == before


def test_painkiller_does_not_appear_with_body_3(catalog):
    p = Character("V", level=44, style="ghost", perk_points=42, attribute_points=8)
    p.attributes = dict(zip(ATTRIBUTES, (3, 3, 15, 16, 20)))
    assert "Painkiller" not in Planner(catalog).plan(p).names


def test_without_a_style_there_is_no_plan(catalog):
    assert Planner(catalog).plan(Character("V")) is None
