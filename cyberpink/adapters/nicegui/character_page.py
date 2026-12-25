from __future__ import annotations

import json
from collections.abc import Callable

from nicegui import ui

from ...application.characters import CharacterEditor
from ...domain.catalog import ATTRIBUTES, MAX_ATTRIBUTE, MIN_ATTRIBUTE, Catalog, Style
from ...domain.character import LIMITS, Field, Reset
from ...domain.errors import DomainError
from .components import NumberField, block, html
from .context import Context
from .markup import Images, esc, radar, tone
from .views import cyberware, pending, perks, roadmap, sources, vehicles, weapons

TABS = {"roadmap": ("Roteiro", roadmap), "cyberware": ("Cibernética", cyberware), "weapons": ("Arsenal e hacks", weapons), "perks": ("Vantagens", perks),
        "vehicles": ("Veículos", vehicles), "sources": ("Fontes", sources), "pending": ("Pendências", pending)}
FIELD_LABELS = {Field.LEVEL: "Nível", Field.STREET_CRED: "Credibilidade", Field.ATTRIBUTE_POINTS: "Atributo a gastar", Field.PERK_POINTS: "Vantagem (total)", Field.RELIC_POINTS: "Relic (total)"}
RESETS = {Reset.UNKNOWN: "Não sei", Reset.AVAILABLE: "Disponível", Reset.USED: "Já usado"}
MILESTONES = (4, 9, 15, 20)


class CharacterPage:
    def __init__(self, editor: CharacterEditor, catalog: Catalog) -> None:
        self._editor = editor
        self._images = Images(catalog)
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
                self._styles()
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

    def _refresh_all(self) -> None:
        p = self._editor.character
        for field, control in self._fields.items():
            control.show(getattr(p, field.value))
        for attribute, control in self._attributes.items():
            control.show(p.attributes[attribute])
        self._radar.refresh()
        self._pins.refresh()
        self._summary.refresh()
        self._view.refresh()
        ui.run_javascript('restoreView()')

    # ---------- profile ----------
    def _profile(self) -> None:
        p = self._editor.character
        html("<h2>Perfil</h2>")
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

    # ---------- style ----------
    def _styles(self) -> None:
        with block("styles").props('role=radiogroup aria-label="Estilo de personagem"'):
            for style in self._catalog.styles.values():
                self._style(style)

    def _style(self, style: Style) -> None:
        with block("style", "label"):
            option = ui.element("input").props("type=radio name=style").on("change", lambda: self._change(lambda: self._editor.choose_style(style.key)))
            option.props["checked"] = style.key == self._editor.character.style
            html(f'{self._images.for_weapon(style.weapons[0], "style-photo")}<strong>{esc(style.name)}</strong><span>{esc(style.summary)}</span>')

    @ui.refreshable_method
    def _summary(self) -> None:
        if self._editor.plan is None:
            return html('<p class="empty">Escolha um estilo para gerar o roteiro.</p>') and None
        e = self._editor.plan.style
        data = {"Sistema operacional": e.system, "Dificuldade": e.difficulty, "Builds comparadas": f"{e.sources} fontes", "Confiança": e.confidence}
        html('<dl class="summary">' + "".join(f"<div><dt>{k}</dt><dd>{esc(v)}</dd></div>" for k, v in data.items()) + "</dl>"
             + "".join(f'<p><b>{k}</b> {esc(v)}</p>' for k, v in {"Como joga.": e.cycle, "Limite.": e.weakness, "Variações.": e.variations}.items()))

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
