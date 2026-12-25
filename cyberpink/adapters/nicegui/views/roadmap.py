from nicegui import ui

from ....application.export import agent_request, roadmap_as_text
from ....domain.planner import AttributeRow, Roadmap
from ..components import block, button, checkbox, html
from ..context import Context
from ..markup import tone
from .common import no_plan, perk_row


def show(ctx: Context) -> None:
    if ctx.plan is None:
        return no_plan()
    p, plan = ctx.editor.character, ctx.plan
    with block("head"):
        html("<div><h2>Roteiro de compra</h2><p>Calculado com o que você informou que já tem. Siga de cima para baixo; o número é o total de pontos gastos até ali.</p></div>")
        with block("buttons"):
            button("Copiar roteiro", lambda: _copy_text(roadmap_as_text(p, ctx.plan, ctx.catalog)))
            button("Copiar pedido para o agente", lambda: _copy_text(agent_request(p, ctx.catalog)), "button quiet")
    with block("columns"):
        with block("stack"):
            _attributes(ctx)
            with block("panel", "section"):
                html("<h3>Relic</h3>")
                _list_view(ctx, plan.relic, p.relic_points, "Informe seus pontos Relic. O primeiro marco custa 3 e exige Phantom Liberty.", "guardados")
        with block("panel", "section"):
            html(f"<h3>Vantagens: {plan.perks.points} de {p.perk_points} pontos</h3>")
            _list_view(ctx, plan.perks, p.perk_points, "Informe os pontos de vantagem no perfil.", "sobraram: seus atributos atuais não abrem mais vantagens deste estilo")


def _list_view(ctx: Context, roadmap: Roadmap, total: int, empty: str, leftover: str) -> None:
    if not roadmap.order:
        return html(f'<p class="note">{empty}</p>') and None
    spends = sum(v.points for v in roadmap.order if v.name in ctx.editor.character.perks)
    missing = roadmap.points - spends
    if spends:
        html(f'<p class="note">Você já tem {spends} de {total}. {f"Compre os não marcados: {missing}." if missing else "Nada mais a comprar agora."}</p>')
    cumulative = 0
    with block("steps", "ol"):
        for perk in roadmap.order:
            cumulative += perk.points
            perk_row(ctx, perk, cumulative)
    if roadmap.remainder:
        html(f'<p class="notice"><b>{roadmap.remainder} ponto(s)</b> {leftover}.</p>')


def _attributes(ctx: Context) -> None:
    p, plan = ctx.editor.character, ctx.plan.attributes
    with block("panel", "section"):
        html("<h3>Atributos</h3>")
        total = p.attribute_total + p.attribute_points
        if total > p.attribute_cap:
            leftover = p.attribute_cap - p.attribute_total
            advice = f"Se os atributos estiverem certos, restam {leftover} a gastar." if leftover >= 0 else "Revise os atributos ou o nível."
            html(f'<p class="notice"><b>Confira os pontos.</b> Atributos ({p.attribute_total}) mais pontos a gastar ({p.attribute_points}) dão {total}; '
                 f"no nível {p.level} o máximo é {p.attribute_cap}. {advice}</p>")
        with block("steps", "ol"):
            for position, row in enumerate(plan.rows, 1):
                _attribute_row(ctx, row, position)
        if any(row.rises for row in plan.rows):
            html('<p class="note">Sugestão para os pontos a gastar. Gastou no jogo? Marque: o perfil é atualizado e o roteiro, recalculado.</p>')
        if plan.next_target:
            html(f'<p class="notice"><b>Próximo alvo:</b> {ctx.catalog.attribute_title(plan.next_target[0])} {plan.next_target[1]} quando ganhar pontos.</p>')
        elif plan.free_points:
            html(f'<p class="notice"><b>{plan.free_points} pontos livres.</b> Os marcos do estilo já foram atingidos.</p>')


def _attribute_row(ctx: Context, row: AttributeRow, position: int) -> None:
    editor, name = ctx.editor, row.attribute
    title = ctx.catalog.attribute_title(name)
    if row.rises:
        parts = [f"abre {'as faixas' if len(row.opened_milestones) > 1 else 'a faixa'} {' e '.join(map(str, row.opened_milestones))}"] if row.opened_milestones else []
        parts += [f"rumo ao marco {row.current_milestone}"] if row.current_milestone else []
        value, text = f"{row.from_value} → {row.to_value}", " · ".join(parts)
    else:
        value, text = str(row.to_value), "já está no máximo" if row.to_value >= 20 else "não gaste pontos aqui agora"
    with block(mark="li"), block("item with-icon", "label" if row.rises else "div", tone(name)):
        if row.rises:
            checkbox(False, lambda _: ctx.change(lambda: editor.spend_attribute(name, row.to_value)), f"attribute-{name}", f"Já gastei no jogo: atualizar {title} para {row.to_value}")
        else:
            html("<span></span>")
        html(f'<span class="num">{position}</span>{ctx.images.image("attributes", name)}<span><b>{title} {value}</b><small>{text}</small></span>')
        if row.spend:
            button(f"Desfazer {row.spend.from_value} → {row.spend.to_value}", lambda: ctx.change(lambda: editor.undo_attribute(name)), "button quiet")
        else:
            html(f'<span class="num">{f"+{row.to_value - row.from_value}" if row.rises else ""}</span>')


def _copy_text(text: str) -> None:
    ui.clipboard.write(text)
    ui.notify("Copiado", position="top")
