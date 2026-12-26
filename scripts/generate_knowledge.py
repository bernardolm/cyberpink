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
# Bonus for the perks that the research lists as the core of an archetype or weapon class ("perks_core").
WEIGHT_CORE = 0.4
# A weapon class perk with this score is part of the class core and sets its attribute milestones.
CLASS_CORE = 0.5


def read(name):
    return json.loads((SOURCES / name).read_text(encoding="utf-8"))


# Research fields merged as lists (ours first, research additions after, no repeats); "relic" puts the research order first.
MERGED_LISTS = ("weapon_classes", "cyberware", "weapons", "perks_core", "sources")
# Fields that stay as written in archetypes.json and weapon_classes.json.
KEPT = ("name",)


def merge(ours, research, equip):
    """Research enriches an archetype or weapon class without changing the shape the app expects."""
    merged = dict(ours)
    for k, x in research.items():
        if k in KEPT and k in ours:
            continue
        if k in MERGED_LISTS:
            merged[k] = list(dict.fromkeys([*ours.get(k, []), *x]))
        elif k == "relic":
            merged[k] = list(dict.fromkeys([*x, *ours.get(k, [])]))
        elif k == "hacks":
            known = {h[1] for h in ours.get(k, [])}
            merged[k] = [*ours.get(k, []), *(h for h in x if h[1] not in known)]
        elif k == "os" and isinstance(x, list):
            names = [equip["cyberware"].get(n, {}).get("pt", n) for n in x]
            options = ", ".join(names[:-1]) + f" ou {names[-1]}" if len(names) > 1 else names[0]
            merged["os"] = options
            merged["os_implants"] = x
        else:
            merged[k] = x
    return merged


def read_research(archetypes, classes, builds, bib, equip):
    """Joins the optional research_*.json files: archetype and weapon class fields are merged, builds, bibliography entries and tips are added."""
    tips = []
    for file in sorted(SOURCES.glob("research_builds_*.json")):
        data = read(file.name)
        builds += data["builds"] if isinstance(data, dict) else data
    for file in sorted(SOURCES.glob("research_bibliography_*.json")):
        data = read(file.name)
        data = {"sources": data} if isinstance(data, list) else data
        for group in ("sources", "videos"):
            known = {x["url"] for x in bib[group]}
            for x in data.get(group, []):
                if x["url"] not in known:
                    known.add(x["url"])
                    bib[group].append(x)
    for file in sorted(SOURCES.glob("research_*.json")):
        if file.name.startswith(("research_builds_", "research_bibliography_")):
            continue
        data = read(file.name)
        if "archetypes" not in data and "weapon_classes" not in data:
            data = {"archetypes": data}
        for target, extra in ((archetypes, data.get("archetypes", {})), (classes, data.get("weapon_classes", {}))):
            for k, fields in extra.items():
                target[k] = merge(target.get(k, {}), fields, equip)
        tips += [t for t in data.get("tips", []) if t not in tips]
    return tips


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
        perks[en]["classes"] = [c for c in weapons.split(";") if c]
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


def votes(V, builds):
    """Per build: the perks bought to the last rank and the attributes, if known."""
    for b in builds:
        if b["kind"] == "planner":
            a, parsed, errors = decode(b["link"], V)
            if errors:
                raise SystemExit(f"Build inválida ({errors} erros): {b['source']}\n{b['link']}")
            b["owned"], b["attrs"] = {n for n, p in parsed.items() if p >= points(V[n])}, a
        else:
            missing = set(b["perks"]) - set(V)
            if missing:
                raise SystemExit(f"Vantagem inexistente em {b['source']}: {missing}")
            b["owned"], b["attrs"] = set(b["perks"]), b["attributes"]


def adoption(V, builds):
    """Share of the complete builds that buy each perk; several builds from the same source are one vote."""
    complete, partial, n_partial, attrs = collections.defaultdict(list), collections.Counter(), 0, []
    for b in builds:
        if b["kind"] == "partial":
            n_partial += 1
            partial.update(b["owned"])
        else:
            complete[b["source"]].append(b["owned"])
        if b["attrs"]:
            attrs.append(b["attrs"])
    # Rounds because the sum of fractions varies in the last digit between Python versions and would change the ties.
    share = {n: round(sum(sum(n in s for s in ss) / len(ss) for ss in complete.values()) / len(complete), 9) if complete else 0 for n in V}
    return dict(adoption=share, partial=partial, complete=len(complete), n_partial=n_partial,
                median={a: statistics.median(x[a] for x in attrs) for a in ATTRIBUTES} if attrs else None, sources=sorted({b["source"] for b in builds}))


