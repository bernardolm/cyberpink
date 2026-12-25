#!/usr/bin/env python3
"""Gera base.md, bibliografia.md e ../cyberpink/dados/catalogo.json a partir de fontes/.

Uso: python3 conhecimento/gerar.py            valida e grava
     python3 conhecimento/gerar.py --validar  só valida
O passo a passo de atualização está em conhecimento/metodo.md.
"""
import collections
import json
import statistics
import sys
from pathlib import Path
from urllib.parse import parse_qs, urlparse

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent))

from cyberpink.adaptadores.catalogo_json.fonte import CatalogoJson  # noqa: E402
from cyberpink.dominio.catalogo import ATRIBUTOS  # noqa: E402
from cyberpink.dominio.planejador import distribuir_atributos, ordenar_vantagens  # noqa: E402

FONTES = AQUI / "fontes"
CATALOGO = AQUI.parent / "cyberpink" / "dados" / "catalogo.json"

VERSAO_JOGO = "2.51"
DATA_PESQUISA = "2026-12-25"
# Ordem dos parâmetros do planejador oficial: a = atributos, demais = uma árvore cada.
PARAMETROS = {"b": "Corpo", "r": "Reflexos", "i": "Inteligência", "t": "Habilidade Técnica", "c": "Moral", "e": "Relic"}
DIGITOS = "0123456789abcdefghijk"
# Entraram na 2.5; links antigos não têm estes nós.
NOVOS_25 = {"Double Trouble", "Two Right Hands", "Triple Tequila", "Splash of Love", "Keep 'Em Comin'"}
FUNDACAO = {"Painkiller", "Dash", "All Things Cyber", "Renaissance Punk"}
PESO_PARCIAL, PESO_IDENTIDADE, PESO_FUNDACAO, NOTA_MINIMA = 0.1, 0.6, 0.4, 0.3
FATOR_OUTRA_ARMA = 0.5


def ler(nome):
    return json.loads((FONTES / nome).read_text(encoding="utf-8"))


def ler_vantagens():
    vantagens, arvore = {}, None
    for linha in (FONTES / "vantagens.txt").read_text(encoding="utf-8").splitlines():
        if not linha:
            continue
        if linha.startswith("#"):
            arvore = linha[1:]
            continue
        attr, ranks, en, pt, req, armas, efeito = linha.split("|")
        ranks, _, custo = ranks.partition(":")
        vantagens[en] = dict(en=en, pt=pt, arvore=arvore, atributo=int(attr), ranks=int(ranks), custo=int(custo or 1),
                             requer=[r for r in req.split(";") if r], armas=armas, efeito=efeito)
    for v in vantagens.values():
        for r in v["requer"]:
            if r not in vantagens:
                raise SystemExit(f"Pré-requisito inexistente: {v['en']} -> {r}")
    return vantagens


def pontos(v):
    return v["ranks"] * v["custo"]


def decodificar(link, V):
    """Link do planejador oficial -> (atributos, {vantagem: pontos}, erros de regra)."""
    q = {k: x[0] for k, x in parse_qs(urlparse(link).query, keep_blank_values=True).items()}
    attrs = dict(zip(ATRIBUTOS, (DIGITOS.index(c) for c in q["a"])))
    build, erros = {}, 0
    for letra, arvore in PARAMETROS.items():
        nos = [n for n, v in V.items() if v["arvore"] == arvore]
        ordens = [nos] if arvore != "Moral" else [[n for n in nos if n not in NOVOS_25], nos]
        melhor = None
        for ordem in ordens:
            digitos = q.get(letra, "")
            lido = {n: int(d) for n, d in zip(ordem, digitos) if d != "0"}
            e = 50 * (len(digitos) > len(ordem))
            for n, p in lido.items():
                e += p > pontos(V[n])
                e += sum(lido.get(r, 0) < pontos(V[r]) for r in V[n]["requer"])
                e += arvore != "Relic" and V[n]["atributo"] > attrs[arvore]
            if melhor is None or e < melhor[0]:
                melhor = (e, lido)
        erros += melhor[0]
        build.update(melhor[1])
    return attrs, build, erros


