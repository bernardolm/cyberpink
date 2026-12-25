#!/usr/bin/env python3
"""Gera todos os formatos do design system a partir de fonte/ (cópia dos arquivos do artefato no Claude).

    python3 design-system/gerar.py            tokens, HTML e Markdown
    python3 design-system/gerar.py --imagens  também PDF e PNG (usa o Chrome instalado)
"""
import base64, csv, html, io, json, re, shutil, struct, subprocess, sys, tempfile, zlib
from pathlib import Path

AQUI = Path(__file__).resolve().parent
FONTE = AQUI / "fonte"
T = json.loads((FONTE / "tokens.json").read_text("utf-8"))
AVISO = "Gerado por design-system/gerar.py. Edite fonte/tokens.json."
CORES = [(t["name"], t["value"]["noite"], t["usage"]) for t in T["color"]["tokens"]]
ESPACO = [(t["name"], t["value"], t["usage"]) for t in T["spacing"]["tokens"]]
RAIO = [(t["name"], t["value"], t["usage"]) for t in T["radius"]["tokens"]]
CORTE = [(t["name"], t["value"], t["usage"]) for t in T["corte"]["tokens"]]
FAMILIAS = T["type"]["families"]
ESTILOS = [(g["name"], g["family"], e) for g in T["type"]["groups"] for e in g["styles"]]
MEDIDAS = ESPACO + RAIO + CORTE
COMPONENTES = ["Abas", "Atributo", "Botao", "Capacidade", "Estilo", "Passo"]
camelo = lambda n: re.sub(r"-(\w)", lambda m: m[1].upper(), n)
px = lambda v: float(v.removesuffix("px"))
num = lambda v: f"{px(v):g}"
rgb = lambda h: tuple(int(h[i:i + 2], 16) for i in (1, 3, 5))
familia = lambda f: re.findall(r"'([^']+)'", FAMILIAS[f])[0]


# ---------- tokens ----------

def css():
    l = [f"/* {AVISO} */", ":root {", "  color-scheme: dark;"]
    l += [f"  --{n}: {v}; /* {u} */" for n, v, u in CORES]
    l += [f"  --{n}: {v};" for n, v in FAMILIAS.items()]
    for _, f, e in ESTILOS:
        l.append(f"  --tipo-{e['name']}: {e['fontWeight']} {e['fontSize']}/{e['lineHeight']} var(--{f});")
    l += [f"  --{n}: {v}; /* {u} */" for n, v, u in MEDIDAS]
    return "\n".join(l + ["}"]) + "\n"


def prefixado(p, mapa):
    l = [f"// {AVISO}"] + [f"{p}{n}: {v}; // {u}" for n, v, u in CORES] + [f"{p}{n}: {v};" for n, v in FAMILIAS.items()]
    l += [f"{p}{n}: {v}; // {u}" for n, v, u in MEDIDAS]
    if mapa:
        l += ["", "$cores: ("] + [f"  '{n}': ${n}," for n, _, _ in CORES] + [");"]
        for _, f, e in ESTILOS:
            l += ["", f"@mixin tipo-{e['name']} {{", f"  font: {e['fontWeight']} {e['fontSize']}/{e['lineHeight']} ${f};", "}"]
    else:
        for _, f, e in ESTILOS:
            l += ["", f".tipo-{e['name']}() {{", f"  font: {e['fontWeight']} {e['fontSize']}/{e['lineHeight']} @{f};", "}"]
    return "\n".join(l) + "\n"


def objeto():
    return {
        "cor": {camelo(n): v for n, v, _ in CORES},
        "familia": FAMILIAS,
        "tipo": {camelo(e["name"]): {"fontFamily": FAMILIAS[f], "fontSize": e["fontSize"], "lineHeight": float(e["lineHeight"]), "fontWeight": e["fontWeight"]} for _, f, e in ESTILOS},
        "espaco": {n: v for n, v, _ in ESPACO},
        "raio": {camelo(n): v for n, v, _ in RAIO},
        "corte": {camelo(n): v for n, v, _ in CORTE},
    }


