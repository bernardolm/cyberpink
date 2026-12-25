import random

import pytest

from cyberpink.dominio.catalogo import ATRIBUTOS
from cyberpink.dominio.personagem import Personagem
from cyberpink.dominio.planejador import Planejador


def sortear(catalogo, semente):
    r = random.Random(semente)
    p = Personagem("V", nivel=r.randint(1, 60), estilo=r.choice(list(catalogo.estilos)), pontos_de_atributo=r.randint(0, 40), pontos_do_relic=r.randint(0, 15))
    p.atributos = {a: r.randint(3, 20) for a in ATRIBUTOS}
    for nome in r.sample(list(catalogo.vantagens), 8):
        pacote = catalogo.pacote(nome, p.vantagens)
        if all(v.do_relic or v.atributo <= p.atributos[v.arvore] for v in pacote):
            p.vantagens |= {v.nome for v in pacote}
    tidas = [catalogo.vantagens[n] for n in p.vantagens]
    p.pontos_de_vantagem = max(sum(v.pontos for v in tidas if not v.do_relic), r.randint(0, 83))
    p.pontos_do_relic = max(sum(v.pontos for v in tidas if v.do_relic), p.pontos_do_relic)
    p.implantes = set(r.sample(list(catalogo.implantes), r.randint(0, 4)))
    return p


@pytest.mark.parametrize("semente", range(60))
def test_plano_respeita_as_regras_do_jogo(catalogo, semente):
    p = sortear(catalogo, semente)
    plano = Planejador(catalogo).planejar(p)
    vistas = set()
    for v in (*plano.vantagens.ordem, *plano.relic.ordem):
        assert set(v.requer) <= vistas
        assert v.do_relic or v.atributo <= p.atributos[v.arvore]
        vistas.add(v.nome)
    assert p.vantagens <= vistas
    assert plano.vantagens.pontos + plano.vantagens.resto == p.pontos_de_vantagem
    assert plano.relic.pontos + plano.relic.resto == p.pontos_do_relic
    assert min(plano.vantagens.resto, plano.relic.resto, plano.atributos.livres) >= 0
    assert {i.implante.nome for i in plano.cibernetica.dentro} >= p.implantes


def test_marcar_o_que_o_plano_pediu_nao_muda_o_plano(catalogo):
    p = Personagem("V", nivel=44, estilo="ghost", pontos_de_vantagem=42)
    p.atributos = dict(zip(ATRIBUTOS, (3, 3, 15, 16, 20)))
    antes = Planejador(catalogo).planejar(p).vantagens
    p.vantagens = {v.nome for v in antes.ordem[:20]}
    assert Planejador(catalogo).planejar(p).vantagens == antes


def test_analgesico_nao_aparece_com_corpo_3(catalogo):
    p = Personagem("V", nivel=44, estilo="ghost", pontos_de_vantagem=42, pontos_de_atributo=8)
    p.atributos = dict(zip(ATRIBUTOS, (3, 3, 15, 16, 20)))
    assert "Painkiller" not in Planejador(catalogo).planejar(p).nomes


def test_sem_estilo_nao_ha_plano(catalogo):
    assert Planejador(catalogo).planejar(Personagem("V")) is None
