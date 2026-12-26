from ..components import block, checkbox_with_text, html
from ..context import Context
from ..markup import dual_name, esc, weapon_details
from .common import heading, no_plan


def show(ctx: Context) -> None:
    if ctx.plan is None:
        return no_plan()
    build = ctx.plan.build
    heading("Arsenal e hacks", "Armas das classes escolhidas: primeiro as indicadas para o arquétipo, depois as da classe, com a rota para obter. "
                               "Confira na campanha se a missão ainda está disponível.")
    with block("cards"):
        for name in build.weapons:
            _weapon(ctx, name)
    if build.queues:
        html('<h2 style="margin:40px 0 16px">Filas de hacks</h2>')
        html("".join(_queue(ctx, f) for f in build.queues), "cards")
    html('<h2 style="margin:40px 0 16px">Todos os hacks rápidos</h2>')
    html("".join(f'<figure>{ctx.images.image("hacks", h.name, "photo")}<figcaption>{dual_name(h)}</figcaption></figure>' for h in ctx.catalog.hacks.values()), "gallery")


def _weapon(ctx: Context, name: str) -> None:
    weapon, editor = ctx.catalog.weapons.get(name), ctx.editor
    with block("card", "article"):
        html(f'{ctx.images.for_weapon(name, "photo")}<h3>{dual_name(weapon) if weapon else esc(name)}</h3>{weapon_details(weapon)}')
        checkbox_with_text("Já tenho", name in editor.character.weapons, lambda has: ctx.change(lambda: editor.mark_weapon(name, has)), f"weapon-{name}")


def _queue(ctx: Context, queue) -> str:
    translated = ctx.catalog.translate_queue(queue.sequence)
    icons = "".join(ctx.images.image("hacks", h.name) for h in ctx.catalog.queue_hacks(queue.sequence))
    original = "" if translated == queue.sequence else f'<p class="note">{esc(queue.sequence)}</p>'
    return f'<article class="card"><div class="row">{icons}</div><p class="meta">{esc(queue.title)}</p><h3>{esc(translated)}</h3><p>{esc(queue.note)}.</p>{original}</article>'
