"""O personagem do jogador e a regra que protege o que ele já gastou."""
from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum

from .catalogo import (ATRIBUTOS, CREDIBILIDADE_MAXIMA, EDGERUNNER, MAXIMO_DE_ATRIBUTO, MINIMO_DE_ATRIBUTO, NIVEL_MAXIMO, Catalogo, Vantagem)
from .erros import AbaixoDoGasto, GastoInvalido

PONTOS_INICIAIS_DE_ATRIBUTO = 7
FOLGA_DO_EDGERUNNER = 50


class Reset(str, Enum):
    DESCONHECIDO = "unknown"
    DISPONIVEL = "available"
    USADO = "used"


class Campo(str, Enum):
    NIVEL = "nivel"
    CREDIBILIDADE = "credibilidade"
    PONTOS_DE_ATRIBUTO = "pontos_de_atributo"
    PONTOS_DE_VANTAGEM = "pontos_de_vantagem"
    PONTOS_DO_RELIC = "pontos_do_relic"
    CAPACIDADE = "capacidade"


LIMITES = {
    Campo.NIVEL: (1, NIVEL_MAXIMO),
    Campo.CREDIBILIDADE: (1, CREDIBILIDADE_MAXIMA),
    Campo.PONTOS_DE_ATRIBUTO: (0, 66),
    Campo.PONTOS_DE_VANTAGEM: (0, 83),
    Campo.PONTOS_DO_RELIC: (0, 15),
    Campo.CAPACIDADE: (0, 450),
}


@dataclass(frozen=True)
class GastoDeAtributo:
    de: int
    para: int


@dataclass(frozen=True)
class Piso:
    """Menor valor aceito e o motivo, para explicar ao jogador."""
    valor: int
    motivo: str = ""


@dataclass
class Personagem:
    nome: str
    id: int | None = None
    nivel: int = 1
    credibilidade: int = 1
    atributos: dict[str, int] = field(default_factory=lambda: dict.fromkeys(ATRIBUTOS, MINIMO_DE_ATRIBUTO))
    pontos_de_atributo: int = 0
    pontos_de_vantagem: int = 0
    pontos_do_relic: int = 0
    capacidade: int | None = None
    reset: Reset = Reset.DESCONHECIDO
    estilo: str | None = None
    vantagens: set[str] = field(default_factory=set)
    implantes: set[str] = field(default_factory=set)
    armas: set[str] = field(default_factory=set)
    pendencias: set[str] = field(default_factory=set)
    gastos: dict[str, GastoDeAtributo] = field(default_factory=dict)
    nivel_registrado: int = 1
    credibilidade_registrada: int = 1

    @property
    def soma_dos_atributos(self) -> int:
        return sum(self.atributos.values())

    @property
    def teto_dos_atributos(self) -> int:
        """Todo personagem começa com 3 em cada atributo e ganha 7 pontos mais 1 por nível."""
        return MINIMO_DE_ATRIBUTO * len(ATRIBUTOS) + PONTOS_INICIAIS_DE_ATRIBUTO + self.nivel - 1

    @property
    def gastou_algo(self) -> bool:
        return bool(self.vantagens or self.implantes or self.armas or self.gastos)


