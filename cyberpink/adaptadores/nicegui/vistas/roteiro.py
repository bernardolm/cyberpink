from nicegui import ui

from ....aplicacao.exportacao import pedido_ao_agente, roteiro_em_texto
from ....dominio.planejador import LinhaDeAtributo, Roteiro
from ..componentes import bloco, botao, caixa, html
from ..contexto import Contexto
from ..marcacao import cor
from .comum import linha_de_vantagem, sem_plano


def mostrar(ctx: Contexto) -> None:
    if ctx.plano is None:
        return sem_plano()
    p, plano = ctx.edicao.personagem, ctx.plano
    with bloco("cabeca"):
        html("<div><h2>Roteiro de compra</h2><p>Calculado com o que você informou que já tem. Siga de cima para baixo; o número é o total de pontos gastos até ali.</p></div>")
        with bloco("botoes"):
            botao("Copiar roteiro", lambda: _copiar(roteiro_em_texto(p, ctx.plano)))
            botao("Copiar pedido para o agente", lambda: _copiar(pedido_ao_agente(p)), "botao quieto")
    with bloco("colunas"):
        with bloco("pilha"):
            _atributos(ctx)
            with bloco("painel", "section"):
                html("<h3>Relic</h3>")
                _lista(ctx, plano.relic, p.pontos_do_relic, "Informe seus pontos Relic. O primeiro marco custa 3 e exige Phantom Liberty.", "guardados")
        with bloco("painel", "section"):
            html(f"<h3>Vantagens: {plano.vantagens.pontos} de {p.pontos_de_vantagem} pontos</h3>")
            _lista(ctx, plano.vantagens, p.pontos_de_vantagem, "Informe os pontos de vantagem no perfil.", "sobraram: seus atributos atuais não abrem mais vantagens deste estilo")


def _lista(ctx: Contexto, roteiro: Roteiro, total: int, vazio: str, sobra: str) -> None:
    if not roteiro.ordem:
        return html(f'<p class="nota">{vazio}</p>') and None
    gastos = sum(v.pontos for v in roteiro.ordem if v.nome in ctx.edicao.personagem.vantagens)
    falta = roteiro.pontos - gastos
    if gastos:
        html(f'<p class="nota">Você já tem {gastos} de {total}. {f"Compre os não marcados: {falta}." if falta else "Nada mais a comprar agora."}</p>')
    acumulado = 0
    with bloco("passos", "ol"):
        for vantagem in roteiro.ordem:
            acumulado += vantagem.pontos
            linha_de_vantagem(ctx, vantagem, acumulado)
    if roteiro.resto:
        html(f'<p class="aviso"><b>{roteiro.resto} ponto(s)</b> {sobra}.</p>')


def _atributos(ctx: Contexto) -> None:
    p, plano = ctx.edicao.personagem, ctx.plano.atributos
    with bloco("painel", "section"):
        html("<h3>Atributos</h3>")
        total = p.soma_dos_atributos + p.pontos_de_atributo
        if total > p.teto_dos_atributos:
            sobra = p.teto_dos_atributos - p.soma_dos_atributos
            conselho = f"Se os atributos estiverem certos, restam {sobra} a gastar." if sobra >= 0 else "Revise os atributos ou o nível."
            html(f'<p class="aviso"><b>Confira os pontos.</b> Atributos ({p.soma_dos_atributos}) mais pontos a gastar ({p.pontos_de_atributo}) dão {total}; '
                 f"no nível {p.nivel} o máximo é {p.teto_dos_atributos}. {conselho}</p>")
        with bloco("passos", "ol"):
            for posicao, linha in enumerate(plano.linhas, 1):
                _linha_de_atributo(ctx, linha, posicao)
        if any(linha.sobe for linha in plano.linhas):
            html('<p class="nota">Sugestão para os pontos a gastar. Gastou no jogo? Marque: o perfil é atualizado e o roteiro, recalculado.</p>')
        if plano.proximo:
            html(f'<p class="aviso"><b>Próximo alvo:</b> {plano.proximo[0]} {plano.proximo[1]} quando ganhar pontos.</p>')
        elif plano.livres:
            html(f'<p class="aviso"><b>{plano.livres} pontos livres.</b> Os marcos do estilo já foram atingidos.</p>')


def _linha_de_atributo(ctx: Contexto, linha: LinhaDeAtributo, posicao: int) -> None:
    edicao, nome = ctx.edicao, linha.atributo
    if linha.sobe:
        partes = [f"abre {'as faixas' if len(linha.marcos_abertos) > 1 else 'a faixa'} {' e '.join(map(str, linha.marcos_abertos))}"] if linha.marcos_abertos else []
        partes += [f"rumo ao marco {linha.marco_em_andamento}"] if linha.marco_em_andamento else []
        valor, texto = f"{linha.de} → {linha.para}", " · ".join(partes)
    else:
        valor, texto = str(linha.para), "já está no máximo" if linha.para >= 20 else "não gaste pontos aqui agora"
    with bloco(marca="li"), bloco("item com-icone", "label" if linha.sobe else "div", cor(nome)):
        if linha.sobe:
            caixa(False, lambda _: ctx.mudar(lambda: edicao.gastar_atributo(nome, linha.para)), f"a-{nome}", f"Já gastei no jogo: atualizar {nome} para {linha.para}")
        else:
            html("<span></span>")
        html(f'<span class="num">{posicao}</span>{ctx.imagens.de("atributos", nome)}<span><b>{nome} {valor}</b><small>{texto}</small></span>')
        if linha.gasto:
            botao(f"Desfazer {linha.gasto.de} → {linha.gasto.para}", lambda: ctx.mudar(lambda: edicao.desfazer_atributo(nome)), "botao quieto")
        else:
            html(f'<span class="num">{f"+{linha.para - linha.de}" if linha.sobe else ""}</span>')


def _copiar(texto: str) -> None:
    ui.clipboard.write(texto)
    ui.notify("Copiado", position="top")
