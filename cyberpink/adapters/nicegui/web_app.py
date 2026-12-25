"""Pages, static files and local server."""
from __future__ import annotations

from pathlib import Path

from fastapi import HTTPException
from fastapi.responses import FileResponse, RedirectResponse, Response
from nicegui import app, ui
from starlette.middleware.trustedhost import TrustedHostMiddleware

from ...application.characters import CharacterService
from ...application.ports import ImageStore
from ...domain.catalog import Catalog
from ...domain.errors import CharacterNotFound
from .character_page import CharacterPage
from .components import block, html
from .home_page import HomePage
from .markup import esc

STYLE_DIR = Path(__file__).with_name("style")
HIDE_BROKEN_IMAGE = "<script>document.addEventListener('error', e => { if (e.target.tagName === 'IMG') e.target.style.visibility = 'hidden'; }, true)</script>"
# The list is rebuilt on every toggle; the page must not scroll or lose the focused item.
KEEP_POSITION = '''<script>
let focusedItem = null
document.addEventListener('change', e => {
  focusedItem = e.target.dataset.id
  const view = document.querySelector('.view')
  if (focusedItem && view) view.style.minHeight = view.offsetHeight + 'px'
}, true)
function restoreView() {
  requestAnimationFrame(() => {
    if (focusedItem) document.querySelector(`[data-id="${CSS.escape(focusedItem)}"]`)?.focus({ preventScroll: true })
    focusedItem = null
    document.querySelector('.view').style.minHeight = ''
  })
}
</script>'''
CREDIT = ('Trabalho de fã, não oficial e sem aprovação ou endosso da CD PROJEKT RED. As imagens são do jogo Cyberpunk 2077 e vêm da '
           '<a href="https://cyberpunk.fandom.com" target="_blank" rel="noopener">Cyberpunk Wiki</a>.')


class WebApp:
    def __init__(self, service: CharacterService, catalog: Catalog, images: ImageStore, fonts: Path) -> None:
        self.service = service
        self._catalog = catalog
        self._images = images
        self._fonts = fonts

    def register(self) -> None:
        app.add_static_files("/fonts", self._fonts)
        app.get("/img/{file}")(self._image)
        ui.page("/", title="Cyberpink")(self._home)
        ui.page("/character/{id}")(self._character)

    def serve(self, host: str, port: int) -> None:
        # Reject other host names: a site open in the browser cannot reach the app through forged DNS.
        app.add_middleware(TrustedHostMiddleware, allowed_hosts=["localhost", "127.0.0.1"])
        ui.run(host=host, port=port, title="Cyberpink", dark=True, language="pt-BR", reload=False, show=False, favicon="🎯")

    def _home(self) -> None:
        with self._frame("Cyberpink", "Planeje builds de Cyberpunk 2077. Diga onde V está e como quer jogar; o roteiro sai em ordem de compra."):
            HomePage(self.service, self._catalog).build()

    def _character(self, id: int) -> None:
        try:
            editor = self.service.open(id)
        except CharacterNotFound:
            return ui.navigate.to("/")
        ui.page_title(f"{editor.character.name} · Cyberpink")
        with self._frame(esc(editor.character.name), '<a class="back" href="/">← Todos os personagens</a>'):
            CharacterPage(editor, self._catalog).build()

    def _frame(self, title: str, text: str) -> ui.element:
        for file in ("tokens.css", "components.css", "quasar.css"):
            ui.add_css(STYLE_DIR / file)
        ui.add_head_html(HIDE_BROKEN_IMAGE + KEEP_POSITION)
        html(f'<header class="header band"><div class="header-row"><div><h1>{title}</h1><p>{text}</p></div></div></header>')
        content = block("band", "main")
        html(f'<footer class="band note footer">{CREDIT}</footer>')
        return content

    def _image(self, file: str) -> Response:
        try:
            local = self._images.get(file)
        except KeyError:
            raise HTTPException(404) from None
        if local is None:
            # No local copy: the browser fetches straight from the origin.
            return RedirectResponse(self._images.origin(file))
        return FileResponse(local, headers={"Cache-Control": "max-age=86400"})
