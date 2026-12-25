"""Recomendação: transforma personagem e estilo em uma ordem de compra."""
from __future__ import annotations

from collections.abc import Collection, Iterable, Mapping, Sequence
from dataclasses import dataclass

from .catalogo import (ADAPTADOR_CELULAR, AMBIDESTRIA, ATRIBUTOS, EU_SOU_DIFERENTE, LICENCA_CROMATICA, PUNK_REVITALIZADO, TUDO_CIBERNETICO, Catalogo,
                       Estilo, Implante, Vantagem)
from .personagem import Ficha, GastoDeAtributo, Personagem


@dataclass(frozen=True)
class Degrau:
    atributo: str
    de: int
    para: int
    marco: int


@dataclass(frozen=True)
class LinhaDeAtributo:
    atributo: str
    de: int
    para: int
    marcos_abertos: tuple[int, ...]
    marco_em_andamento: int | None
    gasto: GastoDeAtributo | None

    @property
    def sobe(self) -> bool:
        return self.para > self.de


@dataclass(frozen=True)
class PlanoDeAtributos:
    linhas: tuple[LinhaDeAtributo, ...]
    livres: int
    proximo: tuple[str, int] | None

    @property
    def alvo(self) -> dict[str, int]:
        return {linha.atributo: linha.para for linha in self.linhas}


@dataclass(frozen=True)
class Roteiro:
    ordem: tuple[Vantagem, ...]
    resto: int

    @property
    def pontos(self) -> int:
        return sum(v.pontos for v in self.ordem)


@dataclass(frozen=True)
class ImplantePlanejado:
    implante: Implante
    custo: int
    impedimento: str = ""

    @property
    def cabe(self) -> bool:
        return not self.impedimento


@dataclass(frozen=True)
class PlanoDeCibernetica:
    itens: tuple[ImplantePlanejado, ...]
    usado: int
    capacidade: int
    estimada: bool
    com_desconto: bool

    @property
    def dentro(self) -> list[ImplantePlanejado]:
        return [i for i in self.itens if i.cabe]

    @property
    def fora(self) -> list[ImplantePlanejado]:
        return [i for i in self.itens if not i.cabe]


@dataclass(frozen=True)
class Plano:
    estilo: Estilo
    atributos: PlanoDeAtributos
    vantagens: Roteiro
    relic: Roteiro
    cibernetica: PlanoDeCibernetica

    @property
    def nomes(self) -> set[str]:
        return {v.nome for v in (*self.vantagens.ordem, *self.relic.ordem)}


def distribuir_atributos(marcos: Iterable[tuple[str, int]], atuais: Mapping[str, int], disponiveis: int) -> tuple[list[Degrau], int]:
    """Sobe os atributos pelos marcos do estilo, na ordem, até acabarem os pontos."""
    valores, degraus = dict(atuais), []
    for atributo, marco in marcos:
        if disponiveis <= 0:
            break
        if valores[atributo] < marco:
            passo = min(marco - valores[atributo], disponiveis)
            degraus.append(Degrau(atributo, valores[atributo], valores[atributo] + passo, marco))
            valores[atributo] += passo
            disponiveis -= passo
    return degraus, disponiveis


def ordenar_vantagens(catalogo: Catalogo, notas: Mapping[str, float], atributos: Mapping[str, int], total: float, tidas: Sequence[Vantagem] = ()) -> tuple[list[Vantagem], float]:
    """Compra sempre o pacote (vantagem e pré-requisitos) de maior nota média por ponto."""
    ordem, nomes = list(tidas), {v.nome for v in tidas}
    resto = total - sum(v.pontos for v in tidas)
    candidatas = [v for v in catalogo.vantagens.values() if not v.do_relic and notas.get(v.nome, 0) >= catalogo.nota_minima and v.atributo <= atributos[v.arvore]]
    while resto > 0:
        melhor = None
        for posicao, vantagem in enumerate(candidatas):
            if vantagem.nome in nomes:
                continue
            pacote = catalogo.pacote(vantagem.nome, nomes)
            custo = sum(v.pontos for v in pacote)
            if custo > resto or any(v.atributo > atributos[v.arvore] for v in pacote):
                continue
            valor = round(sum(notas.get(v.nome, 0) * v.pontos for v in pacote) / custo, 6)
            chave = (-valor, vantagem.atributo, posicao)
            if melhor is None or chave < melhor[0]:
                melhor = (chave, pacote, custo)
        if melhor is None:
            break
        ordem += melhor[1]
        nomes |= {v.nome for v in melhor[1]}
        resto -= melhor[2]
    return ordem, resto


