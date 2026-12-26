from ....domain.catalog import ALL_THINGS_CYBER, EDGERUNNER
from ....domain.character import LIMITS, Field
from ....domain.planner import PlannedImplant
from ..components import NumberField, block, checkbox_with_text, html
from ..context import Context
from ..markup import dual_name, esc
from .common import heading, no_plan


def show(ctx: Context) -> None:
    if ctx.plan is None:
        return no_plan()
    p, plan = ctx.editor.character, ctx.plan.cyberware
    discount = " Custos de Esqueleto e Pele já com -20% de Tudo cibernético." if plan.discounted else ""
    heading("Cibernética", f"O melhor de cada espaço para o arquétipo e as classes de arma, agrupado por tipo.{discount} ◆ indica icônica. “Tradução livre” marca os nomes sem confirmação no jogo.")
    with block("field", style="max-width:260px;margin-bottom:16px"):
        html("<label>Capacidade cibernética máxima</label>")
        NumberField(p.capacity, LIMITS[Field.CAPACITY][1], lambda v: ctx.change(lambda: ctx.editor.set_value(Field.CAPACITY, v)), "Capacidade cibernética máxima", "estimar")
    width = min(100, 100 * plan.used / max(1, plan.capacity))
    html(f'<div class="bar" role="img" aria-label="{plan.used} de {plan.capacity} de capacidade"><i style="width:{width:.1f}%"></i><span>{plan.used} de {plan.capacity}</span></div>')
    if plan.estimated:
        _notice("Capacidade estimada pelo mínimo do nível.", "Não inclui a habilidade Engenheiro nem fragmentos. Informe o valor real acima.")
    if not plan.discounted and ALL_THINGS_CYBER in ctx.plan.names:
        _notice("Compre Tudo cibernético antes:", "reduz em 20% Esqueleto e Pele. Marque no roteiro para recalcular.")
    if EDGERUNNER in p.perks:
        _notice("Com Edgerunner:", "dá para passar até 50 pontos do limite, perdendo 0,5% de vida por ponto.")
    if plan.over:
        _notice(f"Passa {plan.over} da capacidade.", "Suba a capacidade (Habilidade Técnica, Engenheiro, fragmentos, Compressor de cromo) ou use Edgerunner.")
    for slot, items in plan.by_slot():
        _cards(ctx, "Sistema circulatório" if slot == "Circulatório" else slot, items)


def _notice(highlight: str, text: str) -> None:
    html(f'<p class="notice" style="margin-top:12px"><b>{highlight}</b> {text}</p>')


def _cards(ctx: Context, title: str, items: list[PlannedImplant]) -> None:
    if not items:
        return
    html(f'<h3 style="margin:28px 0 12px">{title}</h3>')
    with block("cards"):
        for item in items:
            _card(ctx, item)


def _card(ctx: Context, item: PlannedImplant) -> None:
    implant, editor = item.implant, ctx.editor
    with block("card", "article"):
        html(f'{ctx.images.image("cyberware", implant.name, "photo")}<div style="display:flex;justify-content:space-between;gap:8px"><h3>{dual_name(implant)}{" ◆" if implant.iconic else ""}</h3>'
             f'<span class="cost">{item.cost}</span></div><p class="meta">{esc(implant.slot)}{f" · {item.note}" if item.note else ""}</p>'
             f'<p>{esc(implant.function or "Alternativa da build; confira o efeito no medicânico.")}</p>')
        checkbox_with_text("Instalado", implant.name in editor.character.implants, lambda has: ctx.change(lambda: editor.mark_implant(implant.name, has)), f"cyberware-{implant.name}")
