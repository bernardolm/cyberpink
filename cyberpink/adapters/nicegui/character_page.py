from __future__ import annotations

import json
from collections.abc import Callable

from nicegui import ui

from ...application.characters import CharacterEditor
from ...domain.catalog import ATTRIBUTES, MAX_ATTRIBUTE, MIN_ATTRIBUTE, Archetype, Catalog, WeaponClass
from ...domain.character import LIMITS, MAX_WEAPON_CLASSES, Field, Reset
from ...domain.errors import DomainError
from .components import NumberField, block, button, checkbox, html
from .context import Context
from .markup import Images, esc, radar, tone
from .views import cyberware, perks, roadmap, sources, vehicles, weapons

TABS = {"roadmap": ("Roteiro", roadmap), "cyberware": ("Cibernética", cyberware), "weapons": ("Arsenal e hacks", weapons), "perks": ("Vantagens", perks),
        "vehicles": ("Veículos", vehicles), "sources": ("Fontes", sources)}
FIELD_LABELS = {Field.LEVEL: "Nível", Field.STREET_CRED: "Credibilidade", Field.ATTRIBUTE_POINTS: "Atributo a gastar", Field.PERK_POINTS: "Vantagem (total)", Field.RELIC_POINTS: "Relic (total)"}
RESETS = {Reset.UNKNOWN: "Não sei", Reset.AVAILABLE: "Disponível", Reset.USED: "Já usado"}
MILESTONES = (4, 9, 15, 20)


