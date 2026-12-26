from ....domain.catalog import Reference
from ..components import html
from ..context import Context
from ..markup import esc, thousands
from .common import heading


def show(ctx: Context) -> None:
    references, date = ctx.catalog.references, "/".join(reversed(ctx.catalog.research_date.split("-")))
    videos = sum(bool(r.channel) for r in references)
    heading("Fontes", f"{len(references) - videos} páginas e {videos} vídeos. Pesquisa de {date}, jogo na versão {ctx.catalog.game_version}. "
                     "A ordem de compra vem do consenso entre builds: cada fonte vale um voto por arquétipo e por classe de arma.")
    if ctx.catalog.tips:
        tips = "".join(f"<p>{esc(t)}</p>" for t in ctx.catalog.tips)
        html(f'<details open><summary>Dicas da pesquisa</summary><div style="display:grid;gap:8px">{tips}</div></details>')
    for group in dict.fromkeys(r.group for r in references):
        rows = "".join(map(_row, (r for r in references if r.group == group)))
        html(f'<details><summary>{esc(group)}</summary><div class="scroll"><table><tbody>{rows}</tbody></table></div></details>')


def _row(r: Reference) -> str:
    detail = f"{esc(r.channel)} · {thousands(r.views)} visualizações · {thousands(r.likes)} likes" if r.channel else esc(r.usage)
    return f'<tr><td><a href="{esc(r.url)}" target="_blank" rel="noopener">{esc(r.title)}</a></td><td>{esc(r.status)}</td><td>{detail}</td></tr>'
