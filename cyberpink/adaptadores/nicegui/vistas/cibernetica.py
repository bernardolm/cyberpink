from ....dominio.catalogo import EDGERUNNER, TUDO_CIBERNETICO
from ....dominio.personagem import LIMITES, Campo
from ....dominio.planejador import ImplantePlanejado
from ..componentes import CampoNumerico, bloco, caixa_com_texto, html
from ..contexto import Contexto
from ..marcacao import esc, nome_duplo
from .comum import cabeca, sem_plano


def mostrar(ctx: Contexto) -> None:
    if ctx.plano is None:
        return sem_plano()
    p, plano = ctx.edicao.personagem, ctx.plano.cibernetica
    desconto = " Custos de Esqueleto e Pele já com -20% de Tudo cibernético." if plano.com_desconto else ""
    cabeca("Cibernética", f"Prioridade do estilo até o limite de capacidade.{desconto} ◆ indica icônica. “Tradução livre” marca os nomes sem confirmação no jogo.")
    with bloco("campo", estilo="max-width:260px;margin-bottom:16px"):
        html("<label>Capacidade cibernética máxima</label>")
        CampoNumerico(p.capacidade, LIMITES[Campo.CAPACIDADE][1], lambda v: ctx.mudar(lambda: ctx.edicao.definir(Campo.CAPACIDADE, v)), "Capacidade cibernética máxima", "estimar")
    largura = min(100, 100 * plano.usado / max(1, plano.capacidade))
    html(f'<div class="barra" role="img" aria-label="{plano.usado} de {plano.capacidade} de capacidade"><i style="width:{largura:.1f}%"></i><span>{plano.usado} de {plano.capacidade}</span></div>')
    if plano.estimada:
        _aviso("Capacidade estimada pelo mínimo do nível.", "Não inclui a habilidade Engenheiro nem fragmentos. Informe o valor real acima.")
    if not plano.com_desconto and TUDO_CIBERNETICO in ctx.plano.nomes:
        _aviso("Compre Tudo cibernético antes:", "reduz em 20% Esqueleto e Pele. Marque no roteiro para recalcular.")
    if EDGERUNNER in p.vantagens:
        _aviso("Com Edgerunner:", "dá para passar até 50 pontos do limite, perdendo 0,5% de vida por ponto.")
    _cartas(ctx, "Instalar agora", plano.dentro)
    _cartas(ctx, "Depois, quando couber", plano.fora)


def _aviso(destaque: str, texto: str) -> None:
    html(f'<p class="aviso" style="margin-top:12px"><b>{destaque}</b> {texto}</p>')


def _cartas(ctx: Contexto, titulo: str, itens: list[ImplantePlanejado]) -> None:
    if not itens:
        return
    html(f'<h3 style="margin:28px 0 12px">{titulo}</h3>')
    with bloco("cartas"):
        for item in itens:
            _carta(ctx, item)


def _carta(ctx: Contexto, item: ImplantePlanejado) -> None:
    implante, edicao = item.implante, ctx.edicao
    with bloco("carta" if item.cabe else "carta fora", "article"):
        html(f'{ctx.imagens.de("cibernetica", implante.nome, "foto")}<div style="display:flex;justify-content:space-between;gap:8px"><h3>{nome_duplo(implante)}{" ◆" if implante.iconico else ""}</h3>'
             f'<span class="custo">{item.custo}</span></div><p class="meta">{esc(implante.espaco)}{f" · {item.impedimento}" if item.impedimento else ""}</p>'
             f'<p>{esc(implante.funcao or "Alternativa do estilo; confira o efeito no medicânico.")}</p>')
        if item.cabe:
            caixa_com_texto("Instalado", implante.nome in edicao.personagem.implantes, lambda tem: ctx.mudar(lambda: edicao.marcar_implante(implante.nome, tem)), f"c-{implante.nome}")
