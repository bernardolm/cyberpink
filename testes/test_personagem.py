import pytest

from cyberpink.dominio.erros import AbaixoDoGasto, GastoInvalido
from cyberpink.dominio.personagem import Campo, Ficha, Personagem


@pytest.fixture
def ficha(catalogo):
    p = Personagem("V", nivel=44, credibilidade=50, pontos_de_atributo=8, pontos_de_vantagem=10, pontos_do_relic=6)
    p.atributos |= {"Corpo": 9, "Reflexos": 9, "Moral": 15}
    return Ficha(p, catalogo)


def test_sem_gastos_os_numeros_sao_livres(ficha):
    ficha.definir(Campo.NIVEL, 20)
    ficha.definir_atributo("Corpo", 3)
    ficha.definir(Campo.PONTOS_DE_VANTAGEM, 0)
    assert (ficha.personagem.nivel, ficha.personagem.atributos["Corpo"], ficha.personagem.pontos_de_vantagem) == (20, 3, 0)


def test_pontos_de_vantagem_nao_caem_abaixo_do_gasto(ficha):
    ficha.comprar_vantagem("Painkiller")
    with pytest.raises(AbaixoDoGasto, match="abaixo de 1"):
        ficha.definir(Campo.PONTOS_DE_VANTAGEM, 0)
    ficha.definir(Campo.PONTOS_DE_VANTAGEM, 12)
    assert ficha.personagem.pontos_de_vantagem == 12


def test_relic_nao_cai_abaixo_do_gasto(ficha):
    ficha.comprar_vantagem("Emergency Cloaking")
    with pytest.raises(AbaixoDoGasto):
        ficha.definir(Campo.PONTOS_DO_RELIC, 2)


def test_nivel_e_credibilidade_so_crescem_depois_de_um_gasto(ficha):
    ficha.comprar_vantagem("Painkiller")
    for campo in (Campo.NIVEL, Campo.CREDIBILIDADE):
        with pytest.raises(AbaixoDoGasto):
            ficha.definir(campo, 10)
    ficha.definir(Campo.NIVEL, 45)
    ficha.devolver_vantagem("Painkiller")
    ficha.definir(Campo.NIVEL, 40)


def test_nivel_respeita_os_atributos_ja_distribuidos(ficha):
    ficha.personagem.atributos["Moral"] = 20
    with pytest.raises(AbaixoDoGasto, match="atributos"):
        ficha.definir(Campo.NIVEL, 5)


def test_atributo_nao_cai_abaixo_do_que_a_vantagem_exige(ficha):
    ficha.comprar_vantagem("Painkiller")
    ficha.definir_atributo("Corpo", 4)
    with pytest.raises(AbaixoDoGasto, match="Analgésico"):
        ficha.definir_atributo("Corpo", 3)


def test_capacidade_nao_cai_abaixo_do_instalado(ficha):
    ficha.definir(Campo.CAPACIDADE, 200)
    ficha.marcar_implante("Kerenzikov", True)
    with pytest.raises(AbaixoDoGasto):
        ficha.definir(Campo.CAPACIDADE, 5)
    ficha.definir(Campo.CAPACIDADE, None)


def test_gastar_e_desfazer_atributo(ficha):
    ficha.gastar_atributo("Corpo", 15)
    p = ficha.personagem
    assert (p.atributos["Corpo"], p.pontos_de_atributo) == (15, 2)
    with pytest.raises(AbaixoDoGasto, match="Desfazer"):
        ficha.definir_atributo("Corpo", 14)
    ficha.desfazer_atributo("Corpo")
    assert (p.atributos["Corpo"], p.pontos_de_atributo, p.gastos) == (9, 8, {})


def test_nao_gasta_atributo_que_nao_tem(ficha):
    with pytest.raises(GastoInvalido):
        ficha.gastar_atributo("Corpo", 20)


def test_comprar_traz_os_prerequisitos_e_devolver_leva_os_dependentes(ficha, catalogo):
    dependente = next(v for v in catalogo.vantagens.values() if v.requer and v.arvore == "Corpo" and v.atributo <= 9)
    ficha.comprar_vantagem(dependente.nome)
    assert set(dependente.requer) <= ficha.personagem.vantagens
    ficha.devolver_vantagem(dependente.requer[0])
    assert dependente.nome not in ficha.personagem.vantagens


def test_recusa_vantagem_sem_atributo_ou_sem_pontos(ficha):
    with pytest.raises(GastoInvalido, match="exige"):
        ficha.comprar_vantagem("Overclock")
    ficha.personagem.pontos_de_vantagem = 0
    with pytest.raises(GastoInvalido, match="restam 0"):
        ficha.comprar_vantagem("Painkiller")