def consenso(V, builds, estilos):
    completas = collections.defaultdict(lambda: collections.defaultdict(list))
    parciais = collections.defaultdict(collections.Counter)
    n_parciais, attrs = collections.Counter(), collections.defaultdict(list)
    for b in builds:
        if b["estilo"] not in estilos:
            raise SystemExit(f"Estilo desconhecido: {b['estilo']}")
        if b["tipo"] == "planejador":
            a, lido, erros = decodificar(b["link"], V)
            if erros:
                raise SystemExit(f"Build inválida ({erros} erros): {b['fonte']}\n{b['link']}")
            completas[b["estilo"]][b["fonte"]].append({n for n, p in lido.items() if p >= pontos(V[n])})
        else:
            a = b["atributos"]
            faltam = set(b["vantagens"]) - set(V)
            if faltam:
                raise SystemExit(f"Vantagem inexistente em {b['fonte']}: {faltam}")
            if b["tipo"] == "completa":
                completas[b["estilo"]][b["fonte"]].append(set(b["vantagens"]))
            else:
                n_parciais[b["estilo"]] += 1
                parciais[b["estilo"]].update(b["vantagens"])
        if a:
            attrs[b["estilo"]].append(a)
    res = {}
    for e in estilos:
        fontes = completas[e]
        # Arredonda porque a soma de frações varia no último dígito entre versões do Python e mudaria os empates.
        adocao = {n: round(sum(sum(n in s for s in ss) / len(ss) for ss in fontes.values()) / len(fontes), 9) for n in V}
        res[e] = dict(adocao=adocao, parciais=parciais[e], completas=len(fontes), n_parciais=n_parciais[e],
                      mediana={a: statistics.median(x[a] for x in attrs[e]) for a in ATRIBUTOS},
                      fontes=sorted({b["fonte"] for b in builds if b["estilo"] == e}))
    geral = {n: round(sum(r["adocao"][n] for r in res.values()) / len(res), 9) for n in V}
    for e, r in res.items():
        # Estilo híbrido soma parte da adoção de outro estilo.
        mistura = estilos[e].get("mistura", {})
        base = {n: min(1, r["adocao"][n] + sum(p * res[o]["adocao"][n] for o, p in mistura.items())) for n in V}
        r["nota"] = {}
        for n, v in V.items():
            nota = base[n] + PESO_PARCIAL * min(3, r["parciais"][n]) + PESO_IDENTIDADE * max(0, base[n] - geral[n]) + PESO_FUNDACAO * (n in FUNDACAO)
            if v["armas"] and v["armas"] not in estilos[e]["classes"]:
                nota *= FATOR_OUTRA_ARMA
            r["nota"][n] = round(nota, 3)
    return res, geral


def nome(V, n):
    return f"{V[n]['pt']} ({n})" if V[n]["pt"] != n else n


def nome_ciber(n, i):
    rotulo = n if i["pt"] == n else f"{i['pt']} ({n})"
    return rotulo + ("†" if i.get("livre") else "") + ("*" if i["iconica"] else "")


minuscula = lambda t: t[0].lower() + t[1:]


def nome_arma(n, eq):
    pt = eq["armas"][n]["pt"]
    return n if pt == n else f"{pt} ({n})"


def hacks_pt(fila, eq):
    for n in sorted(eq["hacks"], key=len, reverse=True):
        fila = fila.replace(n, eq["hacks"][n]["pt"])
    return fila


def tabela(cab, linhas):
    return "\n".join(["| " + " | ".join(cab) + " |", "|" + "---|" * len(cab)] + ["| " + " | ".join(str(c) for c in l) + " |" for l in linhas])


ARMAS_TXT = {"": "todas", "ESC": "escopetas e metralhadoras", "CONT": "contundentes", "LAM": "lâminas", "ARSMG": "fuzis de assalto e submetralhadoras",
             "PREC": "pistolas, revólveres e fuzis de precisão", "PIST": "pistolas/revólveres", "ARR": "arremesso", "TECH": "tecnológicas", "SMART": "inteligentes"}