class Ficha:
    """Altera um personagem respeitando o catálogo: o que já foi gasto só pode crescer."""

    def __init__(self, personagem: Personagem, catalogo: Catalogo) -> None:
        self.personagem = personagem
        self._catalogo = catalogo

    # ---------- pisos ----------
    @property
    def pontos_em_vantagens(self) -> int:
        return sum(v.pontos for v in self._vantagens(do_relic=False))

    @property
    def pontos_no_relic(self) -> int:
        return sum(v.pontos for v in self._vantagens(do_relic=True))

    @property
    def capacidade_ocupada(self) -> int:
        return sum(self._catalogo.implantes[n].custo_com(self.personagem.vantagens) for n in self.personagem.implantes)

    def piso(self, campo: Campo) -> Piso:
        p = self.personagem
        if campo is Campo.NIVEL:
            exigido = min(p.nivel, p.soma_dos_atributos - p.teto_dos_atributos + p.nivel)
            if exigido > p.nivel_registrado:
                return Piso(exigido, "seus atributos já usam os pontos que esse nível dá")
            return Piso(p.nivel_registrado, "era o nível quando você marcou o último gasto, e ele não diminui no jogo")
        if campo is Campo.CREDIBILIDADE:
            return Piso(p.credibilidade_registrada, "era a credibilidade quando você marcou o último gasto, e ela não diminui no jogo")
        if campo is Campo.PONTOS_DE_VANTAGEM:
            return Piso(self.pontos_em_vantagens, "já gastos nas vantagens marcadas; desmarque uma para reduzir")
        if campo is Campo.PONTOS_DO_RELIC:
            return Piso(self.pontos_no_relic, "já gastos no Relic; desmarque um item para reduzir")
        if campo is Campo.CAPACIDADE:
            folga = FOLGA_DO_EDGERUNNER if EDGERUNNER in p.vantagens else 0
            return Piso(max(0, self.capacidade_ocupada - folga), "ocupados pelos implantes instalados; desmarque um para reduzir")
        return Piso(LIMITES[campo][0])

    def piso_do_atributo(self, atributo: str) -> Piso:
        exigentes = [v for v in self._vantagens(do_relic=False) if v.arvore == atributo]
        exigente = max(exigentes, key=lambda v: v.atributo, default=None)
        gasto = self.personagem.gastos.get(atributo)
        if gasto and (exigente is None or gasto.para > exigente.atributo):
            return Piso(gasto.para, "você marcou esses pontos como gastos; use Desfazer no roteiro para reduzir")
        if exigente:
            return Piso(exigente.atributo, f"exigido por {exigente.titulo}, que você marcou; desmarque para reduzir")
        return Piso(MINIMO_DE_ATRIBUTO)

    # ---------- valores ----------
    def definir(self, campo: Campo, valor: int | None) -> None:
        if valor is None and campo is Campo.CAPACIDADE:
            self.personagem.capacidade = None
            return
        minimo, maximo = LIMITES[campo]
        valor = min(maximo, max(minimo, valor or 0))
        self._exigir_piso(campo.value, valor, self.piso(campo), minimo)
        setattr(self.personagem, campo.value, valor)

    def definir_atributo(self, atributo: str, valor: int | None) -> None:
        valor = min(MAXIMO_DE_ATRIBUTO, max(MINIMO_DE_ATRIBUTO, valor or 0))
        self._exigir_piso(atributo, valor, self.piso_do_atributo(atributo), MINIMO_DE_ATRIBUTO)
        self.personagem.atributos[atributo] = valor

    # ---------- gastos ----------
    def gastar_atributo(self, atributo: str, para: int) -> None:
        p, atual = self.personagem, self.personagem.atributos[atributo]
        if para > MAXIMO_DE_ATRIBUTO or para - atual > p.pontos_de_atributo:
            raise GastoInvalido(f"Faltam pontos para levar {atributo} a {para}.")
        anterior = p.gastos.get(atributo)
        p.gastos[atributo] = GastoDeAtributo(anterior.de if anterior else atual, para)
        p.pontos_de_atributo -= para - atual
        p.atributos[atributo] = para
        self._registrar()

    def desfazer_atributo(self, atributo: str) -> None:
        p = self.personagem
        gasto = p.gastos.pop(atributo)
        volta = p.atributos[atributo] - (gasto.para - gasto.de)
        piso = self.piso_do_atributo(atributo)
        if volta < piso.valor:
            p.gastos[atributo] = gasto
            raise AbaixoDoGasto(f"{atributo} não pode ficar abaixo de {piso.valor}: {piso.motivo}.")
        p.atributos[atributo] = volta
        p.pontos_de_atributo += gasto.para - gasto.de
        self._registrar()

    def comprar_vantagem(self, nome: str) -> None:
        """Compra a vantagem e os pré-requisitos que faltam."""
        p, novas = self.personagem, self._catalogo.pacote(nome, self.personagem.vantagens)
        for v in novas:
            if not v.do_relic and v.atributo > p.atributos[v.arvore]:
                raise GastoInvalido(f"{v.titulo} exige {v.arvore} {v.atributo}; você tem {p.atributos[v.arvore]}.")
        custo, do_relic = sum(v.pontos for v in novas), novas[-1].do_relic
        usado, total = (self.pontos_no_relic, p.pontos_do_relic) if do_relic else (self.pontos_em_vantagens, p.pontos_de_vantagem)
        if usado + custo > total:
            raise GastoInvalido(f"{novas[-1].titulo} custa {custo} com os pré-requisitos; restam {total - usado} de {total} pontos.")
        p.vantagens |= {v.nome for v in novas}
        self._registrar()

    def devolver_vantagem(self, nome: str) -> None:
        """Devolve a vantagem e as que dependem dela."""
        p = self.personagem
        p.vantagens -= self._catalogo.dependentes(nome, p.vantagens)
        self._registrar()

    def marcar_implante(self, nome: str, instalado: bool) -> None:
        self._marcar(self.personagem.implantes, nome, instalado)

    def marcar_arma(self, nome: str, tem: bool) -> None:
        self._marcar(self.personagem.armas, nome, tem)

    # ---------- internos ----------
    def _vantagens(self, do_relic: bool) -> list[Vantagem]:
        return [v for v in map(self._catalogo.vantagens.__getitem__, self.personagem.vantagens) if v.do_relic is do_relic]

    def _marcar(self, conjunto: set[str], nome: str, marcado: bool) -> None:
        conjunto.add(nome) if marcado else conjunto.discard(nome)
        self._registrar()

    def _registrar(self) -> None:
        """Nível e credibilidade do momento do gasto viram o mínimo; sem gastos, voltam a ser livres."""
        p = self.personagem
        p.nivel_registrado = p.nivel if p.gastou_algo else 1
        p.credibilidade_registrada = p.credibilidade if p.gastou_algo else 1

    @staticmethod
    def _exigir_piso(rotulo: str, valor: int, piso: Piso, minimo: int) -> None:
        if valor < piso.valor and piso.valor > minimo:
            raise AbaixoDoGasto(f"{ROTULOS.get(rotulo, rotulo)} não pode ficar abaixo de {piso.valor}: {piso.motivo}.")


ROTULOS = {"nivel": "Nível", "credibilidade": "Credibilidade", "pontos_de_vantagem": "Vantagem", "pontos_do_relic": "Relic", "capacidade": "Capacidade"}
