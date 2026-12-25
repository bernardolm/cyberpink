"""O que existe no jogo: vantagens, implantes, armas, hacks, veículos e estilos de build."""
from __future__ import annotations

from collections.abc import Collection, Iterable, Mapping
from dataclasses import dataclass, field

ATRIBUTOS = ("Corpo", "Reflexos", "Inteligência", "Habilidade Técnica", "Moral")
RELIC = "Relic"
MINIMO_DE_ATRIBUTO, MAXIMO_DE_ATRIBUTO = 3, 20
NIVEL_MAXIMO, CREDIBILIDADE_MAXIMA = 60, 50

# Itens com efeito nas próprias regras de compra.
TUDO_CIBERNETICO = "All Things Cyber"
LICENCA_CROMATICA = "License to Chrome"
AMBIDESTRIA = "Ambidextrous"
EU_SOU_DIFERENTE = "Built Different"
EDGERUNNER = "Edgerunner"
PUNK_REVITALIZADO = "Renaissance Punk"
ADAPTADOR_CELULAR = "Cellular Adapter"
ESPACOS_COM_DESCONTO = ("Esqueleto", "Pele")


@dataclass(frozen=True)
class Item:
    nome: str
    titulo: str


@dataclass(frozen=True)
class Vantagem(Item):
    arvore: str
    atributo: int
    ranks: int
    custo: int
    requer: tuple[str, ...]
    efeito: str

    @property
    def pontos(self) -> int:
        return self.ranks * self.custo

    @property
    def do_relic(self) -> bool:
        return self.arvore == RELIC


@dataclass(frozen=True)
class Implante(Item):
    espaco: str
    custo: int
    funcao: str
    iconico: bool = False
    traducao_livre: bool = False

    def custo_com(self, vantagens: Collection[str]) -> int:
        tem_desconto = TUDO_CIBERNETICO in vantagens and self.espaco in ESPACOS_COM_DESCONTO
        return int(self.custo * 0.8 + 0.5) if tem_desconto else self.custo


@dataclass(frozen=True)
class Arma(Item):
    tipo: str
    obter: str
    disponibilidade: str


@dataclass(frozen=True)
class Hack(Item):
    traducao_livre: bool = False


@dataclass(frozen=True)
class Carro(Item):
    mph: int
    dirigibilidade: str
    obter: str

    @property
    def kmh(self) -> int:
        return round(self.mph * 1.609)


@dataclass(frozen=True)
class Moto(Item):
    potencia: int
    preco: int
    obter: str


@dataclass(frozen=True)
class FilaDeHacks:
    titulo: str
    sequencia: str
    observacao: str


@dataclass(frozen=True)
class Estilo:
    chave: str
    nome: str
    resumo: str
    sistema: str
    dificuldade: str
    ciclo: str
    fraqueza: str
    variacoes: str
    marcos: tuple[tuple[str, int], ...]
    notas: Mapping[str, float]
    adocao: Mapping[str, int]
    relic: tuple[str, ...]
    implantes: tuple[str, ...]
    armas: tuple[str, ...]
    filas: tuple[FilaDeHacks, ...]
    fontes_completas: int
    fontes_parciais: int

    @property
    def fontes(self) -> int:
        return self.fontes_completas + self.fontes_parciais

    @property
    def confianca(self) -> str:
        return "Alta" if self.fontes_completas >= 5 else "Média" if self.fontes_completas >= 3 else "Baixa"


@dataclass(frozen=True)
class Referencia:
    titulo: str
    url: str
    grupo: str
    situacao: str
    uso: str = ""
    canal: str = ""
    visualizacoes: int = 0
    likes: int = 0


@dataclass(frozen=True)
class Catalogo:
    versao_do_jogo: str
    data_da_pesquisa: str
    nota_minima: float
    vantagens: Mapping[str, Vantagem]
    implantes: Mapping[str, Implante]
    armas: Mapping[str, Arma]
    hacks: Mapping[str, Hack]
    carros: tuple[Carro, ...]
    motos: tuple[Moto, ...]
    estilos: Mapping[str, Estilo]
    espacos: Mapping[str, int]
    imagens: Mapping[str, Mapping[str, str]] = field(default_factory=dict)
    referencias: tuple[Referencia, ...] = ()

    def pacote(self, nome: str, tidas: Collection[str] = ()) -> list[Vantagem]:
        """A vantagem precedida dos pré-requisitos que ainda faltam."""
        saida: list[str] = []

        def visitar(atual: str) -> None:
            for requisito in self.vantagens[atual].requer:
                if requisito not in tidas and requisito not in saida:
                    visitar(requisito)
            if atual not in saida:
                saida.append(atual)

        visitar(nome)
        return [self.vantagens[n] for n in saida]

    def dependentes(self, nome: str, tidas: Iterable[str]) -> set[str]:
        """As vantagens tidas que deixam de valer sem esta."""
        return {n for n in tidas if any(v.nome == nome for v in self.pacote(n))}

    def hacks_da_fila(self, sequencia: str) -> list[Hack]:
        presentes = [(sequencia.index(n), h) for n, h in self.hacks.items() if n in sequencia]
        return [h for _, h in sorted(presentes, key=lambda par: par[0])]

    def traduzir_fila(self, sequencia: str) -> str:
        for hack in sorted(self.hacks.values(), key=lambda h: -len(h.nome)):
            sequencia = sequencia.replace(hack.nome, hack.titulo)
        return sequencia