def ts_tipo(v):
    if isinstance(v, dict):
        return "{ " + "; ".join(f"readonly {k}: {ts_tipo(x)}" for k, x in v.items()) + " }"
    return "number" if isinstance(v, (int, float)) else json.dumps(v, ensure_ascii=False)


def dtcg():
    dim = lambda v: {"value": int(px(v)), "unit": "px"}
    grupo = lambda itens: {"$type": "dimension", **{n: {"$value": dim(v), "$description": u} for n, v, u in itens}}
    cor = lambda h: {"colorSpace": "srgb", "components": [round(c / 255, 4) for c in rgb(h)], "hex": h}
    return {
        "$description": "Cyberpink, formato Design Tokens Community Group 2025.10",
        "cor": {"$type": "color", **{n: {"$value": cor(v), "$description": u} for n, v, u in CORES}},
        "familia": {"$type": "fontFamily", **{n: {"$value": [x.strip(" '") for x in v.split(",")]} for n, v in FAMILIAS.items()}},
        "tipo": {"$type": "typography", **{e["name"]: {"$value": {"fontFamily": f"{{familia.{f}}}", "fontSize": dim(e["fontSize"]), "fontWeight": e["fontWeight"], "letterSpacing": {"value": 0, "unit": "px"}, "lineHeight": float(e["lineHeight"])}} for _, f, e in ESTILOS}},
        "espaco": grupo(ESPACO), "raio": grupo(RAIO), "corte": grupo(CORTE),
    }


def tokens_studio():
    tk = lambda t, v, u="": {"value": v, "type": t, **({"description": u} if u else {})}
    return {"cyberpink": {
        "cor": {n: tk("color", v, u) for n, v, u in CORES},
        "tipo": {e["name"]: tk("typography", {"fontFamily": familia(f), "fontWeight": str(e["fontWeight"]), "fontSize": num(e["fontSize"]), "lineHeight": f"{float(e['lineHeight']) * 100:g}%"}) for _, f, e in ESTILOS},
        "espaco": {n: tk("spacing", num(v), u) for n, v, u in ESPACO},
        "raio": {n: tk("borderRadius", num(v), u) for n, v, u in RAIO},
        "corte": {n: tk("sizing", num(v), u) for n, v, u in CORTE},
    }, "$metadata": {"tokenSetOrder": ["cyberpink"]}, "$themes": []}


def tailwind():
    l = [f"/* {AVISO} Tailwind CSS 4: importe depois de tailwindcss. */", "@theme {"]
    l += [f"  --color-{n}: {v};" for n, v, _ in CORES] + [f"  --font-{n}: {v};" for n, v in FAMILIAS.items()]
    for _, _, e in ESTILOS:
        l += [f"  --text-{e['name']}: {e['fontSize']};", f"  --text-{e['name']}--line-height: {e['lineHeight']};", f"  --text-{e['name']}--font-weight: {e['fontWeight']};"]
    l += [f"  --spacing-{n}: {v};" for n, v, _ in ESPACO + CORTE] + [f"  --radius-{n}: {v};" for n, v, _ in RAIO]
    return "\n".join(l + ["}"]) + "\n"


def yaml(v, n=0):
    l = []
    for k, x in v.items():
        l += [" " * n + f"{k}:"] + yaml(x, n + 2) if isinstance(x, dict) else [" " * n + f"{k}: {json.dumps(x, ensure_ascii=False)}"]
    return l


def tabela_csv():
    s = io.StringIO()
    w = csv.writer(s, lineterminator="\n")
    w.writerow(["grupo", "nome", "valor", "uso"])
    for g, itens in (("cor", CORES), ("espaco", ESPACO), ("raio", RAIO), ("corte", CORTE)):
        w.writerows([g, *i] for i in itens)
    w.writerows(["tipo", e["name"], f"{familia(f)} {e['fontWeight']} {e['fontSize']}/{e['lineHeight']}", g] for g, f, e in ESTILOS)
    return s.getvalue()


def gpl():
    return "GIMP Palette\nName: Cyberpink\nColumns: 6\n#\n" + "".join("%3d %3d %3d\t%s\n" % (*rgb(v), n) for n, v, _ in CORES)