def consensus(V, builds, archetypes, classes):
    votes(V, builds)
    result = {k: adoption(V, [b for b in builds if b["archetype"] == k]) for k in archetypes}
    measured = [r for r in result.values() if r["complete"]]
    overall = {n: round(sum(r["adoption"][n] for r in measured) / len(measured), 9) for n in V}
    for k, r in result.items():
        # A hybrid or themed archetype adds part of another archetype's adoption.
        base = {n: min(1, r["adoption"][n] + sum(p * result[o]["adoption"][n] for o, p in archetypes[k].get("blend", {}).items())) for n in V}
        core = set(archetypes[k].get("perks_core", []))
        r["score"] = {n: round(base[n] + WEIGHT_PARTIAL * min(3, r["partial"][n]) + WEIGHT_IDENTITY * max(0, base[n] - overall[n])
                               + WEIGHT_FOUNDATION * (n in FOUNDATION) + WEIGHT_CORE * (n in core), 3) for n in V}
    by_class = {}
    for c in classes:
        r = by_class[c] = adoption(V, [b for b in builds if c in b["weapon_classes"]])
        own = [n for n in V if c in V[n]["classes"]]
        r["score"] = {n: round(r["adoption"][n] + WEIGHT_PARTIAL * min(3, r["partial"][n]) + WEIGHT_IDENTITY * max(0, r["adoption"][n] - overall[n]), 3) for n in own}
        # The research core of the class also counts, even for perks that are not weapon perks.
        for n in classes[c].get("perks_core", []):
            r["score"][n] = round(r["score"].get(n, 0) + WEIGHT_CORE, 3)
        core = [n for n in own if r["score"][n] >= CLASS_CORE] or sorted(own, key=lambda n: -r["score"][n])[:3]
        trees = [*ATTRIBUTES]
        r["milestones"] = sorted({(V[n]["tree"], V[n]["attribute"]) for n in core}, key=lambda x: (x[1], trees.index(x[0])))
    return result, by_class, overall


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


def class_text(v, classes):
    return " e ".join(classes[c]["name"].lower() for c in v["classes"]) or "todas"


def archetype_section(k, e, r, V, equip, catalog, classes):
    build = catalog.build(k, e["weapon_classes"][:1])
    steps, free_points = distribute_attributes(build.milestones, dict.fromkeys(ATTRIBUTES, 3), 66)
    a = dict.fromkeys(ATTRIBUTES, 3) | {d.attribute: d.to_value for d in steps}
    order = [v.name for v in order_perks(catalog, build.scores, a, 80)[0]]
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
    blend = "; ".join(f"{round(100 * p)}% de `{o}`" for o, p in e.get("blend", {}).items())
    first = classes[e["weapon_classes"][0]]["name"].lower()
    s = [f"### {e['name']} — `{k}`", "", f"{e['summary']}. Sistema operacional: {e['os']}. Dificuldade: {e['difficulty'].lower()}.",
         f"Evidência: {r['complete']} fontes com build completa e {r['n_partial']} parciais. Confiança {confidence}." + (f" Mistura: {blend}." if blend else ""), "",
         *([f"**Ranking nas fontes:** {e['tier']}."] if e.get("tier") else []),
         *(["**Prioridade de atributos:** " + " > ".join(PT[x] for x in e["attributes"]) + "."] if e.get("attributes") else []),
         "**Classes de arma sugeridas, da melhor para a pior:** " + ", ".join(f"{classes[c]['name']} (`{c}`)" for c in e["weapon_classes"]) + ".",
         f"**Atributos no nível 60 com {first}:** " + ", ".join(f"{PT[x]} {a[x]}" for x in ATTRIBUTES) + (f"; {free_points} pontos livres" if free_points else "") + ".",
         "**Mediana das fontes:** " + (", ".join(f"{PT[x]} {r['median'][x]:g}" for x in ATTRIBUTES) if r["median"] else "sem fonte com atributos") + ".",
         "**Marcos do arquétipo, em ordem:** " + " → ".join(f"{PT[x]} {n}" for x, n in e["milestones"]) + ".", "",
         "**Núcleo (nota do arquétipo; adoção nas builds completas):** " + "; ".join(f"{perk_name(V, n)} {adopted(n)}" for n in core) + ".", "",
         f"**Ordem de referência com 80 pontos, com {first}:** " + " → ".join(f"{V[n]['pt']} {V[n]['ranks']}/{V[n]['ranks']}" for n in order) + ".", "",
         "**Fontes divergem sobre:** " + ("; ".join(f"{V[n]['pt']} {adopted(n)}" for n in disputed) or "nada relevante") + ".", "",
         "**Relic, em ordem:** " + " → ".join(f"{perk_name(V, n)} [{points(V[n])}]" for n in e["relic"]) + ".", "",
         "**Cibernética por prioridade** (custo já com -20% em Esqueleto e Pele; * icônica):", "",
         table(["Item", "Espaço", "Custo", "Acumulado", "Função"], rows), "",
         "**Armas:** " + "; ".join(f"{weapon_name(w, equip)}: {lowercase_first(equip['weapons'][w]['kind'])}" if w in equip["weapons"] else w for w in e["weapons"]) + "."]
    if e["hacks"]:
        s.append("**Hacks:** " + " ".join(f"{h[0]}: {translate_hacks(h[1], equip)} ({h[2]})." for h in e["hacks"]))
    s += ["", f"**Ciclo de combate:** {e['cycle']}", f"**Ponto fraco:** {e['weakness']}", f"**Variações:** {e['variation']}", ""]
    return "\n".join(s)