def secao_estilo(k, e, r, V, eq, catalogo):
    degraus, livres = distribuir_atributos(e["marcos"], dict.fromkeys(ATRIBUTOS, 3), 66)
    a = dict.fromkeys(ATRIBUTOS, 3) | {d.atributo: d.para for d in degraus}
    ordem = [v.nome for v in ordenar_vantagens(catalogo, r["nota"], a, 80)[0]]
    adot = lambda n: f"{round(100 * r['adocao'][n])}%"
    nucleo = sorted((n for n in V if r["nota"][n] >= 1.1 and V[n]["arvore"] != "Relic"), key=lambda n: -r["nota"][n])[:18]
    debate = sorted((n for n in V if 0.25 <= r["adocao"][n] <= 0.6 and V[n]["arvore"] != "Relic"), key=lambda n: -r["adocao"][n])[:10]
    cap, acum, linhas = 0, 0, []
    for c in e["ciber"]:
        i = eq["cibernetica"][c]
        custo = round(i["custo"] * 0.8) if i["espaco"] in ("Esqueleto", "Pele") else i["custo"]
        acum += custo
        linhas.append((nome_ciber(c, i), i["espaco"], custo, acum, i["funcao"] or "—"))
    confianca = "alta" if r["completas"] >= 5 else "média" if r["completas"] >= 3 else "baixa"
    s = [f"### {e['nome']} — `{k}`", "", f"{e['resumo']}. Sistema operacional: {e['so']}. Dificuldade: {e['dif'].lower()}.",
         f"Evidência: {r['completas']} fontes com build completa e {r['n_parciais']} parciais. Confiança {confianca}.", "",
         "**Atributos no nível 60:** " + ", ".join(f"{x} {a[x]}" for x in ATRIBUTOS) + (f"; {livres} pontos livres" if livres else "") + ".",
         "**Mediana das fontes:** " + ", ".join(f"{x} {r['mediana'][x]:g}" for x in ATRIBUTOS) + ".",
         "**Marcos, em ordem:** " + " → ".join(f"{x} {n}" for x, n in e["marcos"]) + ".", "",
         "**Núcleo (adoção nas builds completas):** " + "; ".join(f"{nome(V, n)} {adot(n)}" for n in nucleo) + ".", "",
         "**Ordem de referência com 80 pontos:** " + " → ".join(f"{V[n]['pt']} {V[n]['ranks']}/{V[n]['ranks']}" for n in ordem) + ".", "",
         "**Fontes divergem sobre:** " + ("; ".join(f"{V[n]['pt']} {adot(n)}" for n in debate) or "nada relevante") + ".", "",
         "**Relic, em ordem:** " + " → ".join(f"{nome(V, n)} [{pontos(V[n])}]" for n in e["relic"]) + ".", "",
         "**Cibernética por prioridade** (custo já com -20% em Esqueleto e Pele; * icônica):", "",
         tabela(["Item", "Espaço", "Custo", "Acumulado", "Função"], linhas), "",
         "**Armas:** " + "; ".join(f"{nome_arma(w, eq)}: {minuscula(eq['armas'][w]['tipo'])}" if w in eq["armas"] else w for w in e["armas"]) + "."]
    if e["hacks"]:
        s.append("**Hacks:** " + " ".join(f"{h[0]}: {hacks_pt(h[1], eq)} ({h[2]})." for h in e["hacks"]))
    s += ["", f"**Ciclo de combate:** {e['ciclo']}", f"**Ponto fraco:** {e['fraco']}", f"**Variações:** {e['variante']}", ""]
    return "\n".join(s)


