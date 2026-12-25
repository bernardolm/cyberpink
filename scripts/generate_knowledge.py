#!/usr/bin/env python3
"""Generates base.md, bibliography.md and ../../cyberpink/data/catalog.json from sources/.

Usage: python3 scripts/generate_knowledge.py             validates and writes
       python3 scripts/generate_knowledge.py --validate  only validates
The update steps are in docs/knowledge/method.md.
"""
import collections
import json
import statistics
import sys
from pathlib import Path
from urllib.parse import parse_qs, urlparse

ROOT = Path(__file__).resolve().parent.parent
HERE = ROOT / "docs" / "knowledge"
sys.path.insert(0, str(ROOT))

from cyberpink.adapters.json_catalog.source import JsonCatalog  # noqa: E402
from cyberpink.domain.catalog import ATTRIBUTES  # noqa: E402
from cyberpink.domain.planner import distribute_attributes, order_perks  # noqa: E402

SOURCES = HERE / "sources"
CATALOG = ROOT / "cyberpink" / "data" / "catalog.json"

GAME_VERSION = "2.51"
RESEARCH_DATE = "2026-12-25"
# Parameter order of the official planner: a = attributes, the others = one tree each.
PARAMETERS = {"b": "Body", "r": "Reflexes", "i": "Intelligence", "t": "Technical Ability", "c": "Cool", "e": "Relic"}
DIGITS = "0123456789abcdefghijk"
# Added in 2.5; old links do not have these nodes.
NEW_IN_25 = {"Double Trouble", "Two Right Hands", "Triple Tequila", "Splash of Love", "Keep 'Em Comin'"}
FOUNDATION = {"Painkiller", "Dash", "All Things Cyber", "Renaissance Punk"}
WEIGHT_PARTIAL, WEIGHT_IDENTITY, WEIGHT_FOUNDATION, MIN_SCORE = 0.1, 0.6, 0.4, 0.3
OTHER_WEAPON_FACTOR = 0.5


def read(name):
    return json.loads((SOURCES / name).read_text(encoding="utf-8"))


ATTRIBUTE_NAMES = read("attributes.json")
PT = {a["en"]: a["pt"] for a in ATTRIBUTE_NAMES}


def read_perks():
    perks, tree = {}, None
    for row in (SOURCES / "perks.txt").read_text(encoding="utf-8").splitlines():
        if not row:
            continue
        if row.startswith("#"):
            tree = row[1:]
            continue
        attr, ranks, en, pt, req, weapons, effect = row.split("|")
        ranks, _, cost = ranks.partition(":")
        perks[en] = dict(en=en, pt=pt, tree=tree, attribute=int(attr), ranks=int(ranks), cost=int(cost or 1),
                             requires=[r for r in req.split(";") if r], weapons=weapons, effect=effect)
    for v in perks.values():
        for r in v["requires"]:
            if r not in perks:
                raise SystemExit(f"Pré-requisito inexistente: {v['en']} -> {r}")
    return perks


def points(v):
    return v["ranks"] * v["cost"]


def decode(link, V):
    """Official planner link -> (attributes, {perk: points}, rule errors)."""
    q = {k: x[0] for k, x in parse_qs(urlparse(link).query, keep_blank_values=True).items()}
    attrs = dict(zip(ATTRIBUTES, (DIGITS.index(c) for c in q["a"])))
    build, errors = {}, 0
    for letter, tree in PARAMETERS.items():
        nodes = [n for n, v in V.items() if v["tree"] == tree]
        orders = [nodes] if tree != "Cool" else [[n for n in nodes if n not in NEW_IN_25], nodes]
        best = None
        for order in orders:
            digits = q.get(letter, "")
            parsed = {n: int(d) for n, d in zip(order, digits) if d != "0"}
            e = 50 * (len(digits) > len(order))
            for n, p in parsed.items():
                e += p > points(V[n])
                e += sum(parsed.get(r, 0) < points(V[r]) for r in V[n]["requires"])
                e += tree != "Relic" and V[n]["attribute"] > attrs[tree]
            if best is None or e < best[0]:
                best = (e, parsed)
        errors += best[0]
        build.update(best[1])
    return attrs, build, errors


