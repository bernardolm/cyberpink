"""Lê o catálogo gerado por conhecimento/gerar.py."""
from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from ...aplicacao.portas import FonteDoCatalogo
from ...dominio.catalogo import Arma, Carro, Catalogo, Estilo, FilaDeHacks, Hack, Implante, Moto, Referencia, Vantagem


class CatalogoJson(FonteDoCatalogo):
    def __init__(self, arquivo: Path) -> None:
        self._arquivo = arquivo

    def carregar(self) -> Catalogo:
        d = json.loads(self._arquivo.read_text(encoding="utf-8"))
        e = d["equipamento"]
        return Catalogo(
            versao_do_jogo=d["jogo"], data_da_pesquisa=d["pesquisa"], nota_minima=d["notaMinima"],
            vantagens={v["en"]: Vantagem(v["en"], v["pt"], v["arvore"], v["atributo"], v["ranks"], v["custo"], tuple(v["requer"]), v["efeito"]) for v in d["vantagens"]},
            implantes={n: Implante(n, i["pt"], i["espaco"], i["custo"], i["funcao"], bool(i["iconica"]), i.get("livre", False)) for n, i in e["cibernetica"].items()},
            armas={n: Arma(n, a["pt"], a["tipo"], a["obter"], a["disponibilidade"]) for n, a in e["armas"].items()},
            hacks={n: Hack(n, h["pt"], h.get("livre", False)) for n, h in e["hacks"].items()},
            carros=tuple(Carro(c["nome"], c["nome"], c["mph"], c["dirige"], c["obter"]) for c in e["carros"]),
            motos=tuple(Moto(m["nome"], m["nome"], m["cv"], m["preco"], m["obter"]) for m in e["motos"]),
            estilos={k: self._estilo(k, x) for k, x in d["estilos"].items()},
            espacos=e["espacos"], imagens=d["imagens"], referencias=self._referencias(d["bibliografia"]),
        )

    @staticmethod
    def _estilo(chave: str, x: dict[str, Any]) -> Estilo:
        return Estilo(chave, x["nome"], x["resumo"], x["so"], x["dif"], x["ciclo"], x["fraco"], x["variante"], tuple((a, m) for a, m in x["marcos"]), x["nota"],
                      x["adocao"], tuple(x["relic"]), tuple(x["ciber"]), tuple(x["armas"]), tuple(FilaDeHacks(*h) for h in x["hacks"]), x["completas"], x["parciais"])

    @staticmethod
    def _referencias(b: dict[str, Any]) -> tuple[Referencia, ...]:
        paginas = [Referencia(f["titulo"], f["url"], f["tipo"], f["situacao"], f["uso"]) for f in b["fontes"]]
        videos = [Referencia(v["titulo"], v["url"], "Vídeos", v["situacao"], canal=v["canal"], visualizacoes=v["visualizacoes"], likes=v["likes"]) for v in b["videos"]]
        return (*paginas, *sorted(videos, key=lambda v: -v.visualizacoes))
