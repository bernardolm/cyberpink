from ....domain.catalog import ATTRIBUTES, RELIC, Perk
from ..components import block, html
from ..context import Context
from ..markup import TONE, dual_name, esc, pips, tone
from .common import heading, perk_checkbox


def show(ctx: Context) -> None:
    heading("Todas as vantagens", "Marque o que você já comprou, mesmo fora do roteiro. ■ indica as que o roteiro recomenda.")
    for tree in (*ATTRIBUTES, RELIC):
        _tree(ctx, tree)


def _tree(ctx: Context, tree: str) -> None:
    open_ = tree in ctx.open_trees
    perks = [v for v in ctx.catalog.perks.values() if v.tree == tree]
    owned = sum(v.name in ctx.editor.character.perks for v in perks)

    def toggle() -> None:
        ctx.open_trees ^= {tree}
        ctx.change(lambda: None)

    with block("panel", "section", "margin-bottom:8px;padding-block:0"):
        with block("tree", "button", f"color:var(--{TONE[tree]})").on("click", toggle) as title:
            html(f'{ctx.images.image("attributes", tree, "icon mini")}<span>{ctx.catalog.attribute_title(tree)}</span><span class="note">{owned} de {len(perks)}</span>')
        title.props["aria-expanded"] = str(open_).lower()
        if open_:
            with block("steps", "ol"):
                for perk in perks:
                    _row(ctx, perk)


def _row(ctx: Context, perk: Perk) -> None:
    requires = ", ".join(ctx.catalog.perks[r].title for r in perk.requires)
    mark = "■ " if ctx.plan and perk.name in ctx.plan.names else ""
    with block(mark="li"), block("item with-icon", "label", tone(perk.tree)):
        perk_checkbox(ctx, perk)
        html(f'<span class="num">{perk.attribute or "—"}</span>{ctx.images.image("perks", perk.name)}'
             f'<span><b>{mark}{dual_name(perk)}</b><small>{esc(perk.effect)}{f" · requer {esc(requires)}" if requires else ""}</small></span>{pips(perk)}')
