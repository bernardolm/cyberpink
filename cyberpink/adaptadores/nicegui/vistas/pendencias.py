from ..componentes import bloco, caixa_com_texto
from ..contexto import Contexto
from .comum import cabeca

PENDENCIAS = {
    "atributos": "Confirmar os atributos atuais no jogo.",
    "ranks": "Conferir ranks e pré-requisitos na árvore do jogo.",
    "capacidade": "Confirmar a capacidade cibernética máxima e ocupada.",
    "armas": "Conferir armas obtidas e missões ainda disponíveis.",
    "veiculos": "Testar veículos na mesma rota e registrar estabilidade.",
}


def mostrar(ctx: Contexto) -> None:
    cabeca("Pendências", "O que só dá para confirmar no jogo.")
    with bloco("painel"):
        for chave, texto in PENDENCIAS.items():
            caixa_com_texto(texto, chave in ctx.edicao.personagem.pendencias, lambda feita, chave=chave: ctx.mudar(lambda: ctx.edicao.marcar_pendencia(chave, feita)), f"p-{chave}", "checar")
