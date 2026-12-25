from __future__ import annotations

from collections.abc import Callable

from nicegui import ui

from ...aplicacao.personagens import GestaoDePersonagens
from ...dominio.catalogo import Catalogo
from ...dominio.erros import ErroDeDominio
from ...dominio.personagem import Personagem
from .componentes import bloco, botao, html
from .marcacao import Imagens, esc


class PaginaInicial:
    def __init__(self, gestao: GestaoDePersonagens, catalogo: Catalogo) -> None:
        self._gestao = gestao
        self._catalogo = catalogo
        self._imagens = Imagens(catalogo)

    def montar(self) -> None:
        with bloco("vista"):
            html('<div class="cabeca"><div><h2>Personagens</h2><p>Cada um tem o próprio perfil, estilo e compras.</p></div></div>')
            with bloco("novo"):
                nome = ui.input(placeholder="Nome do novo personagem").props('filled dense maxlength=60 aria-label="Nome do novo personagem"')
                criar = lambda: self._tentar(lambda: self._abrir(self._gestao.criar(nome.value).id))
                nome.on("keydown.enter", criar)
                botao("Criar personagem", criar)
            self._lista()

    @ui.refreshable_method
    def _lista(self) -> None:
        personagens = self._gestao.listar()
        if not personagens:
            html('<p class="vazio">Nenhum personagem ainda. Crie o primeiro acima.</p>')
        with bloco("cartas"):
            for personagem in personagens:
                self._carta(personagem)

    def _carta(self, p: Personagem) -> None:
        estilo = self._catalogo.estilos.get(p.estilo or "")
        foto = self._imagens.da_arma(estilo.armas[0], "foto") if estilo else ""
        with bloco("carta personagem", "article"):
            with bloco().on("click", lambda: self._abrir(p.id)):
                html(f'{foto}<h3>{esc(p.nome)}</h3><p class="meta">{esc(estilo.nome) if estilo else "Sem estilo definido"}</p>'
                     f'<p class="nota">Nível {p.nivel} · {len(p.vantagens)} vantagens · {len(p.implantes)} implantes</p>')
            with bloco("botoes"):
                botao("Abrir", lambda: self._abrir(p.id))
                botao("Renomear", lambda: self._renomear(p), "botao quieto")
                botao("Duplicar", lambda: self._tentar(lambda: self._gestao.duplicar(p.id)), "botao quieto")
                botao("Excluir", lambda: self._excluir(p), "botao quieto")

    def _renomear(self, p: Personagem) -> None:
        with ui.dialog(value=True) as dialogo, bloco("painel"):
            html("<h3>Renomear personagem</h3>")
            nome = ui.input(value=p.nome).props('filled dense autofocus maxlength=60 aria-label="Nome"')
            self._acoes(dialogo, "Salvar", lambda: self._gestao.renomear(p.id, nome.value))

    def _excluir(self, p: Personagem) -> None:
        with ui.dialog(value=True) as dialogo, bloco("painel"):
            html(f"<h3>Excluir {esc(p.nome)}?</h3><p>O perfil e tudo o que você marcou serão apagados. Não dá para desfazer.</p>")
            self._acoes(dialogo, "Excluir", lambda: self._gestao.excluir(p.id))

    def _acoes(self, dialogo: ui.dialog, texto: str, acao: Callable[[], object]) -> None:
        def confirmar() -> None:
            dialogo.close()
            self._tentar(acao)

        with bloco("botoes"):
            botao(texto, confirmar)
            botao("Cancelar", dialogo.close, "botao quieto")

    def _tentar(self, acao: Callable[[], object]) -> None:
        try:
            acao()
        except ErroDeDominio as erro:
            ui.notify(str(erro), type="warning", position="top")
        self._lista.refresh()

    @staticmethod
    def _abrir(id: int) -> None:
        ui.navigate.to(f"/personagem/{id}")
