import pytest

from cyberpink.adaptadores.sqlite.repositorio import RepositorioSqlite
from cyberpink.adaptadores.wiki.imagens import ImagensDaWiki
from cyberpink.aplicacao.exportacao import pedido_ao_agente, roteiro_em_texto
from cyberpink.aplicacao.personagens import GestaoDePersonagens
from cyberpink.dominio.erros import AbaixoDoGasto, ErroDeDominio, PersonagemInexistente
from cyberpink.dominio.personagem import Campo, Reset


@pytest.fixture
def gestao(tmp_path, catalogo):
    return GestaoDePersonagens(RepositorioSqlite(tmp_path / "teste.db"), catalogo)


def montar(gestao):
    edicao = gestao.abrir(gestao.criar("V", "ghost").id)
    edicao.definir(Campo.NIVEL, 44)
    edicao.definir(Campo.PONTOS_DE_VANTAGEM, 42)
    edicao.definir(Campo.PONTOS_DE_ATRIBUTO, 8)
    edicao.definir_atributo("Moral", 20)
    return edicao


def test_tudo_que_foi_editado_volta_do_banco(gestao):
    edicao = montar(gestao)
    edicao.gastar_atributo("Inteligência", 9)
    edicao.marcar_vantagem("Ninjutsu", True)
    edicao.marcar_implante("Kerenzikov", True)
    edicao.marcar_arma("Overwatch", True)
    edicao.marcar_pendencia("atributos", True)
    edicao.informar_reset(Reset.USADO)
    assert gestao.abrir(edicao.personagem.id).personagem == edicao.personagem


def test_mudanca_recusada_nao_e_gravada(gestao):
    edicao = montar(gestao)
    edicao.marcar_vantagem("Ninjutsu", True)
    with pytest.raises(AbaixoDoGasto):
        edicao.definir(Campo.PONTOS_DE_VANTAGEM, 0)
    assert gestao.abrir(edicao.personagem.id).personagem.pontos_de_vantagem == 42


def test_personagens_sao_independentes(gestao):
    original = montar(gestao).personagem
    copia = gestao.duplicar(original.id)
    gestao.renomear(copia.id, "Outra V")
    gestao.abrir(copia.id).escolher_estilo("ninja")
    assert {(p.nome, p.estilo) for p in gestao.listar()} == {("V", "ghost"), ("Outra V", "ninja")}
    gestao.excluir(original.id)
    assert [p.nome for p in gestao.listar()] == ["Outra V"]
    with pytest.raises(PersonagemInexistente):
        gestao.abrir(original.id)


def test_nome_e_obrigatorio(gestao):
    with pytest.raises(ErroDeDominio):
        gestao.criar("  ")


def test_exportacao_marca_o_que_ja_tem(gestao):
    edicao = montar(gestao)
    edicao.marcar_vantagem("Ninjutsu", True)
    assert "Ninjutsu 3/3 (Moral) [já tenho]" in roteiro_em_texto(edicao.personagem, edicao.plano)
    assert '"Ninjutsu"' in pedido_ao_agente(edicao.personagem)


def test_imagens_so_da_lista_e_guardadas_em_disco(tmp_path, monkeypatch):
    acervo = ImagensDaWiki(tmp_path, {"Painkiller.png"})
    assert "/4/42/Painkiller.png/" in acervo.origem("Painkiller.png")
    with pytest.raises(KeyError):
        acervo.obter("../segredo")
    monkeypatch.setattr("cyberpink.adaptadores.wiki.imagens.urlopen", lambda *a, **k: (_ for _ in ()).throw(OSError()))
    assert acervo.obter("Painkiller.png") is None
    (tmp_path / "Painkiller.png").write_bytes(b"x")
    assert acervo.obter("Painkiller.png") == tmp_path / "Painkiller.png"


def test_todo_item_tem_imagem(catalogo):
    grupos = {"vantagens": catalogo.vantagens, "cibernetica": catalogo.implantes, "armas": catalogo.armas, "hacks": catalogo.hacks,
              "veiculos": [v.nome for v in (*catalogo.carros, *catalogo.motos)]}
    for grupo, nomes in grupos.items():
        assert not set(nomes) - set(catalogo.imagens[grupo])
