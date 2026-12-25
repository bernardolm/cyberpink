from __future__ import annotations

import json
from collections.abc import Callable

from nicegui import ui

from ...aplicacao.personagens import EdicaoDePersonagem
from ...dominio.catalogo import ATRIBUTOS, MAXIMO_DE_ATRIBUTO, MINIMO_DE_ATRIBUTO, Catalogo, Estilo
from ...dominio.erros import ErroDeDominio
from ...dominio.personagem import LIMITES, Campo, Reset
from .componentes import CampoNumerico, bloco, html
from .contexto import Contexto
from .marcacao import Imagens, cor, esc, radar
from .vistas import arsenal, cibernetica, fontes, pendencias, roteiro, vantagens, veiculos

ABAS = {"Roteiro": roteiro, "Cibernética": cibernetica, "Arsenal e hacks": arsenal, "Vantagens": vantagens, "Veículos": veiculos, "Fontes": fontes, "Pendências": pendencias}
CAMPOS = {Campo.NIVEL: "Nível", Campo.CREDIBILIDADE: "Credibilidade", Campo.PONTOS_DE_ATRIBUTO: "Atributo a gastar", Campo.PONTOS_DE_VANTAGEM: "Vantagem (total)", Campo.PONTOS_DO_RELIC: "Relic (total)"}
RESETS = {Reset.DESCONHECIDO: "Não sei", Reset.DISPONIVEL: "Disponível", Reset.USADO: "Já usado"}
MARCOS = (4, 9, 15, 20)