def class_section(k, c, r, V, equip):
    core = sorted((n for n, x in r["score"].items() if x >= CLASS_CORE), key=lambda n: -r["score"][n])
    weapons = [n for n, w in equip["weapons"].items() if k in w["classes"]]
    return "\n".join([f"### {c['name']} — `{k}`", "", f"{c['summary']}. Evidência: {r['complete']} fontes com build completa e {r['n_partial']} parciais que usam a classe.", "",
                      "**Marcos da classe:** " + " → ".join(f"{PT[x]} {n}" for x, n in r["milestones"]) + ".",
                      "**Núcleo (adoção nas builds da classe):** " + ("; ".join(f"{perk_name(V, n)} {round(100 * r['adoption'][n])}%" for n in core) or "nenhuma vantagem própria acima do corte") + ".",
                      "**Cibernética de sinergia:** " + ", ".join(cyberware_name(n, equip["cyberware"][n]) for n in c["cyberware"]) + ".",
                      "**Armas icônicas da classe:** " + "; ".join(weapon_name(n, equip) for n in weapons) + ".", ""])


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


def validate(V, builds, archetypes, classes, equip):
    for n, v in V.items():
        if set(v["classes"]) - set(classes):
            raise SystemExit(f"Classe de arma desconhecida na vantagem {n}: {v['weapons']}")
    for n, w in equip["weapons"].items():
        if not w.get("classes") or set(w["classes"]) - set(classes):
            raise SystemExit(f"Classe de arma ausente ou desconhecida na arma {n}: {w.get('classes')}")
    for k, e in [*archetypes.items(), *classes.items()]:
        unknown = set(e.get("perks_core", [])) - set(V)
        if unknown:
            raise SystemExit(f"Vantagem desconhecida no núcleo de {k}: {unknown}")
        if not isinstance(e.get("os", ""), str):
            raise SystemExit(f"Sistema operacional de {k} precisa ser texto")
    for k, c in classes.items():
        for x in c["cyberware"]:
            if x not in equip["cyberware"]:
                raise SystemExit(f"Cibernética desconhecida na classe {k}: {x}")
        for w in c.get("weapons", []):
            if k not in equip["weapons"].get(w, {}).get("classes", []):
                raise SystemExit(f"Arma fora da classe {k}: {w}")
    for k, e in archetypes.items():
        if e["group"] not in ("main", "theme") or not e["weapon_classes"] or set(e["weapon_classes"]) - set(classes):
            raise SystemExit(f"Grupo ou classes de arma inválidos em {k}")
        if set(e.get("blend", {})) - set(archetypes):
            raise SystemExit(f"Mistura com arquétipo desconhecido em {k}: {e['blend']}")
        for x in [*e["cyberware"], *e.get("os_implants", [])]:
            if x not in equip["cyberware"]:
                raise SystemExit(f"Cibernética desconhecida em {k}: {x}")
        if e.get("attributes") and sorted(e["attributes"]) != sorted(ATTRIBUTES):
            raise SystemExit(f"Prioridade de atributos inválida em {k}: {e['attributes']}")
        for x in e["relic"]:
            if V.get(x, {}).get("tree") != "Relic":
                raise SystemExit(f"Relic desconhecido em {k}: {x}")
    for b in builds:
        if b["archetype"] not in archetypes or set(b["weapon_classes"]) - set(classes):
            raise SystemExit(f"Arquétipo ou classe de arma desconhecidos em {b['source']}: {b['archetype']} {b['weapon_classes']}")


