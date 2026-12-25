"""HTML dos trechos que só mostram dados. Todo texto passa por `esc`."""
from __future__ import annotations

import math
from collections.abc import Mapping
from html import escape as esc
from urllib.parse import quote

from ...dominio.catalogo import ATRIBUTOS, Arma, Catalogo, Hack, Implante, Item, Vantagem

COR = {"Corpo": "corpo", "Reflexos": "reflexos", "Inteligência": "inteligencia", "Habilidade Técnica": "tecnica", "Moral": "moral", "Relic": "relic"}


def cor(arvore: str) -> str:
    return f"--cor:var(--{COR[arvore]})"


def nome_duplo(item: Item) -> str:
    """Nome do jogo em pt-BR e, menor, o original."""
    livre = " · tradução livre" if isinstance(item, Hack | Implante) and item.traducao_livre else ""
    return esc(item.titulo) if item.titulo == item.nome else f'{esc(item.titulo)} <span class="nota">{esc(item.nome)}{livre}</span>'


def quadradinhos(vantagem: Vantagem) -> str:
    descricao = f"custa {vantagem.custo} pontos" if vantagem.custo > 1 else f"{vantagem.ranks} de {vantagem.ranks} ranks"
    return f'<span class="ranks" role="img" aria-label="{descricao}">{"<i></i>" * vantagem.pontos}</span>'


def milhar(numero: int) -> str:
    return f"{numero:,}".replace(",", ".")


class Imagens:
    def __init__(self, catalogo: Catalogo) -> None:
        self._arquivos = catalogo.imagens

    def de(self, grupo: str, nome: str, classe: str = "icone") -> str:
        arquivo = quote(self._arquivos[grupo][nome], safe="")
        return f'<img class="{classe}" src="/img/{arquivo}" alt="" loading="lazy" decoding="async" referrerpolicy="no-referrer">'

    def da_arma(self, nome: str, classe: str) -> str:
        """O estilo Samurai da rede usa um implante como arma."""
        return self.de("armas", nome, classe) if nome in self._arquivos["armas"] else self.de("cibernetica", "Monowire", classe)


def dados_da_arma(arma: Arma | None) -> str:
    if arma is None:
        return "<p>Instale nos braços; veja Cibernética.</p>"
    return f'<p class="meta">{esc(arma.tipo)}</p><p>{esc(arma.obter)}.</p><p class="nota">{esc(arma.disponibilidade)}</p>'


def radar(atuais: Mapping[str, int], alvo: Mapping[str, int] | None) -> str:
    cx, cy, raio, lados = 165, 138, 92, len(ATRIBUTOS)

    def ponto(i: int, valor: float) -> tuple[float, float]:
        angulo = -math.pi / 2 + i * 2 * math.pi / lados
        return cx + math.cos(angulo) * raio * valor / 20, cy + math.sin(angulo) * raio * valor / 20

    def poligono(valores: list[float], estilo: str) -> str:
        pontos = " ".join(f"{x:.1f},{y:.1f}" for x, y in (ponto(i, v) for i, v in enumerate(valores)))
        return f'<polygon points="{pontos}" {estilo}/>'

    partes = [poligono([marco] * lados, 'fill="none" stroke="var(--linha)"') for marco in (4, 9, 15, 20)]
    if alvo:
        partes.append(poligono([alvo[a] for a in ATRIBUTOS], 'fill="var(--acido)" fill-opacity=".14" stroke="var(--acido)" stroke-width="2" stroke-dasharray="5 4"'))
    partes.append(poligono([atuais[a] for a in ATRIBUTOS], 'fill="var(--rosa)" fill-opacity=".55" stroke="var(--rosa)" stroke-width="2.5"'))
    for i, atributo in enumerate(ATRIBUTOS):
        x, y = ponto(i, 24.5)
        ancora, recuo = ("middle", 0) if abs(x - cx) < 9 else ("start", -16) if x > cx else ("end", 16)
        sobe = f" → {alvo[atributo]}" if alvo and alvo[atributo] > atuais[atributo] else ""
        rotulo = "Técnica" if atributo == "Habilidade Técnica" else atributo
        partes.append(f'<text x="{x + recuo:.1f}" y="{y:.1f}" text-anchor="{ancora}">{rotulo}</text>'
                      f'<text class="valor" x="{x + recuo:.1f}" y="{y + 17:.1f}" text-anchor="{ancora}" style="fill:var(--{COR[atributo]})">{atuais[atributo]}{sobe}</text>')
    return f'<svg class="radar" viewBox="0 0 330 270" role="img" aria-label="Atributos atuais e projetados">{"".join(partes)}</svg>'
