"""Peças interativas do design system."""
from __future__ import annotations

from collections.abc import Callable

from nicegui import ui

EMITIR_MARCADO = "(e) => emit(e.target.checked)"


def html(conteudo: str, classes: str = "solto") -> ui.html:
    """Marcação própria, já escapada. A classe padrão não cria caixa no layout."""
    return ui.html(conteudo, sanitize=False).classes(classes)


def bloco(classes: str = "", marca: str = "div", estilo: str = "") -> ui.element:
    return ui.element(marca).classes(classes).style(estilo)


def botao(texto: str, ao_clicar: Callable[[], object], classes: str = "botao") -> ui.element:
    with ui.element("button").classes(classes).props("type=button").on("click", ao_clicar) as elemento:
        html(texto)
    return elemento


def caixa(marcada: bool, ao_mudar: Callable[[bool], object], ident: str, rotulo: str = "") -> ui.element:
    elemento = ui.element("input").props("type=checkbox").on("change", lambda e: ao_mudar(e.args), js_handler=EMITIR_MARCADO)
    elemento.props["checked"] = marcada
    elemento.props["data-id"] = ident
    if rotulo:
        elemento.props["aria-label"] = elemento.props["title"] = rotulo
    return elemento


def caixa_com_texto(texto: str, marcada: bool, ao_mudar: Callable[[bool], object], ident: str, classes: str = "checar nota") -> None:
    with bloco(classes, "label"):
        caixa(marcada, ao_mudar, ident)
        html(texto)


class CampoNumerico:
    """Só envia o valor ao sair do campo ou com Enter, para não julgar número pela metade."""

    def __init__(self, valor: int | None, maximo: int, ao_confirmar: Callable[[int | None], object], rotulo: str, dica: str = "") -> None:
        self._confirmado = valor
        self._ao_confirmar = ao_confirmar
        self._campo = ui.number(value=valor, max=maximo, precision=0, placeholder=dica or None).props("filled dense hide-bottom-space")
        self._campo.props["aria-label"] = rotulo
        self._campo.on("blur", self._confirmar).on("keydown.enter", self._confirmar)

    def mostrar(self, valor: int | None) -> None:
        self._confirmado = valor
        self._campo.value = valor

    def _confirmar(self) -> None:
        valor = None if self._campo.value is None else int(self._campo.value)
        if valor != self._confirmado:
            self._ao_confirmar(valor)