def consensus(V, builds, styles):
    complete = collections.defaultdict(lambda: collections.defaultdict(list))
    partial = collections.defaultdict(collections.Counter)
    n_partial, attrs = collections.Counter(), collections.defaultdict(list)
    for b in builds:
        if b["style"] not in styles:
            raise SystemExit(f"Estilo desconhecido: {b['style']}")
        if b["kind"] == "planner":
            a, parsed, errors = decode(b["link"], V)
            if errors:
                raise SystemExit(f"Build inválida ({errors} erros): {b['source']}\n{b['link']}")
            complete[b["style"]][b["source"]].append({n for n, p in parsed.items() if p >= points(V[n])})
        else:
            a = b["attributes"]
            missing = set(b["perks"]) - set(V)
            if missing:
                raise SystemExit(f"Vantagem inexistente em {b['source']}: {missing}")
            if b["kind"] == "complete":
                complete[b["style"]][b["source"]].append(set(b["perks"]))
            else:
                n_partial[b["style"]] += 1
                partial[b["style"]].update(b["perks"])
        if a:
            attrs[b["style"]].append(a)
    result = {}
    for e in styles:
        sources = complete[e]
        # Rounds because the sum of fractions varies in the last digit between Python versions and would change the ties.
        adoption = {n: round(sum(sum(n in s for s in ss) / len(ss) for ss in sources.values()) / len(sources), 9) for n in V}
        result[e] = dict(adoption=adoption, partial=partial[e], complete=len(sources), n_partial=n_partial[e],
                         median={a: statistics.median(x[a] for x in attrs[e]) for a in ATTRIBUTES},
                         sources=sorted({b["source"] for b in builds if b["style"] == e}))
    overall = {n: round(sum(r["adoption"][n] for r in result.values()) / len(result), 9) for n in V}
    for e, r in result.items():
        # A hybrid style adds part of another style's adoption.
        blend = styles[e].get("blend", {})
        base = {n: min(1, r["adoption"][n] + sum(p * result[o]["adoption"][n] for o, p in blend.items())) for n in V}
        r["score"] = {}
        for n, v in V.items():
            score = base[n] + WEIGHT_PARTIAL * min(3, r["partial"][n]) + WEIGHT_IDENTITY * max(0, base[n] - overall[n]) + WEIGHT_FOUNDATION * (n in FOUNDATION)
            if v["weapons"] and v["weapons"] not in styles[e]["classes"]:
                score *= OTHER_WEAPON_FACTOR
            r["score"][n] = round(score, 3)
    return result, overall


def perk_name(V, n):
    return f"{V[n]['pt']} ({n})" if V[n]["pt"] != n else n


def cyberware_name(n, i):
    label = n if i["pt"] == n else f"{i['pt']} ({n})"
    return label + ("†" if i.get("freeTranslation") else "") + ("*" if i["iconic"] else "")


lowercase_first = lambda t: t[0].lower() + t[1:]


def weapon_name(n, equip):
    pt = equip["weapons"][n]["pt"]
    return n if pt == n else f"{pt} ({n})"


def translate_hacks(queue, equip):
    for n in sorted(equip["hacks"], key=len, reverse=True):
        queue = queue.replace(n, equip["hacks"][n]["pt"])
    return queue


def table(header, rows):
    return "\n".join(["| " + " | ".join(header) + " |", "|" + "---|" * len(header)] + ["| " + " | ".join(str(c) for c in l) + " |" for l in rows])


WEAPON_CLASS_TEXT = {"": "todas", "ESC": "escopetas e metralhadoras", "CONT": "contundentes", "LAM": "lâminas", "ARSMG": "fuzis de assalto e submetralhadoras",
             "PREC": "pistolas, revólveres e fuzis de precisão", "PIST": "pistolas/revólveres", "ARR": "arremesso", "TECH": "tecnológicas", "SMART": "inteligentes"}


