from ....dominio.catalogo import Vantagem
from ..componentes import caixa, html, bloco
from ..contexto import Contexto
from ..marcacao import cor, esc, nome_duplo, quadradinhos


def cabeca(titulo: str, texto: str) -> None:
    html(f'<div class="cabeca"><div><h2>{titulo}</h2><p>{texto}</p></div></div>')


def sem_plano() -> None:
    html('<p class="vazio">Escolha um estilo para calcular.</p>')


def linha_de_vantagem(ctx: Contexto, vantagem: Vantagem, acumulado: int) -> None:
    adocao = ctx.plano.estilo.adocao.get(vantagem.nome)
    onde = f"{vantagem.arvore} {vantagem.atributo or ''}".strip()
    votos = f" · em {adocao}% das builds" if adocao and not vantagem.do_relic else ""
    with bloco(marca="li"), bloco("item com-icone", "label", cor(vantagem.arvore)):
        caixa_de_vantagem(ctx, vantagem)
        html(f'<span class="num">{acumulado}</span>{ctx.imagens.de("vantagens", vantagem.nome)}'
             f"<span><b>{nome_duplo(vantagem)}</b><small>{esc(onde)}{votos} · {esc(vantagem.efeito)}</small></span>{quadradinhos(vantagem)}")


def caixa_de_vantagem(ctx: Contexto, vantagem: Vantagem) -> None:
    caixa(vantagem.nome in ctx.edicao.personagem.vantagens, lambda tem: ctx.mudar(lambda: ctx.edicao.marcar_vantagem(vantagem.nome, tem)),
          f"v-{vantagem.nome}", f"Já tenho {vantagem.titulo}")