class CharacterPage:
    def __init__(self, editor: CharacterEditor, catalog: Catalog, images: Images) -> None:
        self._editor = editor
        self._images = images
        self._catalog = catalog
        self._context = Context(editor, catalog, self._images, self._change)
        self._fields: dict[Field, NumberField] = {}
        self._attributes: dict[str, NumberField] = {}
        self._tab = "roadmap"

    def build(self) -> None:
        with block("desk"):
            with block("panel", "section"):
                self._profile()
            with block("panel", "section"):
                html("<h2>Como você quer jogar</h2>")
                self._archetypes()
                self._weapon_classes()
                self._summary()
        self._tabs()
        with block("view", "section"):
            self._view()

    # ---------- changes ----------
    def _change(self, action: Callable[[], object]) -> None:
        """Every change goes through here: it saves, or explains why the game does not allow it."""
        try:
            action()
        except DomainError as error:
            ui.notify(str(error), type="warning", position="top", multi_line=True, timeout=7000, close_button="Fechar")
        self._refresh_all()

    def _save(self) -> None:
        try:
            self._editor.save()
        except Exception as error:  # noqa: BLE001 - shows any storage failure to the player
            ui.notify(f"Não foi possível salvar: {error}", type="negative", position="top", close_button="Fechar")
            return
        ui.notify("Salvo.", type="positive", position="top")

    def _refresh_all(self) -> None:
        p = self._editor.character
        for field, control in self._fields.items():
            control.show(getattr(p, field.value))
        for attribute, control in self._attributes.items():
            control.show(p.attributes[attribute])
        self._radar.refresh()
        self._pins.refresh()
        self._weapon_classes.refresh()
        self._summary.refresh()
        self._view.refresh()
        ui.run_javascript('restoreView()')

    # ---------- profile ----------
    def _profile(self) -> None:
        p = self._editor.character
        with block("head"):
            html("<h2>Perfil</h2>")
            button("Salvar agora", self._save, "button quiet")
        self._radar()
        with block():
            for attribute in ATTRIBUTES:
                self._attribute(attribute)
        with block("fields"):
            for field, label in FIELD_LABELS.items():
                with block("field"):
                    html(f"<label>{label}</label>")
                    self._fields[field] = NumberField(getattr(p, field.value), LIMITS[field][1], lambda v, field=field: self._change(lambda: self._editor.set_value(field, v)), label)
            with block("field"):
                html("<label>Reset de atributos</label>")
                ui.select(RESETS, value=p.reset, on_change=lambda e: self._change(lambda: self._editor.set_reset(e.value))).props('filled dense options-dense aria-label="Reset de atributos"')
        html('<p class="note">Vantagem e Relic: o total, contando o que você já gastou. Atributo: só o que ainda não gastou. Depois de marcar um gasto, estes números só podem crescer.</p>')

    @ui.refreshable_method
    def _radar(self) -> None:
        plan = self._editor.plan
        html(radar(self._editor.character.attributes, plan.attributes.target if plan else None, self._catalog))

    def _attribute(self, attribute: str) -> None:
        with block("attribute", style=tone(attribute)):
            html(f'<b>{self._images.image("attributes", attribute, "icon mini")}{self._catalog.attribute_title(attribute)}</b>')
            with block("step"):
                self._step_button(attribute, -1, "−", "Diminuir")
                self._attributes[attribute] = NumberField(self._editor.character.attributes[attribute], MAX_ATTRIBUTE,
                                                          lambda v: self._change(lambda: self._editor.set_attribute(attribute, v)), self._catalog.attribute_title(attribute))
                self._step_button(attribute, 1, "+", "Aumentar")
            self._pins(attribute)

    def _step_button(self, attribute: str, step: int, sign: str, verb: str) -> None:
        def move() -> None:
            new = self._editor.character.attributes[attribute] + step
            if MIN_ATTRIBUTE <= new <= MAX_ATTRIBUTE:
                self._change(lambda: self._editor.set_attribute(attribute, new))

        with ui.element("button").on("click", move) as element:
            html(sign)
        element.props["type"], element.props["aria-label"] = "button", f"{verb} {self._catalog.attribute_title(attribute)}"

    @ui.refreshable_method
    def _pins(self, attribute: str) -> None:
        plan, has = self._editor.plan, self._editor.character.attributes[attribute]
        target = plan.attributes.target[attribute] if plan else has
        classes = (" ".join(filter(None, ("milestone" if n in MILESTONES else "", "has" if n <= has else "gain" if n <= target else ""))) for n in range(1, MAX_ATTRIBUTE + 1))
        html("".join(f'<i class="{c}"></i>' for c in classes), "pins")

    # ---------- build ----------
    def _archetypes(self) -> None:
        html("<h3>1. Arquétipo</h3>")
        for group, title in (("main", ""), ("theme", "Temáticos")):
            if title:
                html(f'<p class="note">{title}</p>')
            with block("archetypes").props(f'role=radiogroup aria-label="Arquétipo{f" {title.lower()}" if title else ""}"'):
                for archetype in self._catalog.archetypes.values():
                    if archetype.group == group:
                        self._archetype(archetype)

    def _archetype(self, archetype: Archetype) -> None:
        with block("archetype", "label"):
            option = ui.element("input").props("type=radio name=archetype").on("change", lambda: self._change(lambda: self._editor.choose_archetype(archetype.key)))
            option.props["checked"] = archetype.key == self._editor.character.archetype
            html(f'{self._images.for_weapon(archetype.weapons[0], "archetype-photo")}<strong>{esc(archetype.name)}</strong>'
                 f'<span>{esc(archetype.summary)}</span><em>{esc(archetype.system)}</em>')

    @ui.refreshable_method
    def _weapon_classes(self) -> None:
        p = self._editor.character
        archetype = self._catalog.archetypes.get(p.archetype or "")
        suggested = archetype.weapon_classes if archetype else ()
        html(f"<h3>2. Classes de arma</h3><p class=\"note\">Escolha 1 ou {MAX_WEAPON_CLASSES}; a primeira marcada é a principal.</p>")
        with block("chips").props('role=group aria-label="Classes de arma"'):
            for weapon_class in self._catalog.weapon_classes.values():
                self._weapon_class(weapon_class, weapon_class.key in p.weapon_classes, weapon_class.key in suggested)

    def _weapon_class(self, weapon_class: WeaponClass, checked: bool, suggested: bool) -> None:
        with block("chip", "label").props(f'title="{esc(weapon_class.summary)}"'):
            checkbox(checked, lambda _: self._change(lambda: self._editor.toggle_weapon_class(weapon_class.key)), f"weapon-class-{weapon_class.key}")
            html(f'{esc(weapon_class.name)}{" <em>sugerida</em>" if suggested else ""}')

    @ui.refreshable_method
    def _summary(self) -> None:
        if self._editor.plan is None:
            return html('<p class="empty">Escolha um arquétipo e ao menos uma classe de arma para gerar o roteiro.</p>') and None
        e = self._editor.plan.build.archetype
        data = {"Sistema operacional": e.system, "Dificuldade": e.difficulty, "Builds comparadas": f"{e.sources} fontes", "Confiança": e.confidence}
        classes = ", ".join(c.name for c in self._editor.plan.build.weapon_classes)
        attributes = " > ".join(self._catalog.attribute_title(a) for a in e.attribute_order)
        texts = {"Com o que luta.": classes, "Prioridade de atributos.": attributes, "Ranking nas fontes.": e.tier,
                 "Como joga.": e.cycle, "Limite.": e.weakness, "Variações.": e.variations}
        links = " ".join(f'<a href="{esc(url)}" target="_blank" rel="noopener">[{i}]</a>' for i, url in enumerate(e.references, 1))
        html('<dl class="summary">' + "".join(f"<div><dt>{k}</dt><dd>{esc(v)}</dd></div>" for k, v in data.items()) + "</dl>"
             + "".join(f'<p><b>{k}</b> {esc(v)}</p>' for k, v in texts.items() if v)
             + (f'<p class="note"><b>Fontes da pesquisa.</b> {links}</p>' if links else ""))

    # ---------- tabs ----------
    @ui.refreshable_method
    def _tabs(self) -> None:
        with block("tabs").props('role=tablist aria-label="Seções do plano"'):
            for key, (label, _) in TABS.items():
                with ui.element("button").on("click", lambda key=key: self._open(key)) as element:
                    html(label)
                element.props["role"], element.props["aria-selected"] = "tab", json.dumps(key == self._tab)

    def _open(self, key: str) -> None:
        self._tab = key
        self._tabs.refresh()
        self._view.refresh()

    @ui.refreshable_method
    def _view(self) -> None:
        TABS[self._tab][1].show(self._context)
