from ....dominio.catalogo import Referencia
from ..componentes import html
from ..contexto import Contexto
from ..marcacao import esc, milhar
from .comum import cabeca


def mostrar(ctx: Contexto) -> None:
    referencias, data = ctx.catalogo.referencias, "/".join(reversed(ctx.catalogo.data_da_pesquisa.split("-")))
    videos = sum(bool(r.canal) for r in referencias)
    cabeca("Fontes", f"{len(referencias) - videos} páginas e {videos} vídeos. Pesquisa de {data}, jogo na versão {ctx.catalogo.versao_do_jogo}. "
                     "A ordem de compra vem do consenso entre builds: cada fonte vale um voto por estilo.")
    for grupo in dict.fromkeys(r.grupo for r in referencias):
        linhas = "".join(map(_linha, (r for r in referencias if r.grupo == grupo)))
        html(f'<details><summary>{esc(grupo)}</summary><div class="rolar"><table><tbody>{linhas}</tbody></table></div></details>')


def _linha(r: Referencia) -> str:
    detalhe = f"{esc(r.canal)} · {milhar(r.visualizacoes)} visualizações · {milhar(r.likes)} likes" if r.canal else esc(r.uso)
    return f'<tr><td><a href="{esc(r.url)}" target="_blank" rel="noopener">{esc(r.titulo)}</a></td><td>{esc(r.situacao)}</td><td>{detalhe}</td></tr>'
