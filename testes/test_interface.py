import pytest
from nicegui import ui
from nicegui.testing import User

from cyberpink.composicao import montar
from cyberpink.dominio.erros import PersonagemInexistente


@pytest.fixture
def aplicativo(user: User, tmp_path):
    return montar(tmp_path)


def textos(user: User) -> str:
    with user:
        return " ".join(e.content for e in user.client.elements.values() if isinstance(e, ui.html))


async def test_lista_abre_vazia_e_mostra_os_criados(user: User, aplicativo):
    await user.open("/")
    assert "Nenhum personagem ainda" in textos(user)
    aplicativo.gestao.criar("<b>Jackie</b>")
    await user.open("/")
    assert "&lt;b&gt;Jackie&lt;/b&gt;" in textos(user) and "<b>Jackie</b>" not in textos(user)


async def test_pagina_mostra_plano_com_imagens_e_aviso_de_fa(user: User, aplicativo):
    v = aplicativo.gestao.criar("V", "ghost")
    await user.open(f"/personagem/{v.id}")
    pagina = textos(user)
    assert "Roteiro de compra" in pagina and pagina.count('src="/img/') >= 12
    assert "sem aprovação ou endosso da CD PROJEKT RED" in pagina


async def test_personagem_excluido_volta_para_a_lista(user: User, aplicativo):
    v = aplicativo.gestao.criar("V")
    aplicativo.gestao.excluir(v.id)
    with pytest.raises(PersonagemInexistente):
        aplicativo.gestao.abrir(v.id)
    await user.open(f"/personagem/{v.id}")
    await user.should_see(ui.input)
