#!/usr/bin/env python3
"""Generates every design system format from source/ (copy of the artifact files in Claude).

    python3 scripts/generate_design_system.py           tokens, HTML and Markdown
    python3 scripts/generate_design_system.py --images  also PDF and PNG (uses the installed Chrome)
"""
import base64, csv, html, io, json, re, shutil, struct, subprocess, sys, tempfile, zlib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
HERE = ROOT / "docs" / "design-system"
SOURCE = HERE / "source"
T = json.loads((SOURCE / "tokens.json").read_text("utf-8"))
NOTICE = "Gerado por scripts/generate_design_system.py. Edite source/tokens.json."
COLORS = [(t["name"], t["value"]["night"], t["usage"]) for t in T["color"]["tokens"]]
SPACING = [(t["name"], t["value"], t["usage"]) for t in T["spacing"]["tokens"]]
RADIUS = [(t["name"], t["value"], t["usage"]) for t in T["radius"]["tokens"]]
CUT = [(t["name"], t["value"], t["usage"]) for t in T["cut"]["tokens"]]
FAMILIES = T["type"]["families"]
STYLES = [(g["name"], g["family"], e) for g in T["type"]["groups"] for e in g["styles"]]
MEASURES = SPACING + RADIUS + CUT
COMPONENTS = ["Tabs", "Attribute", "Button", "Capacity", "Archetype", "Step"]
camel = lambda n: re.sub(r"-(\w)", lambda m: m[1].upper(), n)
px = lambda v: float(v.removesuffix("px"))
num = lambda v: f"{px(v):g}"
rgb = lambda h: tuple(int(h[i:i + 2], 16) for i in (1, 3, 5))
family_name = lambda f: re.findall(r"'([^']+)'", FAMILIES[f])[0]


# ---------- tokens ----------

def css_tokens():
    l = [f"/* {NOTICE} */", ":root {", "  color-scheme: dark;"]
    l += [f"  --{n}: {v}; /* {u} */" for n, v, u in COLORS]
    l += [f"  --{n}: {v};" for n, v in FAMILIES.items()]
    for _, f, e in STYLES:
        l.append(f"  --type-{e['name']}: {e['fontWeight']} {e['fontSize']}/{e['lineHeight']} var(--{f});")
    l += [f"  --{n}: {v}; /* {u} */" for n, v, u in MEASURES]
    return "\n".join(l + ["}"]) + "\n"


def prefixed(p, is_map):
    l = [f"// {NOTICE}"] + [f"{p}{n}: {v}; // {u}" for n, v, u in COLORS] + [f"{p}{n}: {v};" for n, v in FAMILIES.items()]
    l += [f"{p}{n}: {v}; // {u}" for n, v, u in MEASURES]
    if is_map:
        l += ["", "$colors: ("] + [f"  '{n}': ${n}," for n, _, _ in COLORS] + [");"]
        for _, f, e in STYLES:
            l += ["", f"@mixin type-{e['name']} {{", f"  font: {e['fontWeight']} {e['fontSize']}/{e['lineHeight']} ${f};", "}"]
    else:
        for _, f, e in STYLES:
            l += ["", f".type-{e['name']}() {{", f"  font: {e['fontWeight']} {e['fontSize']}/{e['lineHeight']} @{f};", "}"]
    return "\n".join(l) + "\n"


def as_object():
    return {
        "color": {camel(n): v for n, v, _ in COLORS},
        "family": FAMILIES,
        "type": {camel(e["name"]): {"fontFamily": FAMILIES[f], "fontSize": e["fontSize"], "lineHeight": float(e["lineHeight"]), "fontWeight": e["fontWeight"]} for _, f, e in STYLES},
        "spacing": {n: v for n, v, _ in SPACING},
        "radius": {camel(n): v for n, v, _ in RADIUS},
        "cut": {camel(n): v for n, v, _ in CUT},
    }


