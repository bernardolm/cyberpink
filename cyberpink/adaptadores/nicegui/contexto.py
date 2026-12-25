from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass, field

from ...aplicacao.personagens import EdicaoDePersonagem
from ...dominio.catalogo import Catalogo
from ...dominio.planejador import Plano
from .marcacao import Imagens


@dataclass
class Contexto:
    """O que as vistas de um personagem compartilham."""
    edicao: EdicaoDePersonagem
    catalogo: Catalogo
    imagens: Imagens
    mudar: Callable[[Callable[[], object]], None]
    arvores_abertas: set[str] = field(default_factory=set)

    @property
    def plano(self) -> Plano | None:
        return self.edicao.plano