def main():
    V, builds, archetypes, classes = read_perks(), read("builds.json"), read("archetypes.json"), read("weapon_classes.json")
    images = read("images.json")
    equip, bib, glossary = read("equipment.json"), read("bibliography.json"), read("glossary.json")
    tips = read_research(archetypes, classes, builds, bib, equip)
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
    validate(V, builds, archetypes, classes, equip)
    items = dict(perks=V, cyberware=equip["cyberware"], weapons=equip["weapons"], hacks=equip["hacks"], attributes=[*ATTRIBUTES, "Relic"],
                 vehicles=[x["en"] for x in equip["cars"] + equip["motorcycles"]])
    missing = [n for g, ns in items.items() for n in ns if n not in images[g]]
    if missing:
        raise SystemExit(f"Sem imagem em images.json: {missing}")
    R, C, overall = consensus(V, builds, archetypes, classes)
    n_links = sum(b["kind"] == "planner" for b in builds)
    print(f"{len(V)} vantagens, {len(builds)} builds ({n_links} decodificadas sem erro de regra), {len(archetypes)} arquétipos, {len(classes)} classes de arma, {len(urls)} URLs")
    if "--validate" in sys.argv:
        return

    perks = [{k: x for k, x in v.items() if k != "classes"} for v in V.values()]
    data = dict(game=GAME_VERSION, research=RESEARCH_DATE, minScore=MIN_SCORE, attributes=ATTRIBUTE_NAMES, perks=perks,
                 archetypes={k: dict(e, score={n: x for n, x in R[k]["score"].items() if x >= MIN_SCORE},
                                      adoption={n: round(100 * x) for n, x in R[k]["adoption"].items() if x},
                                      complete=R[k]["complete"], partial=R[k]["n_partial"]) for k, e in archetypes.items()},
                 weaponClasses={k: dict(c, score={n: x for n, x in C[k]["score"].items() if x}, milestones=C[k]["milestones"],
                                        adoption={n: round(100 * C[k]["adoption"][n]) for n in C[k]["score"] if C[k]["adoption"][n]},
                                        complete=C[k]["complete"], partial=C[k]["n_partial"]) for k, c in classes.items()},
                 equipment=equip, glossary=glossary, bibliography=bib, images=images, tips=tips)
    CATALOG.parent.mkdir(parents=True, exist_ok=True)
    CATALOG.write_text(json.dumps(data, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    catalog = JsonCatalog(CATALOG).load()

    universal = sorted((n for n in V if overall[n] >= 0.7), key=lambda n: -overall[n])
    trees = []
    for t in [*ATTRIBUTES, "Relic"]:
        trees += [f"### {PT[t]}", "", table(["Atrib.", "Ranks", "Vantagem", "Requer (no último rank)", "Vale para", "Efeito"],
                    [(v["attribute"] or "—", f"{v['ranks']}" + (f" (custa {v['cost']})" if v["cost"] > 1 else ""), perk_name(V, v["en"]),
                      "; ".join(V[r]["pt"] for r in v["requires"]) or "—", class_text(v, classes), v["effect"]) for v in V.values() if v["tree"] == t]), ""]
    base = (SOURCES / "base.template.md").read_text(encoding="utf-8")
    replacements = {
        "VERSION": GAME_VERSION, "DATE": RESEARCH_DATE, "N_PERKS": len(V), "N_BUILDS": len(builds), "N_LINKS": n_links, "N_URLS": len(urls),
        "UNIVERSAL": "; ".join(f"{perk_name(V, n)} {round(100 * overall[n])}%" for n in universal),
        "INDEX": "\n".join(f"- `{k}`: {e['name']} — {lowercase_first(e['summary'])}" + (" (temático)" if e["group"] == "theme" else "") for k, e in archetypes.items()),
        "ARCHETYPES": "\n".join(archetype_section(k, e, R[k], V, equip, catalog, classes) for k, e in archetypes.items()),
        "CLASS_INDEX": "\n".join(f"- `{k}`: {c['name']} — {lowercase_first(c['summary'])}" for k, c in classes.items()),
        "CLASSES": "\n".join(class_section(k, c, C[k], V, equip) for k, c in classes.items()),
        "TREES": "\n".join(trees),
        "CYBERWARE": table(["Espaço (quantidade)", "Itens e custo de capacidade"], [
            (f"{s} ({q})", "; ".join(f"{cyberware_name(n, i)} {i['cost']}" for n, i in equip["cyberware"].items() if i["slot"] == s)) for s, q in equip["slots"].items()]),
        "WEAPONS": table(["Arma", "Tipo", "Como obter", "Disponibilidade"], [(weapon_name(n, equip), x["kind"], x["obtain"], x["availability"]) for n, x in equip["weapons"].items()]),
        "TIPS": "\n".join(f"- {t}" for t in tips) or "- Sem dicas da pesquisa nesta versão.",
        "GLOSSARY": "\n".join(f"- **{g}:** " + "; ".join(f"{en} = {pt}" for en, pt in t.items()) + "." for g, t in glossary.items()),
        "CARS": table(["Veículo", "Final (mph)", "Dirigibilidade relatada", "Obtenção"], [(c["en"], c["mph"] or "—", c["handling"] or "—", c["obtain"]) for c in equip["cars"]]),
        "MOTORCYCLES": table(["Moto", "Potência (cv)", "Preço", "Obtenção"], [(m["en"], m["hp"] or "—", m["price"] or "grátis", m["obtain"]) for m in equip["motorcycles"]]),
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