def ase():
    blocos = b""
    for n, v, _ in CORES:
        nome = (n + "\0").encode("utf-16-be")
        c = struct.pack(">H", len(n) + 1) + nome + b"RGB " + struct.pack(">3f", *(x / 255 for x in rgb(v))) + struct.pack(">H", 0)
        blocos += struct.pack(">HI", 1, len(c)) + c
    return b"ASEF" + struct.pack(">HHI", 1, 0, len(CORES)) + blocos


def android():
    n_ = lambda n: n.replace("-", "_")
    l = ['<?xml version="1.0" encoding="utf-8"?>', f"<!-- {AVISO} -->", "<resources>"]
    l += [f'  <color name="{n_(n)}">{v.upper()}</color>' for n, v, _ in CORES]
    l += [f'  <dimen name="{n_(n)}">{num(v)}dp</dimen>' for n, v, _ in MEDIDAS]
    l += [f'  <dimen name="tipo_{n_(e["name"])}">{num(e["fontSize"])}sp</dimen>' for _, _, e in ESTILOS]
    return "\n".join(l + ["</resources>"]) + "\n"


def swift():
    l = [f"// {AVISO}", "import SwiftUI", "", "enum Cyberpink {", "  enum Cor {"]
    l += [f"    static let {camelo(n)} = Color(.sRGB, red: {rgb(v)[0]} / 255, green: {rgb(v)[1]} / 255, blue: {rgb(v)[2]} / 255) // {u}" for n, v, u in CORES]
    l += ["  }", "  enum Medida {"] + [f"    static let {camelo(n)}: CGFloat = {num(v)}" for n, v, _ in MEDIDAS]
    l += ["  }", "  enum Tipo {"] + [f'    static let {camelo(e["name"])} = Font.custom("{familia(f)}", size: {num(e["fontSize"])}).weight(.{ {400: "regular", 700: "bold", 800: "heavy"}[e["fontWeight"]] })' for _, f, e in ESTILOS]
    return "\n".join(l + ["  }", "}"]) + "\n"


# ---------- documentação ----------

def markdown():
    linha = lambda *c: "| " + " | ".join(c) + " |"
    l = [(FONTE / "README.md").read_text("utf-8").rstrip(), "", "## Valores", "", "### Cores", "", linha("Nome", "Valor", "Uso"), "|---|---|---|"]
    l += [linha(f"`--{n}`", f"`{v}`", u) for n, v, u in CORES]
    l += ["", "### Tipografia", "", linha("Nome", "Família", "Peso", "Tamanho", "Entrelinha"), "|---|---|---|---|---|"]
    l += [linha(f"`{e['name']}`", familia(f), str(e["fontWeight"]), e["fontSize"], e["lineHeight"]) for _, f, e in ESTILOS]
    for t, itens in (("Espaçamento", ESPACO), ("Raio de canto", RAIO), ("Corte", CORTE)):
        l += ["", f"### {t}", "", linha("Nome", "Valor", "Uso"), "|---|---|---|"] + [linha(f"`--{n}`", v, u) for n, v, u in itens]
    l += ["", "## Prévias dos componentes"]
    for c in COMPONENTES:
        l += ["", f"### {c}", "", (FONTE / "components" / c / "README.md").read_text("utf-8").strip(), "", f"![{c}](imagens/{c.lower()}.png)"]
    return "\n".join(l) + "\n"


def em_linha(s):
    return re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", re.sub(r"`(.+?)`", r"<code>\1</code>", html.escape(s, quote=False)))


def md_html(txt):
    saida = []
    for b in re.split(r"\n\s*\n", txt.strip()):
        ls = b.split("\n")
        if ls[0].startswith("#"):
            n = len(ls[0]) - len(ls[0].lstrip("#"))
            saida.append(f"<h{n}>{em_linha(ls[0][n + 1:])}</h{n}>")
        elif ls[0].startswith("|"):
            cel = [[em_linha(c.strip()) for c in x.strip("|").split("|")] for x in ls if not re.match(r"^\|[-|]+\|$", x)]
            corpo = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in x) + "</tr>" for x in cel[1:])
            saida.append(f'<div class="quadro"><table><thead><tr>{"".join(f"<th>{c}</th>" for c in cel[0])}</tr></thead><tbody>{corpo}</tbody></table></div>')
        elif re.match(r"(\d+\.|-) ", ls[0]):
            tag = "ul" if ls[0].startswith("-") else "ol"
            itens = "".join("<li>" + em_linha(x.split(" ", 1)[1]) + "</li>" for x in ls)
            saida.append(f"<{tag}>{itens}</{tag}>")
        else:
            saida.append(f"<p>{em_linha(' '.join(ls))}</p>")
    return "\n".join(saida)


