from ....domain.catalog import Car, Motorcycle
from ..components import block, checkbox_with_text, html
from ..context import Context
from ..markup import acquisition_html, dual_name, esc, thousands
from .common import heading


def show(ctx: Context) -> None:
    heading("Veículos", "Velocidade final medida por uma fonte na versão 2.3. Dirigibilidade é relato de jogadores: teste na mesma rota antes de comprar. "
                        "Marque os que você já tem.")
    html('<h3 style="margin-bottom:12px">Carros</h3>')
    with block("cards"):
        for car in ctx.catalog.cars:
            _card(ctx, car, _speed(car), car.handling)
    html('<h3 style="margin:32px 0 4px">Motos</h3><p class="note" style="margin-bottom:12px">Potência e preço da Cyberpunk Wiki. Não encontrei velocidade final medida para as motos.</p>')
    with block("cards"):
        for motorcycle in ctx.catalog.motorcycles:
            _card(ctx, motorcycle, _power(motorcycle), "")


def _speed(car: Car) -> str:
    """Without a measured top speed (mph 0), shows a dash and no bar."""
    if not car.mph:
        return "— km/h"
    return f'{car.kmh} km/h ({car.mph} mph)<span class="measure" style="width:{min(100, car.mph / 2.1):.0f}%"></span>'


def _power(motorcycle: Motorcycle) -> str:
    power = f"{motorcycle.power} cv" if motorcycle.power else "— cv"
    return f'{power} · {f"€$ {thousands(motorcycle.price)}" if motorcycle.price else "grátis"}'


def _card(ctx: Context, vehicle: Car | Motorcycle, measure: str, text: str) -> None:
    editor = ctx.editor
    with block("card", "article"):
        html(f'{ctx.images.image("vehicles", vehicle.name, "photo wide")}<h3>{dual_name(vehicle)}</h3><p class="meta">{measure}</p>'
             f'{f"<p>{esc(text)}</p>" if text else ""}<p class="note">{esc(vehicle.obtain)}</p>{acquisition_html(vehicle.acquisition)}')
        checkbox_with_text("Já tenho", vehicle.name in editor.character.vehicles, lambda has: ctx.change(lambda: editor.mark_vehicle(vehicle.name, has)), f"vehicle-{vehicle.name}")
