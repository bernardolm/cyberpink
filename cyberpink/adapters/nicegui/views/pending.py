from ..components import block, checkbox_with_text
from ..context import Context
from .common import heading

PENDING = {
    "attributes": "Confirmar os atributos atuais no jogo.",
    "ranks": "Conferir ranks e pré-requisitos na árvore do jogo.",
    "capacity": "Confirmar a capacidade cibernética máxima e ocupada.",
    "weapons": "Conferir armas obtidas e missões ainda disponíveis.",
    "vehicles": "Testar veículos na mesma rota e registrar estabilidade.",
}


def show(ctx: Context) -> None:
    heading("Pendências", "O que só dá para confirmar no jogo.")
    with block("panel"):
        for key, text in PENDING.items():
            checkbox_with_text(text, key in ctx.editor.character.pending, lambda done, key=key: ctx.change(lambda: ctx.editor.mark_pending(key, done)), f"pending-{key}", "check")