ICONE = {
    "busca": '<circle cx="7" cy="7" r="4.5"/><path d="m10.5 10.5 3 3"/>',
    "geral": '<path d="M8 3.5v10M1.8 3h4.7L8 4l1.5-1h4.7v9.5H9.5L8 13.5l-1.5-1H1.8zM4 6h2M4 8.5h2M10 6h2M10 8.5h2"/>',
    "cores": '<path d="M8 2.2c-3.5 0-6.2 2.300-6.2 5.400 0 2.9 2.400 5 5.2 5 1.300 0 1-1.2.8-2-.2-.9.4-1.5 1.300-1.5h2.2c1.7 0 2.9-1 2.9-2.300 0-2.7-2.7-4.600-6.2-4.600z"/><path d="M5 6.8h.01M7.8 5.2h.01M10.8 6.2h.01" stroke-width="1.8"/>',
    "tipo": '<path d="M1.5 7h5M4 7v6M6.5 3.5h8M10.5 3.5V13"/>',
    "espaco": '<path d="M3 2.5h10M3 13.5h10M1.8 5.5v5M14.2 5.5v5"/><rect x="5.5" y="5.7" width="5" height="4.600" rx="1"/>',
    "raio": '<path d="M2.5 13.5V9a6 6 0 0 1 6-6h5"/>',
    "sombra": '<rect x="2.5" y="2.5" width="8.5" height="8.5" rx="1.5"/><path d="M5 13.5h6.5a2 2 0 0 0 2-2V5"/>',
    "corte": '<circle cx="8" cy="8" r="6"/><path d="M8 2v12M8 2c-2 1.5-3 3.5-3 6s1 4.5 3 6"/>',
    "comp": '<path d="M8 1.8 13.5 5v6L8 14.2 2.5 11V5zM2.5 5 8 8.2 13.5 5M8 8.2v6"/>',
    "midia": '<rect x="2" y="2.5" width="12" height="11" rx="1.5"/><circle cx="10.5" cy="6" r="1"/><path d="m2.5 12 3.5-4 3 3"/>',
    "pasta": '<path d="M1.8 12.5v-9h4.5l1.5 1.8h6.400v7.2z"/>',
    "nota": '<path d="M3.5 2.5h9a1 1 0 0 1 1 1V9L9 13.5H3.5a1 1 0 0 1-1-1v-9a1 1 0 0 1 1-1zM13.5 9H10a1 1 0 0 0-1 1v3.5"/>',
    "mais": '<path d="M8 2v12M2 8h12"/>',
    "lixo": '<path d="M2.5 4.5h11M6 4.5v-2h4v2M4 4.5l.6 9h6.8l.6-9M6.8 7v4M9.2 7v4"/>',
    "subir": '<path d="M8 11V2.5M5 5.2l3-2.7 3 2.7M2 13.5h12"/>',
}
ico = lambda n: f'<svg viewBox="0 0 16 16" aria-hidden="true">{ICONE[n]}</svg>'
SECOES = [("geral", "geral", "Visão geral"), ("cores", "cores", "Cores"), ("tipografia", "tipo", "Tipografia"), ("espacamento", "espaco", "Espaçamento"),
          ("raio", "raio", "Raio de canto"), ("sombras", "sombra", "Sombras"), ("corte", "corte", "Corte"), ("componentes", "comp", "Componentes"), ("recursos", "midia", "Recursos")]
# Controles de edição do artefato: aparecem só no PDF, porque num arquivo estático não fazem nada.
acao = lambda i, t: f'<span class="acao edita">{ico(i)}{t}</span>'
EDITA_GRUPO = f'<span class="edita miudos">{ico("lixo")}{ico("mais")}</span>'
nota = lambda n, u: f'<details class="nota"><summary aria-label="Uso de {n}" title="{html.escape(u)}">{ico("nota")}</summary><p>{em_linha(u)}</p></details>'


