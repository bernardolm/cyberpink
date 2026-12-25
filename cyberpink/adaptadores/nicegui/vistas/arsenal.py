from ..componentes import bloco, caixa_com_texto, html
from ..contexto import Contexto
from ..marcacao import dados_da_arma, esc, nome_duplo
from .comum import cabeca, sem_plano


def mostrar(ctx: Contexto) -> None:
    if ctx.plano is None:
        return sem_plano()
    estilo = ctx.plano.estilo
    cabeca("Arsenal e hacks", "Armas indicadas pelas fontes, com a rota para obter. Confira na campanha se a missão ainda está disponível.")
    with bloco("cartas"):
        for nome in estilo.armas:
            _arma(ctx, nome)
    if estilo.filas:
        html('<h2 style="margin:40px 0 16px">Filas de hacks</h2>')
        html("".join(_fila(ctx, f) for f in estilo.filas), "cartas")
    html('<h2 style="margin:40px 0 16px">Todos os hacks rápidos</h2>')
    html("".join(f'<figure>{ctx.imagens.de("hacks", h.nome, "foto")}<figcaption>{nome_duplo(h)}</figcaption></figure>' for h in ctx.catalogo.hacks.values()), "galeria")


def _arma(ctx: Contexto, nome: str) -> None:
    arma, edicao = ctx.catalogo.armas.get(nome), ctx.edicao
    with bloco("carta", "article"):
        html(f'{ctx.imagens.da_arma(nome, "foto")}<h3>{nome_duplo(arma) if arma else esc(nome)}</h3>{dados_da_arma(arma)}')
        caixa_com_texto("Já tenho", nome in edicao.personagem.armas, lambda tem: ctx.mudar(lambda: edicao.marcar_arma(nome, tem)), f"w-{nome}")


def _fila(ctx: Contexto, fila) -> str:
    traduzida = ctx.catalogo.traduzir_fila(fila.sequencia)
    icones = "".join(ctx.imagens.de("hacks", h.nome) for h in ctx.catalogo.hacks_da_fila(fila.sequencia))
    original = "" if traduzida == fila.sequencia else f'<p class="nota">{esc(fila.sequencia)}</p>'
    return f'<article class="carta"><div class="fila">{icones}</div><p class="meta">{esc(fila.titulo)}</p><h3>{esc(traduzida)}</h3><p>{esc(fila.observacao)}.</p>{original}</article>'
