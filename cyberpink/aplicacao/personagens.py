"""Casos de uso: gerenciar personagens e editar um deles."""
from __future__ import annotations

from collections.abc import Callable
from copy import deepcopy

from ..dominio.catalogo import Catalogo
from ..dominio.erros import ErroDeDominio
from ..dominio.personagem import Campo, Ficha, Personagem, Piso, Reset
from ..dominio.planejador import Plano, Planejador
from .portas import RepositorioDePersonagens


class GestaoDePersonagens:
    def __init__(self, repositorio: RepositorioDePersonagens, catalogo: Catalogo) -> None:
        self._repositorio = repositorio
        self._catalogo = catalogo

    def listar(self) -> list[Personagem]:
        return self._repositorio.listar()

    def criar(self, nome: str, estilo: str | None = None) -> Personagem:
        personagem = Personagem(self._validar(nome), estilo=estilo)
        self._repositorio.salvar(personagem)
        return personagem

    def duplicar(self, id: int) -> Personagem:
        copia = deepcopy(self._repositorio.obter(id))
        copia.id, copia.nome = None, f"{copia.nome} (cópia)"
        self._repositorio.salvar(copia)
        return copia

    def renomear(self, id: int, nome: str) -> None:
        personagem = self._repositorio.obter(id)
        personagem.nome = self._validar(nome)
        self._repositorio.salvar(personagem)

    def excluir(self, id: int) -> None:
        self._repositorio.excluir(id)

    def abrir(self, id: int) -> EdicaoDePersonagem:
        return EdicaoDePersonagem(self._repositorio.obter(id), self._repositorio, self._catalogo)

    @staticmethod
    def _validar(nome: str) -> str:
        if not (nome := (nome or "").strip()):
            raise ErroDeDominio("Dê um nome ao personagem.")
        return nome[:60]


class EdicaoDePersonagem:
    """Um personagem aberto. Cada mudança aceita é gravada e gera um novo plano."""

    def __init__(self, personagem: Personagem, repositorio: RepositorioDePersonagens, catalogo: Catalogo) -> None:
        self.personagem = personagem
        self._repositorio = repositorio
        self._ficha = Ficha(personagem, catalogo)
        self._planejador = Planejador(catalogo)
        self.plano: Plano | None = self._planejador.planejar(personagem)

    def piso(self, campo: Campo) -> Piso:
        return self._ficha.piso(campo)

    def piso_do_atributo(self, atributo: str) -> Piso:
        return self._ficha.piso_do_atributo(atributo)

    def definir(self, campo: Campo, valor: int | None) -> None:
        self._mudar(lambda: self._ficha.definir(campo, valor))

    def definir_atributo(self, atributo: str, valor: int | None) -> None:
        self._mudar(lambda: self._ficha.definir_atributo(atributo, valor))

    def gastar_atributo(self, atributo: str, para: int) -> None:
        self._mudar(lambda: self._ficha.gastar_atributo(atributo, para))

    def desfazer_atributo(self, atributo: str) -> None:
        self._mudar(lambda: self._ficha.desfazer_atributo(atributo))

    def marcar_vantagem(self, nome: str, tem: bool) -> None:
        self._mudar(lambda: self._ficha.comprar_vantagem(nome) if tem else self._ficha.devolver_vantagem(nome))

    def marcar_implante(self, nome: str, instalado: bool) -> None:
        self._mudar(lambda: self._ficha.marcar_implante(nome, instalado))

    def marcar_arma(self, nome: str, tem: bool) -> None:
        self._mudar(lambda: self._ficha.marcar_arma(nome, tem))

    def marcar_pendencia(self, chave: str, resolvida: bool) -> None:
        self._mudar(lambda: (self.personagem.pendencias.add if resolvida else self.personagem.pendencias.discard)(chave))

    def escolher_estilo(self, chave: str) -> None:
        self._mudar(lambda: setattr(self.personagem, "estilo", chave))

    def informar_reset(self, reset: Reset) -> None:
        self._mudar(lambda: setattr(self.personagem, "reset", reset))

    def _mudar(self, acao: Callable[[], object]) -> None:
        acao()
        self._repositorio.salvar(self.personagem)
        self.plano = self._planejador.planejar(self.personagem)