def fonte_css():
    r = []
    for arq in sorted((AQUI / "fontes").glob("*.woff2")):
        base, peso = re.match(r"(.+)-latin-(\d+)-normal", arq.stem).groups()
        nome = {"saira": "Saira", "saira-condensed": "Saira Condensed", "inter": "Inter", "source-serif-4": "Source Serif 4"}[base]
        r.append(f"@font-face{{font-family:'{nome}';font-weight:{peso};font-display:swap;src:url(data:font/woff2;base64,{base64.b64encode(arq.read_bytes()).decode()}) format('woff2')}}")
    return "\n".join(r)


def previa(nome):
    s = (FONTE / "components" / nome / "preview.html").read_text("utf-8")
    s = re.sub(r"<!-- @dsCard.*?-->\s*|<link[^>]*>\s*", "", s).replace("body{", ":host{")
    c = re.sub(r"(?m)^html \{.*\}\n|@media \(prefers-reduced-motion.*\n?", "", (FONTE / "components/bundle.css").read_text("utf-8"))
    c = re.sub(r"(?m)^:root\{", ":host{", re.sub(r"(?m)^body \{", ":host { display: block;", c))
    cores = ":host{" + "".join(f"--{n}:{v};" for n, v, _ in CORES) + "}"
    return f'<div class="vista" data-c="{nome}"><template shadowrootmode="open"><style>{cores}\n{c}</style>{s}</template></div>'


def pagina():
    linha_cor = lambda n, v, u: f'<tr><th>{n}</th><td><button class="campo cor" data-v="{v}"><i style="background:{v}"></i>{v.upper()}</button></td><td>{nota(n, u)}</td></tr>'
    linha_px = lambda n, v, u: f'<tr><th>{n}</th><td><button class="campo px" data-v="{v}">{num(v)}<small>px</small></button></td><td>{nota(n, u)}</td></tr>'
    linha_livre = lambda n, v, u: f'<tr><th>{n}</th><td><button class="campo livre" data-v="{v}">{v}</button></td><td>{nota(n, u)}</td></tr>'
    tab = lambda c, corpo, cl="": f'<table class="lista {cl}"><thead><tr><th>Nome</th><td>{c}</td><td></td></tr></thead><tbody>{corpo}</tbody></table>'
    cartao = lambda i, t, corpo, botoes="": f'<section class="cartao" id="{i}"><header><h1>{t}</h1><div>{botoes}</div></header>{corpo}</section>'
    grupo = lambda t: f'<h2 class="grupo">{t}{EDITA_GRUPO}</h2>'
    prefixo = lambda p: [c for c in CORES if c[0] == p or c[0].startswith(p + "-")]
    soltas = [c for c in CORES if c not in prefixo("painel") + prefixo("tinta")]
    cores = "".join(grupo(t) + tab("Noite", "".join(linha_cor(*c) for c in cs)) for t, cs in (("Paleta", soltas), ("painel", prefixo("painel")), ("tinta", prefixo("tinta"))))
    tipos = ""
    for g in T["type"]["groups"]:
        corpo = "".join(f'<tr><th>{e["name"]}</th><td colspan="2"><p class="amostra" style="font:{e["fontWeight"]} {e["fontSize"]}/{e["lineHeight"]} {html.escape(FAMILIAS[g["family"]])}">The quick brown fox jumps over the lazy dog</p><span class="selo">{familia(g["family"])} · {num(e["fontSize"])}</span></td></tr>' for e in g["styles"])
        tipos += grupo(g["name"]) + tab("Prévia", corpo, "tipos")
    tipos += f'<h2 class="grupo">Arquivos de fonte<span class="edita envio">{ico("subir")}Enviar fonte</span></h2><p class="vazio">Nenhum arquivo de fonte ainda</p>'
    comps = "".join(f'<tr><th>{c}</th><td>{previa(c)}</td><td>{nota(c, (FONTE / "components" / c / "README.md").read_text("utf-8").strip())}</td></tr>' for c in COMPONENTES)
    arquivos = sorted(p for p in FONTE.rglob("*") if p.is_file())
    lista = "".join(f'<details class="arq"><summary>{ico("pasta")}<span>{p.relative_to(FONTE)}</span><small>{p.stat().st_size / 1024:.1f} KB</small></summary><pre>{html.escape(p.read_text("utf-8"))}</pre></details>' for p in arquivos)
    nav = "".join(f'<a href="#{i}">{ico(k)}{t}</a>' for i, k, t in SECOES)
    mais = acao("mais", "Adicionar")
    corpo = (f'<section class="cartao" id="geral"><div class="capa">{previa("Cover")}</div><div class="texto">{md_html((FONTE / "README.md").read_text("utf-8"))}</div></section>'
             + cartao("cores", "Cores", cores, mais) + cartao("tipografia", "Tipografia", tipos, mais + acao("subir", "Enviar fonte"))
             + cartao("espacamento", "Espaçamento", tab("Valor", "".join(linha_px(*x) for x in ESPACO), "larga"), mais)
             + cartao("raio", "Raio de canto", tab("Valor", "".join(linha_px(*x) for x in RAIO), "larga"), mais)
             + cartao("sombras", "Sombras", '<p class="vazio">Nenhuma sombra ainda.</p>', mais)
             + cartao("corte", "Corte", tab("Valor", "".join(linha_livre(*x) for x in CORTE), "larga"), mais)
             + cartao("componentes", "Componentes", tab("Prévia", comps, "comps"), '<span class="acao edita fraca">Noite</span>')
             + cartao("recursos", "Recursos", '<p class="vazio">Nenhum arquivo ainda.</p>', acao("mais", "Novo conjunto")))
    m = (AQUI / "pagina.modelo.html").read_text("utf-8")
    for k, v in {"AVISO": AVISO, "FONTES": fonte_css(), "BUSCA": ico("busca"), "PASTA": ico("pasta"), "N": str(len(arquivos)), "NAV": nav, "CORPO": corpo, "ARQUIVOS": lista}.items():
        m = m.replace("{{" + k + "}}", v)
    return m


