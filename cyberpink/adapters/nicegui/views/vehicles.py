from ..components import html
from ..context import Context
from ....domain.catalog import Acquisition
from ..markup import acquisition_html, esc, thousands
from .common import heading


def show(ctx: Context) -> None:
    heading("Veículos", "Velocidade final medida por uma fonte na versão 2.3. Dirigibilidade é relato de jogadores: teste na mesma rota antes de comprar.")
    html('<h3 style="margin-bottom:12px">Carros</h3>')
    html("".join(_card(ctx, c.name, f'{c.kmh} km/h ({c.mph} mph)<span class="measure" style="width:{c.mph / 2.1:.0f}%"></span>', c.handling, c.obtain, c.acquisition) for c in ctx.catalog.cars), "cards")
    html('<h3 style="margin:32px 0 4px">Motos</h3><p class="note" style="margin-bottom:12px">Potência e preço da Cyberpunk Wiki. Não encontrei velocidade final medida para as motos.</p>')
    html("".join(_card(ctx, m.name, f'{m.power} cv · {f"€$ {thousands(m.price)}" if m.price else "grátis"}', "", m.obtain, m.acquisition) for m in ctx.catalog.motorcycles), "cards")


def _card(ctx: Context, name: str, measure: str, text: str, obtain: str, acquisition: Acquisition) -> str:
    return (f'<article class="card">{ctx.images.image("vehicles", name, "photo wide")}<h3>{esc(name)}</h3><p class="meta">{measure}</p>'
            f'{f"<p>{esc(text)}</p>" if text else ""}<p class="note">{esc(obtain)}</p>{acquisition_html(acquisition)}</article>')
