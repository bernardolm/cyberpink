"""Texts to take the plan out of the app."""
from __future__ import annotations

import json

from ..domain.catalog import Catalog
from ..domain.character import Character
from ..domain.planner import Plan


def roadmap_as_text(character: Character, plan: Plan, catalog: Catalog) -> str:
    spends = 0
    rows = [f"{character.name}: {plan.build.name}, nível {character.level}", "", "ATRIBUTOS"]
    rows += [f"{catalog.attribute_title(x.attribute)} {x.from_value} → {x.to_value}" if x.rises else f"{catalog.attribute_title(x.attribute)} {x.to_value} (manter)"
             for x in plan.attributes.rows]
    rows += ["", "VANTAGENS"]
    for v in plan.perks.order:
        spends += v.points
        rows.append(f"{spends}. {v.title} {v.ranks}/{v.ranks} ({catalog.attribute_title(v.tree)}){_already_have(v.name in character.perks)}")
    rows += ["", "RELIC", *(f"{v.title} ({v.points}){_already_have(v.name in character.perks)}" for v in plan.relic.order)]
    rows += ["", "CIBERNÉTICA", *(f"{i.implant.title} ({i.cost}){_already_have(i.implant.name in character.implants)}" for i in plan.cyberware.items)]
    return "\n".join(rows)


def agent_request(character: Character, catalog: Catalog) -> str:
    data = {
        "name": character.name, "level": character.level, "streetCred": character.street_cred, "attributes": {catalog.attribute_title(a): v for a, v in character.attributes.items()},
        "attributePoints": character.attribute_points, "perkPoints": character.perk_points, "relicPoints": character.relic_points,
        "capacity": character.capacity, "reset": character.reset.value,
        "archetype": character.archetype, "weaponClasses": list(character.weapon_classes),
        "perks": sorted(character.perks), "implants": sorted(character.implants), "weapons": sorted(character.weapons),
        "vehicles": sorted(character.vehicles),
    }
    return f"Leia docs/knowledge/base.md e siga a seção 1. Monte a melhor build para este personagem:\n\n{json.dumps(data, ensure_ascii=False, indent=2)}"


def _already_have(has: bool) -> str:
    return " [já tenho]" if has else ""