def style_section(k, e, r, V, equip, catalog):
    steps, free_points = distribute_attributes(e["milestones"], dict.fromkeys(ATTRIBUTES, 3), 66)
    a = dict.fromkeys(ATTRIBUTES, 3) | {d.attribute: d.to_value for d in steps}
    order = [v.name for v in order_perks(catalog, r["score"], a, 80)[0]]
    adopted = lambda n: f"{round(100 * r['adoption'][n])}%"
    core = sorted((n for n in V if r["score"][n] >= 1.1 and V[n]["tree"] != "Relic"), key=lambda n: -r["score"][n])[:18]
    disputed = sorted((n for n in V if 0.25 <= r["adoption"][n] <= 0.6 and V[n]["tree"] != "Relic"), key=lambda n: -r["adoption"][n])[:10]
    cap, cumulative, rows = 0, 0, []
    for c in e["cyberware"]:
        i = equip["cyberware"][c]
        cost = round(i["cost"] * 0.8) if i["slot"] in ("Esqueleto", "Pele") else i["cost"]
        cumulative += cost
        rows.append((cyberware_name(c, i), i["slot"], cost, cumulative, i["function"] or "—"))
    confidence = "alta" if r["complete"] >= 5 else "média" if r["complete"] >= 3 else "baixa"
    s = [f"### {e['name']} — `{k}`", "", f"{e['summary']}. Sistema operacional: {e['os']}. Dificuldade: {e['difficulty'].lower()}.",
         f"Evidência: {r['complete']} fontes com build completa e {r['n_partial']} parciais. Confiança {confidence}.", "",
         "**Atributos no nível 60:** " + ", ".join(f"{PT[x]} {a[x]}" for x in ATTRIBUTES) + (f"; {free_points} pontos livres" if free_points else "") + ".",
         "**Mediana das fontes:** " + ", ".join(f"{PT[x]} {r['median'][x]:g}" for x in ATTRIBUTES) + ".",
         "**Marcos, em ordem:** " + " → ".join(f"{PT[x]} {n}" for x, n in e["milestones"]) + ".", "",
         "**Núcleo (adoção nas builds completas):** " + "; ".join(f"{perk_name(V, n)} {adopted(n)}" for n in core) + ".", "",
         "**Ordem de referência com 80 pontos:** " + " → ".join(f"{V[n]['pt']} {V[n]['ranks']}/{V[n]['ranks']}" for n in order) + ".", "",
         "**Fontes divergem sobre:** " + ("; ".join(f"{V[n]['pt']} {adopted(n)}" for n in disputed) or "nada relevante") + ".", "",
         "**Relic, em ordem:** " + " → ".join(f"{perk_name(V, n)} [{points(V[n])}]" for n in e["relic"]) + ".", "",
         "**Cibernética por prioridade** (custo já com -20% em Esqueleto e Pele; * icônica):", "",
         table(["Item", "Espaço", "Custo", "Acumulado", "Função"], rows), "",
         "**Armas:** " + "; ".join(f"{weapon_name(w, equip)}: {lowercase_first(equip['weapons'][w]['kind'])}" if w in equip["weapons"] else w for w in e["weapons"]) + "."]
    if e["hacks"]:
        s.append("**Hacks:** " + " ".join(f"{h[0]}: {translate_hacks(h[1], equip)} ({h[2]})." for h in e["hacks"]))
    s += ["", f"**Ciclo de combate:** {e['cycle']}", f"**Ponto fraco:** {e['weakness']}", f"**Variações:** {e['variation']}", ""]
    return "\n".join(s)