def ts_type(v):
    if isinstance(v, dict):
        return "{ " + "; ".join(f"readonly {k}: {ts_type(x)}" for k, x in v.items()) + " }"
    return "number" if isinstance(v, (int, float)) else json.dumps(v, ensure_ascii=False)


def dtcg():
    dim = lambda v: {"value": int(px(v)), "unit": "px"}
    group = lambda items: {"$type": "dimension", **{n: {"$value": dim(v), "$description": u} for n, v, u in items}}
    color = lambda h: {"colorSpace": "srgb", "components": [round(c / 255, 4) for c in rgb(h)], "hex": h}
    return {
        "$description": "Cyberpink, formato Design Tokens Community Group 2025.10",
        "color": {"$type": "color", **{n: {"$value": color(v), "$description": u} for n, v, u in COLORS}},
        "family": {"$type": "fontFamily", **{n: {"$value": [x.strip(" '") for x in v.split(",")]} for n, v in FAMILIES.items()}},
        "type": {"$type": "typography", **{e["name"]: {"$value": {"fontFamily": f"{{family.{f}}}", "fontSize": dim(e["fontSize"]), "fontWeight": e["fontWeight"], "letterSpacing": {"value": 0, "unit": "px"}, "lineHeight": float(e["lineHeight"])}} for _, f, e in STYLES}},
        "spacing": group(SPACING), "radius": group(RADIUS), "cut": group(CUT),
    }


def tokens_studio():
    tk = lambda t, v, u="": {"value": v, "type": t, **({"description": u} if u else {})}
    return {"cyberpink": {
        "color": {n: tk("color", v, u) for n, v, u in COLORS},
        "type": {e["name"]: tk("typography", {"fontFamily": family_name(f), "fontWeight": str(e["fontWeight"]), "fontSize": num(e["fontSize"]), "lineHeight": f"{float(e['lineHeight']) * 100:g}%"}) for _, f, e in STYLES},
        "spacing": {n: tk("spacing", num(v), u) for n, v, u in SPACING},
        "radius": {n: tk("borderRadius", num(v), u) for n, v, u in RADIUS},
        "cut": {n: tk("sizing", num(v), u) for n, v, u in CUT},
    }, "$metadata": {"tokenSetOrder": ["cyberpink"]}, "$themes": []}


def tailwind():
    l = [f"/* {NOTICE} Tailwind CSS 4: importe depois de tailwindcss. */", "@theme {"]
    l += [f"  --color-{n}: {v};" for n, v, _ in COLORS] + [f"  --font-{n}: {v};" for n, v in FAMILIES.items()]
    for _, _, e in STYLES:
        l += [f"  --text-{e['name']}: {e['fontSize']};", f"  --text-{e['name']}--line-height: {e['lineHeight']};", f"  --text-{e['name']}--font-weight: {e['fontWeight']};"]
    l += [f"  --spacing-{n}: {v};" for n, v, _ in SPACING + CUT] + [f"  --radius-{n}: {v};" for n, v, _ in RADIUS]
    return "\n".join(l + ["}"]) + "\n"


def yaml(v, n=0):
    l = []
    for k, x in v.items():
        l += [" " * n + f"{k}:"] + yaml(x, n + 2) if isinstance(x, dict) else [" " * n + f"{k}: {json.dumps(x, ensure_ascii=False)}"]
    return l


def csv_table():
    s = io.StringIO()
    w = csv.writer(s, lineterminator="\n")
    w.writerow(["group", "name", "value", "usage"])
    for g, items in (("color", COLORS), ("spacing", SPACING), ("radius", RADIUS), ("cut", CUT)):
        w.writerows([g, *i] for i in items)
    w.writerows(["type", e["name"], f"{family_name(f)} {e['fontWeight']} {e['fontSize']}/{e['lineHeight']}", g] for g, f, e in STYLES)
    return s.getvalue()


def gpl():
    return "GIMP Palette\nName: Cyberpink\nColumns: 6\n#\n" + "".join("%3d %3d %3d\t%s\n" % (*rgb(v), n) for n, v, _ in COLORS)


