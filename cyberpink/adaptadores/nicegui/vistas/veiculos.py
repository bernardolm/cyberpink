from ..componentes import html
from ..contexto import Contexto
from ..marcacao import esc, milhar
from .comum import cabeca


def mostrar(ctx: Contexto) -> None:
    cabeca("Veículos", "Velocidade final medida por uma fonte na versão 2.3. Dirigibilidade é relato de jogadores: teste na mesma rota antes de comprar.")
    html('<h3 style="margin-bottom:12px">Carros</h3>')
    html("".join(_carta(ctx, c.nome, f'{c.kmh} km/h ({c.mph} mph)<span class="medida" style="width:{c.mph / 2.1:.0f}%"></span>', c.dirigibilidade, c.obter) for c in ctx.catalogo.carros), "cartas")
    html('<h3 style="margin:32px 0 4px">Motos</h3><p class="nota" style="margin-bottom:12px">Potência e preço da Cyberpunk Wiki. Não encontrei velocidade final medida para as motos.</p>')
    html("".join(_carta(ctx, m.nome, f'{m.potencia} cv · {f"€$ {milhar(m.preco)}" if m.preco else "grátis"}', "", m.obter) for m in ctx.catalogo.motos), "cartas")


def _carta(ctx: Contexto, nome: str, medida: str, texto: str, obter: str) -> str:
    return (f'<article class="carta">{ctx.imagens.de("veiculos", nome, "foto larga")}<h3>{esc(nome)}</h3><p class="meta">{medida}</p>'
            f'{f"<p>{esc(texto)}</p>" if texto else ""}<p class="nota">{esc(obter)}</p></article>')