def main():
    V, builds, estilos = ler_vantagens(), ler("builds.json"), ler("estilos.json")
    imagens = ler("imagens.json")
    eq, bib, glossario = ler("equipamento.json"), ler("bibliografia.json"), ler("glossario.json")
    urls = {f["url"] for f in bib["fontes"]} | {v["url"] for v in bib["videos"]}
    sem = {b["fonte"] for b in builds} - urls
    if sem:
        raise SystemExit(f"Fontes de builds fora da bibliografia: {sem}")
    for k, e in estilos.items():
        for c in e["ciber"]:
            if c not in eq["cibernetica"]:
                raise SystemExit(f"Cibernética desconhecida em {k}: {c}")
    itens = dict(vantagens=V, cibernetica=eq["cibernetica"], armas=eq["armas"], hacks=eq["hacks"], atributos=[*ATRIBUTOS, "Relic"],
                 veiculos=[x["nome"] for x in eq["carros"] + eq["motos"]])
    falta = [n for g, ns in itens.items() for n in ns if n not in imagens[g]]
    if falta:
        raise SystemExit(f"Sem imagem em imagens.json: {falta}")
    R, geral = consenso(V, builds, estilos)
    n_link = sum(b["tipo"] == "planejador" for b in builds)
    print(f"{len(V)} vantagens, {len(builds)} builds ({n_link} decodificadas sem erro de regra), {len(estilos)} estilos, {len(urls)} URLs")
    if "--validar" in sys.argv:
        return

    dados = dict(jogo=VERSAO_JOGO, pesquisa=DATA_PESQUISA, notaMinima=NOTA_MINIMA, atributos=ATRIBUTOS, vantagens=list(V.values()),
                 estilos={k: dict(e, nota={n: x for n, x in R[k]["nota"].items() if x >= NOTA_MINIMA},
                                  adocao={n: round(100 * x) for n, x in R[k]["adocao"].items() if x},
                                  completas=R[k]["completas"], parciais=R[k]["n_parciais"]) for k, e in estilos.items()},
                 equipamento=eq, glossario=glossario, bibliografia=bib, imagens=imagens)
    CATALOGO.parent.mkdir(parents=True, exist_ok=True)
    CATALOGO.write_text(json.dumps(dados, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    catalogo = CatalogoJson(CATALOGO).carregar()

    universais = sorted((n for n in V if geral[n] >= 0.7), key=lambda n: -geral[n])
    arvores = []
    for t in [*ATRIBUTOS, "Relic"]:
        arvores += [f"### {t}", "", tabela(["Atrib.", "Ranks", "Vantagem", "Requer (no último rank)", "Vale para", "Efeito"],
                    [(v["atributo"] or "—", f"{v['ranks']}" + (f" (custa {v['custo']})" if v["custo"] > 1 else ""), nome(V, v["en"]),
                      "; ".join(V[r]["pt"] for r in v["requer"]) or "—", ARMAS_TXT[v["armas"]], v["efeito"]) for v in V.values() if v["arvore"] == t]), ""]
    base = (FONTES / "base.modelo.md").read_text(encoding="utf-8")
    troca = {
        "VERSAO": VERSAO_JOGO, "DATA": DATA_PESQUISA, "N_VANTAGENS": len(V), "N_BUILDS": len(builds), "N_LINKS": n_link, "N_URLS": len(urls),
        "UNIVERSAIS": "; ".join(f"{nome(V, n)} {round(100 * geral[n])}%" for n in universais),
        "INDICE": "\n".join(f"- `{k}`: {e['nome']} — {e['resumo'].lower()}" for k, e in estilos.items()),
        "ESTILOS": "\n".join(secao_estilo(k, e, R[k], V, eq, catalogo) for k, e in estilos.items()),
        "ARVORES": "\n".join(arvores),
        "CIBERNETICA": tabela(["Espaço (quantidade)", "Itens e custo de capacidade"], [
            (f"{s} ({q})", "; ".join(f"{nome_ciber(n, i)} {i['custo']}" for n, i in eq["cibernetica"].items() if i["espaco"] == s)) for s, q in eq["espacos"].items()]),
        "ARMAS": tabela(["Arma", "Tipo", "Como obter", "Disponibilidade"], [(nome_arma(n, eq), x["tipo"], x["obter"], x["disponibilidade"]) for n, x in eq["armas"].items()]),
        "GLOSSARIO": "\n".join(f"- **{g}:** " + "; ".join(f"{en} = {pt}" for en, pt in t.items()) + "." for g, t in glossario.items()),
        "CARROS": tabela(["Veículo", "Final (mph)", "Dirigibilidade relatada", "Obtenção"], [(c["nome"], c["mph"], c["dirige"], c["obter"]) for c in eq["carros"]]),
        "MOTOS": tabela(["Moto", "Potência (cv)", "Preço", "Obtenção"], [(m["nome"], m["cv"], m["preco"] or "grátis", m["obter"]) for m in eq["motos"]]),
    }
    for k, x in troca.items():
        base = base.replace("{{" + k + "}}", str(x))
    if "{{" in base:
        raise SystemExit("Marcador sem valor em base.modelo.md")
    (AQUI / "base.md").write_text(base, encoding="utf-8")

    b = ["# Bibliografia", "", f"Gerada por `gerar.py` a partir de `fontes/bibliografia.json`. Pesquisa de {DATA_PESQUISA}, jogo na versão {VERSAO_JOGO}.", "",
         "Situação: **lida** = página aberta e dados extraídos; **trecho** = só o trecho devolvido pela busca; **indireta** = citada por outra fonte; "
         "**bloqueada** / **não aberta** = sem leitura, não sustenta nada na base; **rejeitada** = consultada e descartada.", ""]
    for t in dict.fromkeys(f["tipo"] for f in bib["fontes"]):
        b += [f"## {t}", "", tabela(["Fonte", "Situação", "Uso"], [(f"[{f['titulo']}]({f['url']})", f["situacao"], f["uso"]) for f in bib["fontes"] if f["tipo"] == t]), ""]
    b += ["## Vídeos (YouTube)", "", "Números lidos na data da pesquisa. O conteúdo em vídeo não foi assistido: usa-se o link do planejador na descrição ou só título e métricas.", "",
          tabela(["Vídeo", "Canal", "Data", "Visualizações", "Likes", "Uso"], [(f"[{v['titulo']}]({v['url']})", v["canal"], v["data"], f"{v['visualizacoes']:,}".replace(",", "."),
                 f"{v['likes']:,}".replace(",", "."), v["situacao"]) for v in sorted(bib["videos"], key=lambda v: -v["visualizacoes"])]), ""]
    (AQUI / "bibliografia.md").write_text("\n".join(b), encoding="utf-8")
    print("Gravados: base.md, bibliografia.md,", CATALOGO.relative_to(AQUI.parent))


if __name__ == "__main__":
    main()