def ase():
    blocks = b""
    for n, v, _ in COLORS:
        name = (n + "\0").encode("utf-16-be")
        c = struct.pack(">H", len(n) + 1) + name + b"RGB " + struct.pack(">3f", *(x / 255 for x in rgb(v))) + struct.pack(">H", 0)
        blocks += struct.pack(">HI", 1, len(c)) + c
    return b"ASEF" + struct.pack(">HHI", 1, 0, len(COLORS)) + blocks


def android():
    to_name = lambda n: n.replace("-", "_")
    l = ['<?xml version="1.0" encoding="utf-8"?>', f"<!-- {NOTICE} -->", "<resources>"]
    l += [f'  <color name="{to_name(n)}">{v.upper()}</color>' for n, v, _ in COLORS]
    l += [f'  <dimen name="{to_name(n)}">{num(v)}dp</dimen>' for n, v, _ in MEASURES]
    l += [f'  <dimen name="type_{to_name(e["name"])}">{num(e["fontSize"])}sp</dimen>' for _, _, e in STYLES]
    return "\n".join(l + ["</resources>"]) + "\n"


def swift():
    l = [f"// {NOTICE}", "import SwiftUI", "", "enum Cyberpink {", "  enum Colors {"]
    l += [f"    static let {camel(n)} = Color(.sRGB, red: {rgb(v)[0]} / 255, green: {rgb(v)[1]} / 255, blue: {rgb(v)[2]} / 255) // {u}" for n, v, u in COLORS]
    l += ["  }", "  enum Measures {"] + [f"    static let {camel(n)}: CGFloat = {num(v)}" for n, v, _ in MEASURES]
    l += ["  }", "  enum Typography {"] + [f'    static let {camel(e["name"])} = Font.custom("{family_name(f)}", size: {num(e["fontSize"])}).weight(.{ {400: "regular", 700: "bold", 800: "heavy"}[e["fontWeight"]] })' for _, f, e in STYLES]
    return "\n".join(l + ["  }", "}"]) + "\n"


# ---------- documentation ----------

def markdown():
    row = lambda *c: "| " + " | ".join(c) + " |"
    l = [(SOURCE / "README.md").read_text("utf-8").rstrip(), "", "## Valores", "", "### Cores", "", row("Nome", "Valor", "Uso"), "|---|---|---|"]
    l += [row(f"`--{n}`", f"`{v}`", u) for n, v, u in COLORS]
    l += ["", "### Tipografia", "", row("Nome", "Família", "Peso", "Tamanho", "Entrelinha"), "|---|---|---|---|---|"]
    l += [row(f"`{e['name']}`", family_name(f), str(e["fontWeight"]), e["fontSize"], e["lineHeight"]) for _, f, e in STYLES]
    for t, items in (("Espaçamento", SPACING), ("Raio de canto", RADIUS), ("Corte", CUT)):
        l += ["", f"### {t}", "", row("Nome", "Valor", "Uso"), "|---|---|---|"] + [row(f"`--{n}`", v, u) for n, v, u in items]
    l += ["", "## Prévias dos componentes"]
    for c in COMPONENTS:
        l += ["", f"### {c}", "", (SOURCE / "components" / c / "README.md").read_text("utf-8").strip(), "", f"![{c}](images/{c.lower()}.png)"]
    return "\n".join(l) + "\n"


def inline(s):
    return re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", re.sub(r"`(.+?)`", r"<code>\1</code>", html.escape(s, quote=False)))


def md_html(txt):
    out = []
    for b in re.split(r"\n\s*\n", txt.strip()):
        ls = b.split("\n")
        if ls[0].startswith("#"):
            n = len(ls[0]) - len(ls[0].lstrip("#"))
            out.append(f"<h{n}>{inline(ls[0][n + 1:])}</h{n}>")
        elif ls[0].startswith("|"):
            cells = [[inline(c.strip()) for c in x.strip("|").split("|")] for x in ls if not re.match(r"^\|[-|]+\|$", x)]
            body = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in x) + "</tr>" for x in cells[1:])
            out.append(f'<div class="frame"><table><thead><tr>{"".join(f"<th>{c}</th>" for c in cells[0])}</tr></thead><tbody>{body}</tbody></table></div>')
        elif re.match(r"(\d+\.|-) ", ls[0]):
            tag = "ul" if ls[0].startswith("-") else "ol"
            items = "".join("<li>" + inline(x.split(" ", 1)[1]) + "</li>" for x in ls)
            out.append(f"<{tag}>{items}</{tag}>")
        else:
            out.append(f"<p>{inline(' '.join(ls))}</p>")
    return "\n".join(out)