# ---------- PDF e PNG ----------

def chrome():
    for c in ("google-chrome", "chromium", "chromium-browser", "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome", "/Applications/Chromium.app/Contents/MacOS/Chromium"):
        if shutil.which(c):
            return c
    sys.exit("Chrome não encontrado: PDF e PNG não foram gerados.")


def cortar(arq, linhas):
    """Mantém as primeiras linhas do PNG; os filtros só olham para a linha anterior."""
    b, i, partes = arq.read_bytes(), 8, []
    while i < len(b):
        n, tipo = struct.unpack(">I4s", b[i:i + 8])
        partes.append((tipo, b[i + 8:i + 8 + n]))
        i += n + 12
    larg, _, bits, cor, *resto = struct.unpack(">IIBBBBB", partes[0][1])
    passo = 1 + larg * {2: 3, 6: 4}[cor] * bits // 8
    dados = zlib.compress(zlib.decompress(b"".join(d for t, d in partes if t == b"IDAT"))[:passo * linhas], 9)
    bloco = lambda t, d: struct.pack(">I", len(d)) + t + d + struct.pack(">I", zlib.crc32(t + d))
    arq.write_bytes(b[:8] + bloco(b"IHDR", struct.pack(">IIBBBBB", larg, linhas, bits, cor, *resto)) + bloco(b"IDAT", dados) + bloco(b"IEND", b""))


