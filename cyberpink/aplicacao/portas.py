"""O que a aplicação precisa do mundo externo. Os adaptadores implementam."""
from __future__ import annotations

from abc import ABC, abstractmethod
from pathlib import Path

from ..dominio.catalogo import Catalogo
from ..dominio.personagem import Personagem


class RepositorioDePersonagens(ABC):
    @abstractmethod
    def listar(self) -> list[Personagem]: ...

    @abstractmethod
    def obter(self, id: int) -> Personagem:
        """Levanta PersonagemInexistente quando não há."""

    @abstractmethod
    def salvar(self, personagem: Personagem) -> None:
        """Cria ou atualiza. Ao criar, preenche o id."""

    @abstractmethod
    def excluir(self, id: int) -> None: ...


class FonteDoCatalogo(ABC):
    @abstractmethod
    def carregar(self) -> Catalogo: ...


class AcervoDeImagens(ABC):
    @abstractmethod
    def obter(self, arquivo: str) -> Path | None:
        """Cópia local da imagem, ou None se não foi possível obtê-la."""

    @abstractmethod
    def origem(self, arquivo: str) -> str:
        """Endereço público da imagem."""