ICONS = {
    "search": '<circle cx="7" cy="7" r="4.5"/><path d="m10.5 10.5 3 3"/>',
    "overview": '<path d="M8 3.5v10M1.8 3h4.7L8 4l1.5-1h4.7v9.5H9.5L8 13.5l-1.5-1H1.8zM4 6h2M4 8.5h2M10 6h2M10 8.5h2"/>',
    "colors": '<path d="M8 2.2c-3.5 0-6.2 2.300-6.2 5.400 0 2.9 2.400 5 5.2 5 1.300 0 1-1.2.8-2-.2-.9.4-1.5 1.300-1.5h2.2c1.7 0 2.9-1 2.9-2.300 0-2.7-2.7-4.600-6.2-4.600z"/><path d="M5 6.8h.01M7.8 5.2h.01M10.8 6.2h.01" stroke-width="1.8"/>',
    "type": '<path d="M1.5 7h5M4 7v6M6.5 3.5h8M10.5 3.5V13"/>',
    "spacing": '<path d="M3 2.5h10M3 13.5h10M1.8 5.5v5M14.2 5.5v5"/><rect x="5.5" y="5.7" width="5" height="4.600" rx="1"/>',
    "radius": '<path d="M2.5 13.5V9a6 6 0 0 1 6-6h5"/>',
    "shadow": '<rect x="2.5" y="2.5" width="8.5" height="8.5" rx="1.5"/><path d="M5 13.5h6.5a2 2 0 0 0 2-2V5"/>',
    "cut": '<circle cx="8" cy="8" r="6"/><path d="M8 2v12M8 2c-2 1.5-3 3.5-3 6s1 4.5 3 6"/>',
    "components": '<path d="M8 1.8 13.5 5v6L8 14.2 2.5 11V5zM2.5 5 8 8.2 13.5 5M8 8.2v6"/>',
    "media": '<rect x="2" y="2.5" width="12" height="11" rx="1.5"/><circle cx="10.5" cy="6" r="1"/><path d="m2.5 12 3.5-4 3 3"/>',
    "folder": '<path d="M1.8 12.5v-9h4.5l1.5 1.8h6.400v7.2z"/>',
    "note": '<path d="M3.5 2.5h9a1 1 0 0 1 1 1V9L9 13.5H3.5a1 1 0 0 1-1-1v-9a1 1 0 0 1 1-1zM13.5 9H10a1 1 0 0 0-1 1v3.5"/>',
    "plus": '<path d="M8 2v12M2 8h12"/>',
    "trash": '<path d="M2.5 4.5h11M6 4.5v-2h4v2M4 4.5l.6 9h6.8l.6-9M6.8 7v4M9.2 7v4"/>',
    "upload": '<path d="M8 11V2.5M5 5.2l3-2.7 3 2.7M2 13.5h12"/>',
}
icon = lambda n: f'<svg viewBox="0 0 16 16" aria-hidden="true">{ICONS[n]}</svg>'
SECTIONS = [("overview", "overview", "Visão geral"), ("colors", "colors", "Cores"), ("typography", "type", "Tipografia"), ("spacing", "spacing", "Espaçamento"),
            ("radius", "radius", "Raio de canto"), ("shadows", "shadow", "Sombras"), ("cut", "cut", "Corte"), ("components", "components", "Componentes"), ("resources", "media", "Recursos")]
