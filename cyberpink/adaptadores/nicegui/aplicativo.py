"""Páginas, arquivos estáticos e servidor local."""
from __future__ import annotations

from pathlib import Path

from fastapi import HTTPException
from fastapi.responses import FileResponse, RedirectResponse, Response
from nicegui import app, ui
from starlette.middleware.trustedhost import TrustedHostMiddleware

from ...aplicacao.personagens import GestaoDePersonagens
from ...aplicacao.portas import AcervoDeImagens
from ...dominio.catalogo import Catalogo
from ...dominio.erros import PersonagemInexistente
from .componentes import bloco, html
from .marcacao import esc
from .pagina_do_personagem import PaginaDoPersonagem
from .pagina_inicial import PaginaInicial

ESTILO = Path(__file__).with_name("estilo")
ESCONDER_IMAGEM_QUEBRADA = "<script>document.addEventListener('error', e => { if (e.target.tagName === 'IMG') e.target.style.visibility = 'hidden'; }, true)</script>"
# A lista é refeita a cada marcação; a página não pode rolar nem perder o item focado.
MANTER_POSICAO = '''<script>
let itemFocado = null
document.addEventListener('change', e => {
  itemFocado = e.target.dataset.id
  const vista = document.querySelector('.vista')
  if (itemFocado && vista) vista.style.minHeight = vista.offsetHeight + 'px'
}, true)
function restaurarVista() {
  requestAnimationFrame(() => {
    if (itemFocado) document.querySelector(`[data-id="${CSS.escape(itemFocado)}"]`)?.focus({ preventScroll: true })
    itemFocado = null
    document.querySelector('.vista').style.minHeight = ''
  })
}
</script>'''
CREDITO = ('Trabalho de fã, não oficial e sem aprovação ou endosso da CD PROJEKT RED. As imagens são do jogo Cyberpunk 2077 e vêm da '
           '<a href="https://cyberpunk.fandom.com" target="_blank" rel="noopener">Cyberpunk Wiki</a>.')


class Aplicativo:
    def __init__(self, gestao: GestaoDePersonagens, catalogo: Catalogo, imagens: AcervoDeImagens, fontes: Path) -> None:
        self.gestao = gestao
        self._catalogo = catalogo
        self._imagens = imagens
        self._fontes = fontes

    def registrar(self) -> None:
        app.add_static_files("/fontes", self._fontes)
        app.get("/img/{arquivo}")(self._imagem)
        ui.page("/", title="Cyberpink")(self._inicial)
        ui.page("/personagem/{id}")(self._personagem)

    def servir(self, porta: int, abrir_navegador: bool = True) -> None:
        # Só esta máquina acessa, e só pelo endereço local.
        app.add_middleware(TrustedHostMiddleware, allowed_hosts=["localhost", "127.0.0.1"])
        ui.run(host="127.0.0.1", port=porta, title="Cyberpink", dark=True, language="pt-BR", reload=False, show=abrir_navegador, favicon="🎯")

    def _inicial(self) -> None:
        with self._moldura("Cyberpink", "Planeje builds de Cyberpunk 2077. Diga onde V está e como quer jogar; o roteiro sai em ordem de compra."):
            PaginaInicial(self.gestao, self._catalogo).montar()

    def _personagem(self, id: int) -> None:
        try:
            edicao = self.gestao.abrir(id)
        except PersonagemInexistente:
            return ui.navigate.to("/")
        ui.page_title(f"{edicao.personagem.nome} · Cyberpink")
        with self._moldura(esc(edicao.personagem.nome), '<a class="voltar" href="/">← Todos os personagens</a>'):
            PaginaDoPersonagem(edicao, self._catalogo).montar()

    def _moldura(self, titulo: str, texto: str) -> ui.element:
        for arquivo in ("tokens.css", "componentes.css", "quasar.css"):
            ui.add_css(ESTILO / arquivo)
        ui.add_head_html(ESCONDER_IMAGEM_QUEBRADA + MANTER_POSICAO)
        html(f'<header class="topo faixa"><div class="topo-linha"><div><h1>{titulo}</h1><p>{texto}</p></div></div></header>')
        conteudo = bloco("faixa", "main")
        html(f'<footer class="faixa nota rodape">{CREDITO}</footer>')
        return conteudo

    def _imagem(self, arquivo: str) -> Response:
        try:
            local = self._imagens.obter(arquivo)
        except KeyError:
            raise HTTPException(404) from None
        if local is None:
            # Sem cópia local: o navegador busca direto na origem.
            return RedirectResponse(self._imagens.origem(arquivo))
        return FileResponse(local, headers={"Cache-Control": "max-age=86400"})
