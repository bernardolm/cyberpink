from ....dominio.catalogo import ATRIBUTOS, RELIC, Vantagem
from ..componentes import bloco, html
from ..contexto import Contexto
from ..marcacao import COR, cor, esc, nome_duplo, quadradinhos
from .comum import cabeca, caixa_de_vantagem


def mostrar(ctx: Contexto) -> None:
    cabeca("Todas as vantagens", "Marque o que você já comprou, mesmo fora do roteiro. ■ indica as que o roteiro recomenda.")
    for arvore in (*ATRIBUTOS, RELIC):
        _arvore(ctx, arvore)


def _arvore(ctx: Contexto, arvore: str) -> None:
    aberta = arvore in ctx.arvores_abertas
    vantagens = [v for v in ctx.catalogo.vantagens.values() if v.arvore == arvore]
    tidas = sum(v.nome in ctx.edicao.personagem.vantagens for v in vantagens)

    def alternar() -> None:
        ctx.arvores_abertas ^= {arvore}
        ctx.mudar(lambda: None)

    with bloco("painel", "section", "margin-bottom:8px;padding-block:0"):
        with bloco("arvore", "button", f"color:var(--{COR[arvore]})").on("click", alternar) as titulo:
            html(f'{ctx.imagens.de("atributos", arvore, "icone mini")}<span>{arvore}</span><span class="nota">{tidas} de {len(vantagens)}</span>')
        titulo.props["aria-expanded"] = str(aberta).lower()
        if aberta:
            with bloco("passos", "ol"):
                for vantagem in vantagens:
                    _linha(ctx, vantagem)


def _linha(ctx: Contexto, vantagem: Vantagem) -> None:
    requer = ", ".join(ctx.catalogo.vantagens[r].titulo for r in vantagem.requer)
    marca = "■ " if ctx.plano and vantagem.nome in ctx.plano.nomes else ""
    with bloco(marca="li"), bloco("item com-icone", "label", cor(vantagem.arvore)):
        caixa_de_vantagem(ctx, vantagem)
        html(f'<span class="num">{vantagem.atributo or "—"}</span>{ctx.imagens.de("vantagens", vantagem.nome)}'
             f'<span><b>{marca}{nome_duplo(vantagem)}</b><small>{esc(vantagem.efeito)}{f" · requer {esc(requer)}" if requer else ""}</small></span>{quadradinhos(vantagem)}')