# Artifact editing controls: shown only in the PDF, because in a static file they do nothing.
action = lambda i, t: f'<span class="action edit">{icon(i)}{t}</span>'
EDIT_GROUP = f'<span class="edit tiny">{icon("trash")}{icon("plus")}</span>'
note = lambda n, u: f'<details class="note"><summary aria-label="Uso de {n}" title="{html.escape(u)}">{icon("note")}</summary><p>{inline(u)}</p></details>'


def font_css():
    r = []
    for f in sorted((HERE / "fonts").glob("*.woff2")):
        base, weight = re.match(r"(.+)-latin-(\d+)-normal", f.stem).groups()
        name = {"saira": "Saira", "saira-condensed": "Saira Condensed", "inter": "Inter", "source-serif-4": "Source Serif 4"}[base]
        r.append(f"@font-face{{font-family:'{name}';font-weight:{weight};font-display:swap;src:url(data:font/woff2;base64,{base64.b64encode(f.read_bytes()).decode()}) format('woff2')}}")
    return "\n".join(r)


def preview(name):
    s = (SOURCE / "components" / name / "preview.html").read_text("utf-8")
    s = re.sub(r"<!-- @dsCard.*?-->\s*|<link[^>]*>\s*", "", s).replace("body{", ":host{")
    c = re.sub(r"(?m)^html \{.*\}\n|@media \(prefers-reduced-motion.*\n?", "", (SOURCE / "components/bundle.css").read_text("utf-8"))
    c = re.sub(r"(?m)^:root\{", ":host{", re.sub(r"(?m)^body \{", ":host { display: block;", c))
    colors = ":host{" + "".join(f"--{n}:{v};" for n, v, _ in COLORS) + "}"
    return f'<div class="view" data-c="{name}"><template shadowrootmode="open"><style>{colors}\n{c}</style>{s}</template></div>'


def page():
    color_row = lambda n, v, u: f'<tr><th>{n}</th><td><button class="field color" data-v="{v}"><i style="background:{v}"></i>{v.upper()}</button></td><td>{note(n, u)}</td></tr>'
    px_row = lambda n, v, u: f'<tr><th>{n}</th><td><button class="field px" data-v="{v}">{num(v)}<small>px</small></button></td><td>{note(n, u)}</td></tr>'
    free_row = lambda n, v, u: f'<tr><th>{n}</th><td><button class="field free" data-v="{v}">{v}</button></td><td>{note(n, u)}</td></tr>'
    table = lambda c, body, cl="": f'<table class="list {cl}"><thead><tr><th>Nome</th><td>{c}</td><td></td></tr></thead><tbody>{body}</tbody></table>'
    card = lambda i, t, body, buttons="": f'<section class="card" id="{i}"><header><h1>{t}</h1><div>{buttons}</div></header>{body}</section>'
    group = lambda t: f'<h2 class="group">{t}{EDIT_GROUP}</h2>'
    prefix = lambda p: [c for c in COLORS if c[0] == p or c[0].startswith(p + "-")]
    loose = [c for c in COLORS if c not in prefix("panel") + prefix("ink")]
    colors = "".join(group(t) + table("Noite", "".join(color_row(*c) for c in cs)) for t, cs in (("Paleta", loose), ("panel", prefix("panel")), ("ink", prefix("ink"))))
    types = ""
    for g in T["type"]["groups"]:
        body = "".join(f'<tr><th>{e["name"]}</th><td colspan="2"><p class="sample" style="font:{e["fontWeight"]} {e["fontSize"]}/{e["lineHeight"]} {html.escape(FAMILIES[g["family"]])}">The quick brown fox jumps over the lazy dog</p><span class="badge">{family_name(g["family"])} · {num(e["fontSize"])}</span></td></tr>' for e in g["styles"])
        types += group(g["name"]) + table("Prévia", body, "types")
    types += f'<h2 class="group">Arquivos de fonte<span class="edit upload">{icon("upload")}Enviar fonte</span></h2><p class="empty">Nenhum arquivo de fonte ainda</p>'
    comps = "".join(f'<tr><th>{c}</th><td>{preview(c)}</td><td>{note(c, (SOURCE / "components" / c / "README.md").read_text("utf-8").strip())}</td></tr>' for c in COMPONENTS)
    files = sorted(p for p in SOURCE.rglob("*") if p.is_file())
    listing = "".join(f'<details class="file"><summary>{icon("folder")}<span>{p.relative_to(SOURCE)}</span><small>{p.stat().st_size / 1024:.1f} KB</small></summary><pre>{html.escape(p.read_text("utf-8"))}</pre></details>' for p in files)
    nav = "".join(f'<a href="#{i}">{icon(k)}{t}</a>' for i, k, t in SECTIONS)
    plus = action("plus", "Adicionar")
    body = (f'<section class="card" id="overview"><div class="cover">{preview("Cover")}</div><div class="text">{md_html((SOURCE / "README.md").read_text("utf-8"))}</div></section>'
            + card("colors", "Cores", colors, plus) + card("typography", "Tipografia", types, plus + action("upload", "Enviar fonte"))
            + card("spacing", "Espaçamento", table("Valor", "".join(px_row(*x) for x in SPACING), "wide"), plus)
            + card("radius", "Raio de canto", table("Valor", "".join(px_row(*x) for x in RADIUS), "wide"), plus)
            + card("shadows", "Sombras", '<p class="empty">Nenhuma sombra ainda.</p>', plus)
            + card("cut", "Corte", table("Valor", "".join(free_row(*x) for x in CUT), "wide"), plus)
            + card("components", "Componentes", table("Prévia", comps, "comps"), '<span class="action edit faint">Noite</span>')
            + card("resources", "Recursos", '<p class="empty">Nenhum arquivo ainda.</p>', action("plus", "Novo conjunto")))
    m = (HERE / "page.template.html").read_text("utf-8")
    for k, v in {"NOTICE": NOTICE, "FONTS": font_css(), "SEARCH": icon("search"), "FOLDER": icon("folder"), "N": str(len(files)), "NAV": nav, "BODY": body, "FILES": listing}.items():
        m = m.replace("{{" + k + "}}", v)
    return m


