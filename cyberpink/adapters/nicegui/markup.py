"""HTML of the pieces that only show data. All text goes through `esc`."""
from __future__ import annotations

import math
from collections.abc import Mapping
from html import escape as esc
from urllib.parse import quote

from ...application.ports import ImageStore
from ...domain.catalog import ATTRIBUTES, Acquisition, Catalog, Hack, Implant, Item, Perk, Weapon

TONE = {"Body": "body", "Reflexes": "reflexes", "Intelligence": "intelligence", "Technical Ability": "technique", "Cool": "moral", "Relic": "relic"}


def tone(tree: str) -> str:
    return f"--tone:var(--{TONE[tree]})"


def dual_name(item: Item) -> str:
    """Game name in pt-BR and, smaller, the original."""
    free = " · tradução livre" if isinstance(item, Hack | Implant) and item.free_translation else ""
    return esc(item.title) if item.title == item.name else f'{esc(item.title)} <span class="note">{esc(item.name)}{free}</span>'


def pips(perk: Perk) -> str:
    description = f"custa {perk.cost} pontos" if perk.cost > 1 else f"{perk.ranks} de {perk.ranks} ranks"
    return f'<span class="ranks" role="img" aria-label="{description}">{"<i></i>" * perk.points}</span>'


def thousands(number: int) -> str:
    return f"{number:,}".replace(",", ".")


class Images:
    """Only renders images whose file is in the store: a file not downloaded yet shows nothing instead of a broken image."""

    def __init__(self, catalog: Catalog, store: ImageStore) -> None:
        self._files = catalog.images
        self._store = store

    def image(self, group: str, name: str, css_class: str = "icon") -> str:
        file = self._files.get(group, {}).get(name)
        if file is None or self._store.get(file) is None:
            return ""
        return f'<img class="{css_class}" src="/img/{quote(file, safe="")}" alt="" loading="lazy" decoding="async" referrerpolicy="no-referrer">'

    def for_weapon(self, name: str, css_class: str) -> str:
        """The Lucy archetype uses an implant (Monowire) as a weapon."""
        return self.image("weapons", name, css_class) if name in self._files["weapons"] else self.image("cyberware", "Monowire", css_class)


def acquisition_html(acquisition: Acquisition) -> str:
    if not (acquisition.manual or acquisition.quests or acquisition.guides):
        return ""
    quests = "".join(f"<li>{esc(q.pt)}{'' if q.pt == q.en else f' <span class=\"note\">({esc(q.en)})</span>'}</li>" for q in acquisition.quests)
    guides = "".join(f'<li><a href="{esc(g.url)}" target="_blank" rel="noopener">{"▶ vídeo" if g.kind == "video" else "texto"}: {esc(g.title)}</a></li>' for g in acquisition.guides)
    return (f'<details><summary>Como conseguir</summary><div>{f"<p class=\"meta\">Missões</p><ul>{quests}</ul>" if quests else ""}'
            f'<p>{esc(acquisition.manual)}</p><ul>{guides}</ul></div></details>')


def weapon_details(weapon: Weapon | None) -> str:
    if weapon is None:
        return "<p>Instale nos braços; veja Cibernética.</p>"
    return f'<p class="meta">{esc(weapon.kind)}</p><p>{esc(weapon.obtain)}.</p><p class="note">{esc(weapon.availability)}</p>{acquisition_html(weapon.acquisition)}'


def radar(current: Mapping[str, int], target: Mapping[str, int] | None, catalog: Catalog) -> str:
    cx, cy, radius, sides = 165, 138, 92, len(ATTRIBUTES)

    def point(i: int, value: float) -> tuple[float, float]:
        angle = -math.pi / 2 + i * 2 * math.pi / sides
        return cx + math.cos(angle) * radius * value / 20, cy + math.sin(angle) * radius * value / 20

    def polygon(values: list[float], style: str) -> str:
        points = " ".join(f"{x:.1f},{y:.1f}" for x, y in (point(i, v) for i, v in enumerate(values)))
        return f'<polygon points="{points}" {style}/>'

    parts = [polygon([milestone] * sides, 'fill="none" stroke="var(--line)"') for milestone in (4, 9, 15, 20)]
    if target:
        parts.append(polygon([target[a] for a in ATTRIBUTES], 'fill="var(--acid)" fill-opacity=".14" stroke="var(--acid)" stroke-width="2" stroke-dasharray="5 4"'))
    parts.append(polygon([current[a] for a in ATTRIBUTES], 'fill="var(--pink)" fill-opacity=".55" stroke="var(--pink)" stroke-width="2.5"'))
    for i, attribute in enumerate(ATTRIBUTES):
        x, y = point(i, 24.5)
        anchor, offset = ("middle", 0) if abs(x - cx) < 9 else ("start", -16) if x > cx else ("end", 16)
        rises = f" → {target[attribute]}" if target and target[attribute] > current[attribute] else ""
        label = "Técnica" if attribute == "Technical Ability" else catalog.attribute_title(attribute)
        parts.append(f'<text x="{x + offset:.1f}" y="{y:.1f}" text-anchor="{anchor}">{label}</text>'
                     f'<text class="value" x="{x + offset:.1f}" y="{y + 17:.1f}" text-anchor="{anchor}" style="fill:var(--{TONE[attribute]})">{current[attribute]}{rises}</text>')
    return f'<svg class="radar" viewBox="0 0 330 270" role="img" aria-label="Atributos atuais e projetados">{"".join(parts)}</svg>'
