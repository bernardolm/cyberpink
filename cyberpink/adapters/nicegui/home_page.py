from __future__ import annotations

from collections.abc import Callable

from nicegui import ui

from ...application.characters import CharacterService
from ...domain.catalog import Catalog
from ...domain.character import Character
from ...domain.errors import DomainError
from .components import block, button, html
from .markup import Images, esc


class HomePage:
    def __init__(self, service: CharacterService, catalog: Catalog, images: Images) -> None:
        self._service = service
        self._catalog = catalog
        self._images = images

    def build(self) -> None:
        with block("view"):
            html('<div class="head"><div><h2>Personagens</h2><p>Cada um tem o próprio perfil, arquétipo, classes de arma e compras.</p></div></div>')
            with block("new"):
                name = ui.input(placeholder="Nome do novo personagem").props('filled dense maxlength=60 aria-label="Nome do novo personagem"')
                create = lambda: self._attempt(lambda: self._open(self._service.create(name.value).id))
                name.on("keydown.enter", create)
                button("Criar personagem", create)
            self._list_view()

    @ui.refreshable_method
    def _list_view(self) -> None:
        characters = self._service.list_all()
        if not characters:
            html('<p class="empty">Nenhum personagem ainda. Crie o primeiro acima.</p>')
        with block("cards"):
            for character in characters:
                self._card(character)

    def _card(self, p: Character) -> None:
        build = self._catalog.build(p.archetype, p.weapon_classes)
        archetype = self._catalog.archetypes.get(p.archetype or "")
        photo = self._images.for_weapon(build.weapons[0] if build and build.weapons else archetype.weapons[0], "photo") if archetype else ""
        title = build.name if build else archetype.name if archetype else "Sem arquétipo definido"
        with block("card character", "article"):
            with block().on("click", lambda: self._open(p.id)):
                html(f'{photo}<h3>{esc(p.name)}</h3><p class="meta">{esc(title)}</p>'
                     f'<p class="note">Nível {p.level} · {len(p.perks)} vantagens · {len(p.implants)} implantes</p>')
            with block("buttons"):
                button("Abrir", lambda: self._open(p.id))
                button("Renomear", lambda: self._rename(p), "button quiet")
                button("Duplicar", lambda: self._attempt(lambda: self._service.duplicate(p.id)), "button quiet")
                button("Excluir", lambda: self._delete(p), "button quiet")

    def _rename(self, p: Character) -> None:
        with ui.dialog(value=True) as dialog, block("panel"):
            html("<h3>Renomear personagem</h3>")
            name = ui.input(value=p.name).props('filled dense autofocus maxlength=60 aria-label="Nome"')
            self._actions(dialog, "Salvar", lambda: self._service.rename(p.id, name.value))

    def _delete(self, p: Character) -> None:
        with ui.dialog(value=True) as dialog, block("panel"):
            html(f"<h3>Excluir {esc(p.name)}?</h3><p>O perfil e tudo o que você marcou serão apagados. Não dá para desfazer.</p>")
            self._actions(dialog, "Excluir", lambda: self._service.delete(p.id))

    def _actions(self, dialog: ui.dialog, text: str, action: Callable[[], object]) -> None:
        def confirm() -> None:
            dialog.close()
            self._attempt(action)

        with block("buttons"):
            button(text, confirm)
            button("Cancelar", dialog.close, "button quiet")

    def _attempt(self, action: Callable[[], object]) -> None:
        try:
            action()
        except DomainError as error:
            ui.notify(str(error), type="warning", position="top")
        self._list_view.refresh()

    @staticmethod
    def _open(id: int) -> None:
        ui.navigate.to(f"/character/{id}")