# ---------- PDF and PNG ----------

def chrome():
    for c in ("google-chrome", "chromium", "chromium-browser", "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome", "/Applications/Chromium.app/Contents/MacOS/Chromium"):
        if shutil.which(c):
            return c
    sys.exit("Chrome não encontrado: PDF e PNG não foram gerados.")


def crop(path, rows):
    """Keeps the first rows of the PNG; the filters only look at the previous row."""
    b, i, parts = path.read_bytes(), 8, []
    while i < len(b):
        n, kind = struct.unpack(">I4s", b[i:i + 8])
        parts.append((kind, b[i + 8:i + 8 + n]))
        i += n + 12
    width, _, bits, color, *rest = struct.unpack(">IIBBBBB", parts[0][1])
    stride = 1 + width * {2: 3, 6: 4}[color] * bits // 8
    data = zlib.compress(zlib.decompress(b"".join(d for t, d in parts if t == b"IDAT"))[:stride * rows], 9)
    chunk = lambda t, d: struct.pack(">I", len(d)) + t + d + struct.pack(">I", zlib.crc32(t + d))
    path.write_bytes(b[:8] + chunk(b"IHDR", struct.pack(">IIBBBBB", width, rows, bits, color, *rest)) + chunk(b"IDAT", data) + chunk(b"IEND", b""))


