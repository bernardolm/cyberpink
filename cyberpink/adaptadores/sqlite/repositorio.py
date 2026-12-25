from __future__ import annotations

import sqlite3
from collections.abc import Iterator
from contextlib import contextmanager
from pathlib import Path

from ...aplicacao.portas import RepositorioDePersonagens
from ...dominio.erros import PersonagemInexistente
from ...dominio.personagem import GastoDeAtributo, Personagem, Reset

ESQUEMA = Path(__file__).with_name("esquema.sql")
COLUNAS = ("nome", "nivel", "credibilidade", "pontos_de_atributo", "pontos_de_vantagem", "pontos_do_relic", "capacidade", "reset", "estilo",
           "nivel_registrado", "credibilidade_registrada")
CONJUNTOS = {"vantagem": "vantagens", "implante": "implantes", "arma": "armas", "pendencia": "pendencias"}


class RepositorioSqlite(RepositorioDePersonagens):
    def __init__(self, arquivo: Path) -> None:
        self._arquivo = arquivo
        arquivo.parent.mkdir(parents=True, exist_ok=True)
        with self._conexao() as banco:
            banco.executescript(ESQUEMA.read_text(encoding="utf-8"))

    def listar(self) -> list[Personagem]:
        with self._conexao() as banco:
            return [self._montar(banco, linha) for linha in banco.execute("SELECT * FROM personagem ORDER BY atualizado_em DESC, id DESC").fetchall()]

    def obter(self, id: int) -> Personagem:
        with self._conexao() as banco:
            linha = banco.execute("SELECT * FROM personagem WHERE id = ?", (id,)).fetchone()
            if linha is None:
                raise PersonagemInexistente("Este personagem não existe mais.")
            return self._montar(banco, linha)

    def salvar(self, personagem: Personagem) -> None:
        valores = [self._valor(personagem, coluna) for coluna in COLUNAS]
        with self._conexao() as banco:
            if personagem.id is None:
                marcadores = ", ".join("?" * len(COLUNAS))
                personagem.id = banco.execute(f"INSERT INTO personagem ({', '.join(COLUNAS)}) VALUES ({marcadores})", valores).lastrowid
            else:
                atribuicoes = ", ".join(f"{coluna} = ?" for coluna in COLUNAS)
                alteradas = banco.execute(f"UPDATE personagem SET {atribuicoes}, atualizado_em = CURRENT_TIMESTAMP WHERE id = ?", [*valores, personagem.id]).rowcount
                if not alteradas:
                    raise PersonagemInexistente("Este personagem não existe mais.")
            self._gravar_atributos(banco, personagem)
            self._gravar_itens(banco, personagem)

    def excluir(self, id: int) -> None:
        with self._conexao() as banco:
            banco.execute("DELETE FROM personagem WHERE id = ?", (id,))

    @contextmanager
    def _conexao(self) -> Iterator[sqlite3.Connection]:
        banco = sqlite3.connect(self._arquivo)
        banco.row_factory = sqlite3.Row
        banco.execute("PRAGMA foreign_keys = ON")
        try:
            with banco:
                yield banco
        finally:
            banco.close()

    @staticmethod
    def _valor(personagem: Personagem, coluna: str) -> object:
        valor = getattr(personagem, coluna)
        return valor.value if isinstance(valor, Reset) else valor

    @staticmethod
    def _montar(banco: sqlite3.Connection, linha: sqlite3.Row) -> Personagem:
        personagem = Personagem(id=linha["id"], **{coluna: linha[coluna] for coluna in COLUNAS})
        personagem.reset = Reset(personagem.reset)
        for a in banco.execute("SELECT * FROM atributo WHERE personagem_id = ?", (linha["id"],)):
            personagem.atributos[a["nome"]] = a["valor"]
            if a["gasto_para"] is not None:
                personagem.gastos[a["nome"]] = GastoDeAtributo(a["gasto_de"], a["gasto_para"])
        for item in banco.execute("SELECT tipo, nome FROM item WHERE personagem_id = ?", (linha["id"],)):
            getattr(personagem, CONJUNTOS[item["tipo"]]).add(item["nome"])
        return personagem

    @staticmethod
    def _gravar_atributos(banco: sqlite3.Connection, personagem: Personagem) -> None:
        banco.execute("DELETE FROM atributo WHERE personagem_id = ?", (personagem.id,))
        for nome, valor in personagem.atributos.items():
            gasto = personagem.gastos.get(nome)
            banco.execute("INSERT INTO atributo VALUES (?, ?, ?, ?, ?)", (personagem.id, nome, valor, gasto and gasto.de, gasto and gasto.para))

    @staticmethod
    def _gravar_itens(banco: sqlite3.Connection, personagem: Personagem) -> None:
        banco.execute("DELETE FROM item WHERE personagem_id = ?", (personagem.id,))
        banco.executemany("INSERT INTO item VALUES (?, ?, ?)",
                          [(personagem.id, tipo, nome) for tipo, conjunto in CONJUNTOS.items() for nome in sorted(getattr(personagem, conjunto))])