class PaginaDoPersonagem:
    def __init__(self, edicao: EdicaoDePersonagem, catalogo: Catalogo) -> None:
        self._edicao = edicao
        self._imagens = Imagens(catalogo)
        self._catalogo = catalogo
        self._contexto = Contexto(edicao, catalogo, self._imagens, self._mudar)
        self._campos: dict[Campo, CampoNumerico] = {}
        self._atributos: dict[str, CampoNumerico] = {}
        self._aba = "Roteiro"

    def montar(self) -> None:
        with bloco("mesa"):
            with bloco("painel", "section"):
                self._perfil()
            with bloco("painel", "section"):
                html("<h2>Como você quer jogar</h2>")
                self._estilos()
                self._resumo()
        self._abas()
        with bloco("vista", "section"):
            self._vista()

    # ---------- mudanças ----------
    def _mudar(self, acao: Callable[[], object]) -> None:
        """Toda alteração passa por aqui: grava, ou explica por que o jogo não permite."""
        try:
            acao()
        except ErroDeDominio as erro:
            ui.notify(str(erro), type="warning", position="top", multi_line=True, timeout=7000, close_button="Fechar")
        self._atualizar()

    def _atualizar(self) -> None:
        p = self._edicao.personagem
        for campo, controle in self._campos.items():
            controle.mostrar(getattr(p, campo.value))
        for atributo, controle in self._atributos.items():
            controle.mostrar(p.atributos[atributo])
        self._radar.refresh()
        self._pinos.refresh()
        self._resumo.refresh()
        self._vista.refresh()
        ui.run_javascript('restaurarVista()')

    # ---------- perfil ----------
    def _perfil(self) -> None:
        p = self._edicao.personagem
        html("<h2>Perfil</h2>")
        self._radar()
        with bloco():
            for atributo in ATRIBUTOS:
                self._atributo(atributo)
        with bloco("campos"):
            for campo, rotulo in CAMPOS.items():
                with bloco("campo"):
                    html(f"<label>{rotulo}</label>")
                    self._campos[campo] = CampoNumerico(getattr(p, campo.value), LIMITES[campo][1], lambda v, campo=campo: self._mudar(lambda: self._edicao.definir(campo, v)), rotulo)
            with bloco("campo"):
                html("<label>Reset de atributos</label>")
                ui.select(RESETS, value=p.reset, on_change=lambda e: self._mudar(lambda: self._edicao.informar_reset(e.value))).props('filled dense options-dense aria-label="Reset de atributos"')
        html('<p class="nota">Vantagem e Relic: o total, contando o que você já gastou. Atributo: só o que ainda não gastou. Depois de marcar um gasto, estes números só podem crescer.</p>')

    @ui.refreshable_method
    def _radar(self) -> None:
        plano = self._edicao.plano
        html(radar(self._edicao.personagem.atributos, plano.atributos.alvo if plano else None))

    def _atributo(self, atributo: str) -> None:
        with bloco("atributo", estilo=cor(atributo)):
            html(f'<b>{self._imagens.de("atributos", atributo, "icone mini")}{atributo}</b>')
            with bloco("passo"):
                self._botao_de_passo(atributo, -1, "−", "Diminuir")
                self._atributos[atributo] = CampoNumerico(self._edicao.personagem.atributos[atributo], MAXIMO_DE_ATRIBUTO,
                                                          lambda v: self._mudar(lambda: self._edicao.definir_atributo(atributo, v)), atributo)
                self._botao_de_passo(atributo, 1, "+", "Aumentar")
            self._pinos(atributo)

    def _botao_de_passo(self, atributo: str, passo: int, sinal: str, verbo: str) -> None:
        def mover() -> None:
            novo = self._edicao.personagem.atributos[atributo] + passo
            if MINIMO_DE_ATRIBUTO <= novo <= MAXIMO_DE_ATRIBUTO:
                self._mudar(lambda: self._edicao.definir_atributo(atributo, novo))

        with ui.element("button").on("click", mover) as elemento:
            html(sinal)
        elemento.props["type"], elemento.props["aria-label"] = "button", f"{verbo} {atributo}"

    @ui.refreshable_method
    def _pinos(self, atributo: str) -> None:
        plano, tem = self._edicao.plano, self._edicao.personagem.atributos[atributo]
        alvo = plano.atributos.alvo[atributo] if plano else tem
        classes = (" ".join(filter(None, ("marco" if n in MARCOS else "", "tem" if n <= tem else "ganha" if n <= alvo else ""))) for n in range(1, MAXIMO_DE_ATRIBUTO + 1))
        html("".join(f'<i class="{c}"></i>' for c in classes), "pinos")

    # ---------- estilo ----------
    def _estilos(self) -> None:
        with bloco("estilos").props('role=radiogroup aria-label="Estilo de personagem"'):
            for estilo in self._catalogo.estilos.values():
                self._estilo(estilo)

    def _estilo(self, estilo: Estilo) -> None:
        with bloco("estilo", "label"):
            opcao = ui.element("input").props("type=radio name=estilo").on("change", lambda: self._mudar(lambda: self._edicao.escolher_estilo(estilo.chave)))
            opcao.props["checked"] = estilo.chave == self._edicao.personagem.estilo
            html(f'{self._imagens.da_arma(estilo.armas[0], "foto-estilo")}<strong>{esc(estilo.nome)}</strong><span>{esc(estilo.resumo)}</span>')

    @ui.refreshable_method
    def _resumo(self) -> None:
        if self._edicao.plano is None:
            return html('<p class="vazio">Escolha um estilo para gerar o roteiro.</p>') and None
        e = self._edicao.plano.estilo
        dados = {"Sistema operacional": e.sistema, "Dificuldade": e.dificuldade, "Builds comparadas": f"{e.fontes} fontes", "Confiança": e.confianca}
        html('<dl class="resumo">' + "".join(f"<div><dt>{k}</dt><dd>{esc(v)}</dd></div>" for k, v in dados.items()) + "</dl>"
             + "".join(f'<p><b>{k}</b> {esc(v)}</p>' for k, v in {"Como joga.": e.ciclo, "Limite.": e.fraqueza, "Variações.": e.variacoes}.items()))

    # ---------- abas ----------
    @ui.refreshable_method
    def _abas(self) -> None:
        with bloco("abas").props('role=tablist aria-label="Seções do plano"'):
            for nome in ABAS:
                with ui.element("button").on("click", lambda nome=nome: self._abrir(nome)) as elemento:
                    html(nome)
                elemento.props["role"], elemento.props["aria-selected"] = "tab", json.dumps(nome == self._aba)

    def _abrir(self, nome: str) -> None:
        self._aba = nome
        self._abas.refresh()
        self._vista.refresh()

    @ui.refreshable_method
    def _vista(self) -> None:
        ABAS[self._aba].mostrar(self._contexto)