def attach_acquisition(equip):
    """Joins acquisition_*.json (quests in en and pt-BR, manual, tutorial links) into weapons, cars and motorcycles.

    A missing file is skipped with a warning (its items get no "Como conseguir" block); an existing file must cover every item."""
    groups = {"acquisition_weapons.json": list(equip["weapons"].items()),
              "acquisition_vehicles.json": [(x["en"], x) for x in equip["cars"] + equip["motorcycles"]]}
    for file, items in groups.items():
        if not (SOURCES / file).exists():
            print(f"AVISO: {file} não existe; sem 'Como conseguir' para {len(items)} itens")
            continue
        acquisition = read(file)
        missing = [n for n, _ in items if n not in acquisition]
        if missing:
            raise SystemExit(f"Sem como obter em {file}: {missing}")
        for name, item in items:
            a = acquisition[name]
            if any(not q["en"] or not q["pt"] for q in a["quests"]) or not a["manual"] or not a["guides"]:
                raise SystemExit(f"Como obter incompleto: {name}")
            item["acquisition"] = a


def main():
    V, builds, styles = read_perks(), read("builds.json"), read("styles.json")
    images = read("images.json")
    equip, bib, glossary = read("equipment.json"), read("bibliography.json"), read("glossary.json")
    attach_acquisition(equip)
    urls = {f["url"] for f in bib["sources"]} | {v["url"] for v in bib["videos"]}
    missing_items = {b["source"] for b in builds} - urls
    if missing_items:
        raise SystemExit(f"Fontes de builds fora da bibliografia: {missing_items}")
    if [a["en"] for a in ATTRIBUTE_NAMES] != [*ATTRIBUTES, "Relic"]:
        raise SystemExit("attributes.json não bate com ATTRIBUTES")
    untranslated = [n for g in (equip["weapons"], equip["cyberware"], equip["hacks"]) for n, x in g.items() if not x["pt"]]
    untranslated += [n for n, x in V.items() if not x["pt"]] + [x["en"] for x in equip["cars"] + equip["motorcycles"] if not x["pt"]]
    if untranslated:
        raise SystemExit(f"Sem nome pt-BR: {untranslated}")
    for k, e in styles.items():
        for c in e["cyberware"]:
            if c not in equip["cyberware"]:
                raise SystemExit(f"Cibernética desconhecida em {k}: {c}")
    items = dict(perks=V, cyberware=equip["cyberware"], weapons=equip["weapons"], hacks=equip["hacks"], attributes=[*ATTRIBUTES, "Relic"],
                 vehicles=[x["en"] for x in equip["cars"] + equip["motorcycles"]])
    missing = [n for g, ns in items.items() for n in ns if n not in images[g]]
    if missing:
        raise SystemExit(f"Sem imagem em images.json: {missing}")
    R, overall = consensus(V, builds, styles)
    n_links = sum(b["kind"] == "planner" for b in builds)
    print(f"{len(V)} vantagens, {len(builds)} builds ({n_links} decodificadas sem erro de regra), {len(styles)} estilos, {len(urls)} URLs")
    if "--validate" in sys.argv:
        return

    data = dict(game=GAME_VERSION, research=RESEARCH_DATE, minScore=MIN_SCORE, attributes=ATTRIBUTE_NAMES, perks=list(V.values()),
                 styles={k: dict(e, score={n: x for n, x in R[k]["score"].items() if x >= MIN_SCORE},
                                  adoption={n: round(100 * x) for n, x in R[k]["adoption"].items() if x},
                                  complete=R[k]["complete"], partial=R[k]["n_partial"]) for k, e in styles.items()},
                 equipment=equip, glossary=glossary, bibliography=bib, images=images)
    CATALOG.parent.mkdir(parents=True, exist_ok=True)
    CATALOG.write_text(json.dumps(data, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    catalog = JsonCatalog(CATALOG).load()

    universal = sorted((n for n in V if overall[n] >= 0.7), key=lambda n: -overall[n])
    trees = []
    for t in [*ATTRIBUTES, "Relic"]:
        trees += [f"### {PT[t]}", "", table(["Atrib.", "Ranks", "Vantagem", "Requer (no último rank)", "Vale para", "Efeito"],
                    [(v["attribute"] or "—", f"{v['ranks']}" + (f" (custa {v['cost']})" if v["cost"] > 1 else ""), perk_name(V, v["en"]),
                      "; ".join(V[r]["pt"] for r in v["requires"]) or "—", WEAPON_CLASS_TEXT[v["weapons"]], v["effect"]) for v in V.values() if v["tree"] == t]), ""]
    base = (SOURCES / "base.template.md").read_text(encoding="utf-8")
    replacements = {
        "VERSION": GAME_VERSION, "DATE": RESEARCH_DATE, "N_PERKS": len(V), "N_BUILDS": len(builds), "N_LINKS": n_links, "N_URLS": len(urls),
        "UNIVERSAL": "; ".join(f"{perk_name(V, n)} {round(100 * overall[n])}%" for n in universal),
        "INDEX": "\n".join(f"- `{k}`: {e['name']} — {e['summary'].lower()}" for k, e in styles.items()),
        "STYLES": "\n".join(style_section(k, e, R[k], V, equip, catalog) for k, e in styles.items()),
        "TREES": "\n".join(trees),
        "CYBERWARE": table(["Espaço (quantidade)", "Itens e custo de capacidade"], [
            (f"{s} ({q})", "; ".join(f"{cyberware_name(n, i)} {i['cost']}" for n, i in equip["cyberware"].items() if i["slot"] == s)) for s, q in equip["slots"].items()]),
        "WEAPONS": table(["Arma", "Tipo", "Como obter", "Disponibilidade"], [(weapon_name(n, equip), x["kind"], x["obtain"], x["availability"]) for n, x in equip["weapons"].items()]),
        "GLOSSARY": "\n".join(f"- **{g}:** " + "; ".join(f"{en} = {pt}" for en, pt in t.items()) + "." for g, t in glossary.items()),
        "CARS": table(["Veículo", "Final (mph)", "Dirigibilidade relatada", "Obtenção"], [(c["en"], c["mph"], c["handling"], c["obtain"]) for c in equip["cars"]]),
        "MOTORCYCLES": table(["Moto", "Potência (cv)", "Preço", "Obtenção"], [(m["en"], m["hp"], m["price"] or "grátis", m["obtain"]) for m in equip["motorcycles"]]),
    }
    for k, x in replacements.items():
        base = base.replace("{{" + k + "}}", str(x))
    if "{{" in base:
        raise SystemExit("Marcador sem valor em base.template.md")
    (HERE / "base.md").write_text(base, encoding="utf-8")

    b = ["# Bibliografia", "", f"Gerada por `scripts/generate_knowledge.py` a partir de `sources/bibliography.json`. Pesquisa de {RESEARCH_DATE}, jogo na versão {GAME_VERSION}.", "",
         "Situação: **lida** = página aberta e dados extraídos; **trecho** = só o trecho devolvido pela busca; **indireta** = citada por outra fonte; "
         "**bloqueada** / **não aberta** = sem leitura, não sustenta nada na base; **rejeitada** = consultada e descartada.", ""]
    for t in dict.fromkeys(f["kind"] for f in bib["sources"]):
        b += [f"## {t}", "", table(["Fonte", "Situação", "Uso"], [(f"[{f['title']}]({f['url']})", f["status"], f["usage"]) for f in bib["sources"] if f["kind"] == t]), ""]
    b += ["## Vídeos (YouTube)", "", "Números lidos na data da pesquisa. O conteúdo em vídeo não foi assistido: usa-se o link do planejador na descrição ou só título e métricas.", "",
          table(["Vídeo", "Canal", "Data", "Visualizações", "Likes", "Uso"], [(f"[{v['title']}]({v['url']})", v["channel"], v["date"], f"{v['views']:,}".replace(",", "."),
                 f"{v['likes']:,}".replace(",", "."), v["status"]) for v in sorted(bib["videos"], key=lambda v: -v["views"])]), ""]
    (HERE / "bibliography.md").write_text("\n".join(b), encoding="utf-8")
    print("Gravados: base.md, bibliography.md,", CATALOG.relative_to(ROOT))


if __name__ == "__main__":
    main()