class Planejador:
    def __init__(self, catalogo: Catalogo) -> None:
        self._catalogo = catalogo

    def planejar(self, personagem: Personagem) -> Plano | None:
        """Calcula só com o que o personagem já tem. Sem estilo não há plano."""
        estilo = self._catalogo.estilos.get(personagem.estilo or "")
        if estilo is None:
            return None
        return Plano(estilo, self._atributos(estilo, personagem), self._vantagens(estilo, personagem), self._relic(estilo, personagem), self._cibernetica(estilo, personagem))

    def _atributos(self, estilo: Estilo, p: Personagem) -> PlanoDeAtributos:
        degraus, livres = distribuir_atributos(estilo.marcos, p.atributos, p.pontos_de_atributo)
        linhas = []
        for atributo in dict.fromkeys([*(d.atributo for d in degraus), *ATRIBUTOS]):
            seus = [d for d in degraus if d.atributo == atributo]
            linhas.append(LinhaDeAtributo(atributo, p.atributos[atributo], seus[-1].para if seus else p.atributos[atributo],
                                          tuple(d.marco for d in seus if d.para == d.marco), next((d.marco for d in seus if d.para < d.marco), None), p.gastos.get(atributo)))
        final = {linha.atributo: linha.para for linha in linhas}
        return PlanoDeAtributos(tuple(linhas), livres, next(((a, m) for a, m in estilo.marcos if final[a] < m), None))

    def _vantagens(self, estilo: Estilo, p: Personagem) -> Roteiro:
        tidas = self._em_ordem(n for n in self._catalogo.vantagens if n in p.vantagens and not self._catalogo.vantagens[n].do_relic)
        livre, resto = ordenar_vantagens(self._catalogo, estilo.notas, p.atributos, p.pontos_de_vantagem)
        if set(tidas) <= set(livre):
            return Roteiro(tuple(livre), int(resto))
        plano, resto = ordenar_vantagens(self._catalogo, estilo.notas, p.atributos, p.pontos_de_vantagem, tidas)
        ideal, _ = ordenar_vantagens(self._catalogo, estilo.notas, p.atributos, float("inf"))
        lugar = {v.nome: i for i, v in enumerate(ideal)}
        return Roteiro(tuple(self._em_ordem(v.nome for v in sorted(plano, key=lambda v: lugar.get(v.nome, len(ideal))))), int(resto))

    def _relic(self, estilo: Estilo, p: Personagem) -> Roteiro:
        relic = {n: v for n, v in self._catalogo.vantagens.items() if v.do_relic}
        ordem = [relic[n] for n in relic if n in p.vantagens]
        resto = p.pontos_do_relic - sum(v.pontos for v in ordem)
        for nome in estilo.relic:
            tidas = {v.nome for v in ordem}
            if nome not in tidas and relic[nome].pontos <= resto and set(relic[nome].requer) <= tidas:
                ordem.append(relic[nome])
                resto -= relic[nome].pontos
        return Roteiro(tuple(sorted(ordem, key=lambda v: estilo.relic.index(v.nome))), resto)

    def _cibernetica(self, estilo: Estilo, p: Personagem) -> PlanoDeCibernetica:
        espacos = dict(self._catalogo.espacos)
        espacos["Esqueleto"] += LICENCA_CROMATICA in p.vantagens
        espacos["Mãos"] += AMBIDESTRIA in p.vantagens
        capacidade = p.capacidade if p.capacidade is not None else max(Ficha(p, self._catalogo).capacidade_ocupada, self._capacidade_minima(p))
        prioridade = list(dict.fromkeys([*estilo.implantes, *sorted(p.implantes)]))
        usado, itens = 0, {}
        for nome in sorted(prioridade, key=lambda n: n not in p.implantes):
            implante = self._catalogo.implantes[nome]
            custo, impedimento = implante.custo_com(p.vantagens), ""
            if nome not in p.implantes:
                if nome == ADAPTADOR_CELULAR and EU_SOU_DIFERENTE not in p.vantagens:
                    impedimento = "exige Eu sou diferente"
                elif espacos[implante.espaco] <= 0:
                    impedimento = "sem espaço livre"
                elif usado + custo > capacidade:
                    impedimento = "não cabe na capacidade"
            if not impedimento:
                espacos[implante.espaco] -= 1
                usado += custo
            itens[nome] = ImplantePlanejado(implante, custo, impedimento)
        return PlanoDeCibernetica(tuple(itens[n] for n in prioridade), usado, capacidade, p.capacidade is None, TUDO_CIBERNETICO in p.vantagens)

    @staticmethod
    def _capacidade_minima(p: Personagem) -> int:
        """Piso do nível: sem a habilidade Engenheiro nem fragmentos, que o app não conhece."""
        bonus = 4 * sum(valor >= 9 for valor in p.atributos.values()) if PUNK_REVITALIZADO in p.vantagens else 0
        return 24 + 3 * (p.nivel - 1) + bonus

    def _em_ordem(self, nomes: Iterable[str]) -> list[Vantagem]:
        """Cada vantagem depois dos próprios pré-requisitos."""
        ordem: list[Vantagem] = []
        for nome in nomes:
            tidas: Collection[str] = {v.nome for v in ordem}
            if nome not in tidas:
                ordem += self._catalogo.pacote(nome, tidas)
        return ordem
