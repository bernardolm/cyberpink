"""Textos para levar o plano para fora do app."""
from __future__ import annotations

import json

from ..dominio.personagem import Personagem
from ..dominio.planejador import Plano


def roteiro_em_texto(personagem: Personagem, plano: Plano) -> str:
    gastos = 0
    linhas = [f"{personagem.nome}: {plano.estilo.nome}, nível {personagem.nivel}", "", "ATRIBUTOS"]
    linhas += [f"{x.atributo} {x.de} → {x.para}" if x.sobe else f"{x.atributo} {x.para} (manter)" for x in plano.atributos.linhas]
    linhas += ["", "VANTAGENS"]
    for v in plano.vantagens.ordem:
        gastos += v.pontos
        linhas.append(f"{gastos}. {v.titulo} {v.ranks}/{v.ranks} ({v.arvore}){_ja_tem(v.nome in personagem.vantagens)}")
    linhas += ["", "RELIC", *(f"{v.titulo} ({v.pontos}){_ja_tem(v.nome in personagem.vantagens)}" for v in plano.relic.ordem)]
    linhas += ["", "CIBERNÉTICA", *(f"{i.implante.titulo} ({i.custo}){_ja_tem(i.implante.nome in personagem.implantes)}" for i in plano.cibernetica.dentro)]
    return "\n".join(linhas)


def pedido_ao_agente(personagem: Personagem) -> str:
    dados = {
        "nome": personagem.nome, "nivel": personagem.nivel, "credibilidade": personagem.credibilidade, "atributos": personagem.atributos,
        "pontosAtributo": personagem.pontos_de_atributo, "pontosVantagem": personagem.pontos_de_vantagem, "pontosRelic": personagem.pontos_do_relic,
        "capacidade": personagem.capacidade, "reset": personagem.reset.value, "estilo": personagem.estilo,
        "vantagens": sorted(personagem.vantagens), "implantes": sorted(personagem.implantes), "armas": sorted(personagem.armas),
    }
    return f"Leia conhecimento/base.md e siga a seção 1. Monte a melhor build para este personagem:\n\n{json.dumps(dados, ensure_ascii=False, indent=2)}"


def _ja_tem(tem: bool) -> str:
    return " [já tenho]" if tem else ""
