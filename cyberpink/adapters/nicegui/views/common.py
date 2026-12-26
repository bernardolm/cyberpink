from ....domain.catalog import Perk
from ..components import block, checkbox, html
from ..context import Context
from ..markup import dual_name, esc, pips, tone


def heading(title: str, text: str) -> None:
    html(f'<div class="head"><div><h2>{title}</h2><p>{text}</p></div></div>')


def no_plan() -> None:
    html('<p class="empty">Escolha um arquétipo e ao menos uma classe de arma para calcular.</p>')


def perk_row(ctx: Context, perk: Perk, cumulative: int) -> None:
    adoption = ctx.plan.build.adoption.get(perk.name)
    where = f"{ctx.catalog.attribute_title(perk.tree)} {perk.attribute or ''}".strip()
    votes = f" · em {adoption}% das builds" if adoption and not perk.is_relic else ""
    with block(mark="li"), block("item with-icon", "label", tone(perk.tree)):
        perk_checkbox(ctx, perk)
        html(f'<span class="num">{cumulative}</span>{ctx.images.image("perks", perk.name)}'
             f"<span><b>{dual_name(perk)}</b><small>{esc(where)}{votes} · {esc(perk.effect)}</small></span>{pips(perk)}")


def perk_checkbox(ctx: Context, perk: Perk) -> None:
    checkbox(perk.name in ctx.editor.character.perks, lambda has: ctx.change(lambda: ctx.editor.mark_perk(perk.name, has)),
             f"perk-{perk.name}", f"Já tenho {perk.title}")