def imagens():
    exe, pag = chrome(), (AQUI / "cyberpink.html").as_uri()

    def rodar(url, *a):
        with tempfile.TemporaryDirectory() as t:
            subprocess.run([exe, "--headless=new", "--disable-gpu", "--hide-scrollbars", f"--user-data-dir={t}", "--virtual-time-budget=4000", *a, url], check=True, capture_output=True, timeout=120)

    for tema in ("claro", "escuro"):
        rodar(f"{pag}?tema={tema}&copia", "--window-size=1200,900", "--no-pdf-header-footer", "--generate-pdf-document-outline", f"--print-to-pdf={AQUI / f'cyberpink-{tema}.pdf'}")
    for nome in ["Cover", *COMPONENTES]:
        alt = 300 if nome == "Cover" else int(re.search(r"height=(\d+)", (FONTE / "components" / nome / "preview.html").read_text("utf-8"))[1]) - 8
        larg = 960 if nome == "Cover" else 610
        arq = AQUI / "imagens" / (("capa" if nome == "Cover" else nome.lower()) + ".png")
        rodar(f"{pag}?tema=claro&so={nome}", f"--window-size={larg},700", "--force-device-scale-factor=2", f"--screenshot={arq}")
        cortar(arq, alt * 2)
    svg = re.search(r"<svg.*?</svg>", (FONTE / "components/Cover/preview.html").read_text("utf-8"), re.S)[0]
    for n, v, _ in CORES:
        svg = svg.replace(f"var(--{n})", v)
    for k, n in (("r", "rosa"), ("a", "acido"), ("p", "painel-alto"), ("c", "ciano")):
        svg = svg.replace(f'class="{k}"', f'fill="{dict((x[0], x[1]) for x in CORES)[n]}"')
    fundo = f'<rect width="960" height="300" fill="{CORES[0][1]}"/>'
    (AQUI / "imagens/capa-formas.svg").write_text(re.sub(r"(<svg[^>]*)>", r'\1 xmlns="http://www.w3.org/2000/svg">' + fundo, svg, count=1) + "\n", "utf-8")


def conferir_app():
    """O app tem cópia própria do estilo; falha se divergir da fonte."""
    app = AQUI.parent / "cyberpink/adaptadores/nicegui/estilo"
    val = dict(re.findall(r"--([\w-]+):\s*([^;]+);", (app / "tokens.css").read_text("utf-8")))
    erros = [f"--{n}: fonte {v}, app {val.get(n)}" for n, v, _ in CORES + ESPACO + CORTE if val.get(n) != v]
    limpo = lambda s: "\n".join(x for x in s.splitlines() if x.strip() and not x.startswith((":root{", "/*")))
    if limpo((app / "componentes.css").read_text("utf-8")) != limpo((FONTE / "components/bundle.css").read_text("utf-8")):
        erros.append("componentes.css difere de fonte/components/bundle.css")
    if erros:
        sys.exit("O estilo do app diverge do design system:\n  " + "\n  ".join(erros))


def main():
    conferir_app()
    js = json.dumps(objeto(), ensure_ascii=False, indent=2)
    grava = {
        "tokens/tokens.css": css(), "tokens/tokens.scss": prefixado("$", True), "tokens/tokens.less": prefixado("@", False), "tokens/tailwind.css": tailwind(),
        "tokens/tokens.js": f"// {AVISO}\nexport const tokens = {js};\nexport default tokens;\n",
        "tokens/tokens.d.ts": f"// {AVISO}\nexport declare const tokens: {ts_tipo(objeto())};\nexport default tokens;\n",
        "tokens/tokens.json": js + "\n", "tokens/dtcg.tokens.json": json.dumps(dtcg(), ensure_ascii=False, indent=2) + "\n",
        "tokens/tokens-studio.json": json.dumps(tokens_studio(), ensure_ascii=False, indent=2) + "\n",
        "tokens/tokens.yaml": f"# {AVISO}\n" + "\n".join(yaml(objeto())) + "\n", "tokens/tokens.csv": tabela_csv(),
        "tokens/paleta.gpl": gpl(), "tokens/android.xml": android(), "tokens/Cyberpink.swift": swift(),
        "cyberpink.md": markdown(), "cyberpink.html": pagina(),
    }
    for p, s in grava.items():
        (AQUI / p).parent.mkdir(exist_ok=True)
        (AQUI / p).write_text(s, "utf-8")
    (AQUI / "tokens/paleta.ase").write_bytes(ase())
    if "--imagens" in sys.argv:
        (AQUI / "imagens").mkdir(exist_ok=True)
        imagens()
    print("Design system gerado" + (" com PDF e PNG" if "--imagens" in sys.argv else ""))


if __name__ == "__main__":
    main()