def render_images():
    exe, url = chrome(), (HERE / "cyberpink.html").as_uri()

    def run(target, *a):
        with tempfile.TemporaryDirectory() as t:
            subprocess.run([exe, "--headless=new", "--disable-gpu", "--hide-scrollbars", f"--user-data-dir={t}", "--virtual-time-budget=4000", *a, target], check=True, capture_output=True, timeout=120)

    for theme in ("light", "dark"):
        run(f"{url}?theme={theme}&copy", "--window-size=1200,900", "--no-pdf-header-footer", "--generate-pdf-document-outline", f"--print-to-pdf={HERE / f'cyberpink-{theme}.pdf'}")
    for name in ["Cover", *COMPONENTS]:
        height = 300 if name == "Cover" else int(re.search(r"height=(\d+)", (SOURCE / "components" / name / "preview.html").read_text("utf-8"))[1]) - 8
        width = 960 if name == "Cover" else 610
        path = HERE / "images" / (name.lower() + ".png")
        run(f"{url}?theme=light&only={name}", f"--window-size={width},700", "--force-device-scale-factor=2", f"--screenshot={path}")
        crop(path, height * 2)
    svg = re.search(r"<svg.*?</svg>", (SOURCE / "components/Cover/preview.html").read_text("utf-8"), re.S)[0]
    for n, v, _ in COLORS:
        svg = svg.replace(f"var(--{n})", v)
    fills = {"pink": "pink", "acid": "acid", "panel": "panel-high", "cyan": "cyan"}
    for k, n in fills.items():
        svg = svg.replace(f'class="fill-{k}"', f'fill="{dict((x[0], x[1]) for x in COLORS)[n]}"')
    background = f'<rect width="960" height="300" fill="{COLORS[0][1]}"/>'
    (HERE / "images/cover-shapes.svg").write_text(re.sub(r"(<svg[^>]*)>", r'\1 xmlns="http://www.w3.org/2000/svg">' + background, svg, count=1) + "\n", "utf-8")


def check_app():
    """The app keeps its own copy of the style; fails if it diverges from source/."""
    app = ROOT / "cyberpink/adapters/nicegui/style"
    values = dict(re.findall(r"--([\w-]+):\s*([^;]+);", (app / "tokens.css").read_text("utf-8")))
    errors = [f"--{n}: fonte {v}, app {values.get(n)}" for n, v, _ in COLORS + SPACING + CUT if values.get(n) != v]
    clean = lambda s: "\n".join(x for x in s.splitlines() if x.strip() and not x.startswith((":root{", "/*")))
    if clean((app / "components.css").read_text("utf-8")) != clean((SOURCE / "components/bundle.css").read_text("utf-8")):
        errors.append("components.css difere de source/components/bundle.css")
    if errors:
        sys.exit("O estilo do app diverge do design system:\n  " + "\n  ".join(errors))


def main():
    check_app()
    js = json.dumps(as_object(), ensure_ascii=False, indent=2)
    outputs = {
        "tokens/tokens.css": css_tokens(), "tokens/tokens.scss": prefixed("$", True), "tokens/tokens.less": prefixed("@", False), "tokens/tailwind.css": tailwind(),
        "tokens/tokens.js": f"// {NOTICE}\nexport const tokens = {js};\nexport default tokens;\n",
        "tokens/tokens.d.ts": f"// {NOTICE}\nexport declare const tokens: {ts_type(as_object())};\nexport default tokens;\n",
        "tokens/tokens.json": js + "\n", "tokens/dtcg.tokens.json": json.dumps(dtcg(), ensure_ascii=False, indent=2) + "\n",
        "tokens/tokens-studio.json": json.dumps(tokens_studio(), ensure_ascii=False, indent=2) + "\n",
        "tokens/tokens.yaml": f"# {NOTICE}\n" + "\n".join(yaml(as_object())) + "\n", "tokens/tokens.csv": csv_table(),
        "tokens/palette.gpl": gpl(), "tokens/android.xml": android(), "tokens/Cyberpink.swift": swift(),
        "cyberpink.md": markdown(), "cyberpink.html": page(),
    }
    for p, s in outputs.items():
        (HERE / p).parent.mkdir(exist_ok=True)
        (HERE / p).write_text(s, "utf-8")
    (HERE / "tokens/palette.ase").write_bytes(ase())
    if "--images" in sys.argv:
        (HERE / "images").mkdir(exist_ok=True)
        render_images()
    print("Design system gerado" + (" com PDF e PNG" if "--images" in sys.argv else ""))


if __name__ == "__main__":
    main()
