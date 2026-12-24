#!/usr/bin/env python3
"""Builds the whole site: python3 src/build.py   (no packages needed)"""
import html, json, datetime, hashlib, pathlib, re, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from config import *; from content import *; from icons import icon; from scene import scene; from drawings import drawing; import data as D
ROOT = pathlib.Path(__file__).resolve().parent.parent
TODAY = datetime.date.today().isoformat()
V = hashlib.md5(b"".join((ROOT/p).read_bytes() for p in ("assets/css/site.css", "assets/js/site.js"))).hexdigest()[:8]
e = html.escape
THEMEJS = """<script>try{if(localStorage.getItem("pcl-theme")==="dark"){document.documentElement.dataset.theme="dark";document.querySelector("meta[name=theme-color]").content="#071918"}}catch(e){}</script>"""   # daylight by default; a visitor's own choice is remembered
BN = str.maketrans("0123456789", "০১২৩৪৫৬৭৮৯")
PMAP = {p["slug"]: p for p in PRODUCTS}
BAN = {"upvc-pipes": "stack2", "upvc-fittings": "net", "filters": "filt", "threaded-fittings": "thread", "cpvc-fittings": "cream", "bathroom-holders": "bath", "tube-wells": "tubewell", "centrifugal-pumps": "pump", "agro-machinery": "liner"}
IRON = {"tube-wells", "centrifugal-pumps", "agro-machinery"}
from struct import unpack
def dims(name):
    b = (ROOT/f"assets/img/{name}.webp").read_bytes(); k = b[12:16]
    if k == b"VP8X": return 1+int.from_bytes(b[24:27], "little"), 1+int.from_bytes(b[27:30], "little")
    if k == b"VP8L": n = int.from_bytes(b[21:25], "little"); return (n & 0x3fff)+1, ((n >> 14) & 0x3fff)+1
    w, h = unpack("<HH", b[26:30]); return w & 0x3fff, h & 0x3fff

PICS = {f.name[:-9] for f in (ROOT/"assets/img").glob("*-s-l.webp")}   # pictures that come in two sizes and two themes

class Page:
    def __init__(s, li, path): s.li, s.path = li, path; s.code, s.dir, _, _, s.tag = LANGS[li]; s.up = "../" * (s.dir + path).count("/")
    def t(s, x): return e(x[s.li])
    def a(s, p): return s.up + p                       # shared asset
    def l(s, p): return (s.up + s.dir + p) or "./"     # page in same language
    def n(s, x): return str(x).translate(BN) if s.code == "bn" else str(x)
    def img(s, name, alt="", cls="", lazy=True, extra="", sizes="(max-width:720px) 46vw, 400px"):
        """One picture. When NAME-l.webp exists the page gets both a dark-mode and a daylight picture, and CSS shows one."""
        def one(n, c, lz):
            w, h = dims(n); c = " ".join(x for x in (cls, c) if x); sm = name in PICS
            m = re.sub("-l$", "", n)+"-s"+("-l" if n.endswith("-l") else ""); ss = f' srcset="{s.a("assets/img/"+m+".webp")} {dims(m)[0]}w, {s.a("assets/img/"+n+".webp")} {w}w" sizes="{sizes}"' if sm else ""
            return f'<img src="{s.a("assets/img/"+n+".webp")}"{ss} width="{w}" height="{h}" alt="{alt}"{f" class={chr(34)}{c}{chr(34)}" if c else ""}{" loading=lazy decoding=async" if lz else ""} {extra}>'
        return one(name, "nt", lazy)+one(name+"-l", "dy", True) if (ROOT/f"assets/img/{name}-l.webp").exists() else one(name, "", lazy)
    def btn(s, href, label, ic="arrow", cls="", extra=""): return f'<a class="btn {cls}" href="{href}" {extra}><span>{label}</span><i>{icon(ic)}</i></a>'
def url(d, path): return f"{SITE_URL}/{d}{path}"

def banner(p, art, h, lead, acts="", cls=""):
    """Fixed-size banner. One height on the home page, one on every other page (see .ban in site.css)."""
    def pic(m, c, pr):
        w, hh = dims("ban-"+art+m); return f'''<picture class="{c}"><source media="(max-width:720px)" srcset="{p.a(f"assets/img/ban-{art}-s{m}.webp")}"><img class="bimg" src="{p.a(f"assets/img/ban-{art}{m}.webp")}" width="{w}" height="{hh}" alt="" {pr}></picture>'''
    return f'''<section class="ban {cls}">{pic("", "nt", 'fetchpriority="high"')}{pic("-l", "dy", "loading=lazy")}<div class="wrap bin"><!--crumbs--><h1>{h}</h1><p>{lead}</p>{acts}</div></section>'''

def shell(p, title, desc, body, og="og.jpg", crumbs=None, page=""):
    t, path = p.t, p.path
    alts = "".join(f'<link rel="alternate" hreflang="{L[4]}" href="{url(L[1], path)}">' for L in LANGS) + f'<link rel="alternate" hreflang="x-default" href="{url("", path)}">'
    fonts = "" if p.code == "zh" else f'''<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Mona+Sans:wdth,wght@75..125,300..800{"&family=Hind+Siliguri:wght@400;500;600;700" if p.code=="bn" else ""}&display=swap">'''
    ld = [{"@context": "https://schema.org", "@type": "Organization", "@id": SITE_URL+"/#org", "name": NAME, "url": SITE_URL+"/", "logo": SITE_URL+"/assets/img/icon-512.png", "foundingDate": "1985", "email": EMAIL, "telephone": [x[1] for x in PHONES],
           "address": {"@type": "PostalAddress", "streetAddress": "Pepsi Bandar, Fuldighi, Dhaka-Rangpur Highway", "addressLocality": "Bogura", "addressCountry": "BD"}, "hasMap": MAP_URL, "location": {"@type": "Place", "name": NAME, "geo": {"@type": "GeoCoordinates", "latitude": 24.8191014, "longitude": 89.3718448}}, "parentOrganization": {"@type": "Organization", "name": "PCL Group"}}]
    if not path: ld.append({"@context": "https://schema.org", "@type": "WebSite", "name": NAME, "url": SITE_URL+"/", "inLanguage": [L[4] for L in LANGS]})
    if crumbs: ld.append({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": i+1, "name": n, "item": url(p.dir, h)} for i, (n, h) in enumerate(crumbs)]})
    nav = [("", "nav_home"), ("products/", "nav_products"), ("technical/", "nav_tech"), ("quality/", "nav_quality"), ("certificates/", "nav_certs"), ("about/", "nav_about"), ("contact/", "nav_contact"), ("catalogue/", "nav_cat")]
    links = "".join(f'<a href="{p.l(h)}"{f" class={chr(34)}{c}{chr(34)}" if (c := " ".join(x for x in ({"catalogue/": "book", "": "hm"}.get(h, ""), "in" if h and path != h and path.startswith(h) else "") if x)) else ""}{" aria-current=page" if path == h and page != "nf" else ""}>{icon({"catalogue/": "book", "": "house"}[h]) if h in ("", "catalogue/") else ""}{t(U[k])}</a>' for h, k in nav)
    langs = "".join(f'<a href="{p.up}{L[1]}{path or ("" if L[1] else ("./" if not p.up else ""))}" lang="{L[4]}" hreflang="{L[4]}" title="{L[3]}" aria-label="{L[3]}"{" aria-current=true" if L is LANGS[p.li] else ""}>{L[2]}</a>' for L in LANGS)
    bc = "" if not crumbs else '<nav class="crumbs" aria-label="Breadcrumb">' + "".join((f'<a href="{p.l(h)}">{e(n)}</a>' if i < len(crumbs)-1 else f'<span aria-current="page">{e(n)}</span>') for i, (n, h) in enumerate(crumbs)) + '</nav>'
    ph = PHONES[0]
    return f'''<!DOCTYPE html>
<html lang="{p.tag}" data-theme="light">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title><meta name="description" content="{e(desc)}">
<link rel="canonical" href="{url(p.dir, path)}">{alts}
<meta property="og:type" content="website"><meta property="og:site_name" content="{NAME}"><meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:url" content="{url(p.dir, path)}"><meta property="og:image" content="{SITE_URL}/assets/img/{og}"><meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#f7faf8">{THEMEJS}<link rel="icon" type="image/png" href="{p.a("assets/img/favicon.png")}"><link rel="apple-touch-icon" href="{p.a("assets/img/apple-touch-icon.png")}">
{fonts}
<link rel="stylesheet" href="{p.a("assets/css/site.css")}?v={V}"><script src="{p.a("assets/js/site.js")}?v={V}" defer></script>
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
</head>
<body class="pg-{page}">
<a class="skip" href="#main">{t(U["skip"])}</a>
<header class="top"><div class="bar">
<a class="brand" href="{p.l("")}">{p.img("logo", "", lazy=False)}<b>PCL Plastics</b></a>
<nav class="nav" id="nav" aria-label="{t(U["menu"])}">{links}</nav>
<div class="langs" role="group" aria-label="{t(U["language"])}">{langs}</div>
<button type="button" class="mode" data-day="{t(U["to_day"])}" data-night="{t(U["to_night"])}" aria-label="{t(U["to_night"])}" title="{t(U["to_night"])}">{icon("sun", "sun")}{icon("moon", "moon")}</button>
<a class="tel" href="tel:{ph[1]}" aria-label="{t(U["call"])} {ph[0]}">{icon("phone")}<span>{ph[0]}</span></a>
<button class="burger" aria-expanded="false" aria-controls="nav" aria-label="{t(U["menu"])}">{icon("menu", "m")}{icon("close", "x")}</button>
</div><div class="gauge" aria-hidden="true"><i></i></div></header>
<main id="main">{body.replace("<!--crumbs-->", bc, 1)}</main>
<footer class="foot"><div class="wrap fgrid">
<div class="fb"><a class="brand" href="{p.l("")}">{p.img("logo", "")}<b>PCL Plastics</b></a><p>{t(U["foot"])}</p><p class="seal">{t(U["seal"])}</p></div>
<nav aria-label="{t(U["nav_products"])}"><h2>{t(U["nav_products"])}</h2>{"".join(f'<a href="{p.l("products/"+x["slug"]+"/")}">{t(x["name"])}</a>' for x in PRODUCTS)}</nav>
<nav aria-label="{t(U["menu"])}"><h2>{NAME}</h2>{links}<a href="{p.a(CATALOGUE)}" download>{t(U["catalogue"])}</a></nav>
<address><h2>{t(U["nav_contact"])}</h2><a href="{MAP_URL}" target="_blank" rel="noopener">{t(U["address"])}</a>{"".join(f'<a href="tel:{b}">{a}</a>' for a, b in PHONES)}{"".join(f'<a href="mailto:{e}">{e}</a>' for e in (EMAIL, EMAIL2) if e)}</address>
</div><div class="wrap legal">© {p.n(TODAY[:4])} {NAME}. {t(U["rights"])}</div></footer>
<div class="dock"><a href="tel:{ph[1]}">{icon("phone")}{t(U["call"])}</a><a class="r" href="{p.l("contact/")}">{icon("mail")}{t(U["ask"])}</a></div>
</body></html>'''

def ptile(p, x, cls="", h="h3"):
    k = "iron" if x["slug"] in IRON else "plastic"
    return f'''<a class="tile {cls}" data-k="{k}" href="{p.l("products/"+x["slug"]+"/")}"><figure>{p.img(x["imgs"][0], "", sizes="(max-width:720px) 92vw, 640px" if cls else "(max-width:720px) 46vw, 400px")}</figure><div>{icon(x["icon"])}<{h}>{p.t(x["name"])}</{h}><p>{p.t(x["short"])}</p></div></a>'''
def cta(p):
    t = p.t; return f'''<section class="cta">{p.img("ban-line", "", "cimg", extra="")}<div class="wrap"><div><h2>{t(HOME["cta_h"])}</h2><p>{t(HOME["cta_p"])}</p></div><div class="acts">{p.btn(p.l("contact/"), t(U["ask"]), cls="red")}{p.btn("tel:"+PHONES[0][1], PHONES[0][0], "phone", "clear")}</div></div></section>'''

def home(p):
    t = p.t
    stage = f'''<div class="stage"><svg viewBox="0 0 470 543" class="well" aria-hidden="true">
<g class="lever"><image href="{p.a("assets/img/pump-lever.webp")}" width="451" height="553"/></g>
<line class="rod" x1="196.7" y1="55" x2="211" y2="203" stroke="#1766b0" stroke-width="7" stroke-linecap="round"/>
<path class="stream" d="M334 322V500"/><path class="stream2" d="M334 322V500"/>
<g class="splash"><circle cx="334" cy="488" r="4"/><circle cx="334" cy="488" r="3"/><circle cx="334" cy="488" r="3.5"/><circle cx="334" cy="488" r="2.5"/><circle cx="334" cy="488" r="3"/></g>
<image href="{p.a("assets/img/pump-body.webp")}" width="451" height="553"/>
<g class="collar"><path d="M296 508h76v60h-76z" fill="url(#pv)"/><path d="M288 492h92v24h-92z" fill="url(#pv)"/><ellipse cx="334" cy="492" rx="46" ry="8" fill="#7d8b93"/><ellipse cx="334" cy="493" rx="38" ry="5.5" fill="#2f4552"/></g>
<defs><linearGradient id="pv"><stop offset="0" stop-color="#87949b"/><stop offset=".3" stop-color="#e8eef0"/><stop offset=".6" stop-color="#b4bfc4"/><stop offset="1" stop-color="#74828a"/></linearGradient></defs></svg>
<button class="pumpbtn" type="button" aria-label="{t(HOME["pump_aria"])}"><span>{t(HOME["pump"])}</span></button></div>'''
    prt = "PCL uPVC PIPE&ensp;·&ensp;BDS 1496&ensp;·&ensp;BS 3505&ensp;·&ensp;ISO 4422&ensp;·&ensp;SS 213&ensp;·&ensp;SINCE 1985"
    hero = f'''<section class="hero"><div class="wrap hgrid"><div class="htext"><h2>{t(HOME["h1"])}</h2><p class="lead">{t(HOME["lead"])}</p><div class="acts">{p.btn(p.l("products/tube-wells/"), t(PMAP["tube-wells"]["name"]), "tubewell")}{p.btn(p.l("about/"), t(U["nav_about"]), "arrow", "ghost")}</div></div>{stage}</div>
<div class="mainpipe" aria-hidden="true"><div class="print">{f"<span>{prt}</span>"*6}</div><div class="sight"><i></i></div></div></section>'''
    tabs = "".join(f'<button type="button" role="tab" id="t-{k}" aria-controls="p-{k}" aria-selected="{"true" if i == 0 else "false"}" {"" if i == 0 else "tabindex=-1"} data-r="{k}">{icon(ic)}<span>{t(tb)}</span></button>' for i, (k, ic, tb, *_r) in enumerate(FIND))
    pans = "".join(f'''<div role="tabpanel" id="p-{k}" aria-labelledby="t-{k}"{"" if i == 0 else " hidden"}><h3>{t(h)}</h3><p>{t(tx)}</p><ul class="picks">{"".join(f'<li><a href="{p.l("products/"+s+"/")}">{p.img(PMAP[s]["imgs"][0], "", sizes="70px")}<span>{t(PMAP[s]["name"])}</span>{icon("arrow")}</a></li>' for s in sl)}</ul></div>''' for i, (k, ic, tb, h, tx, sl) in enumerate(FIND))
    find = f'''<section class="find sec"><div class="wrap"><div class="head"><h2>{t(HOME["find_h"])}</h2><p>{t(HOME["find_p"])}</p></div>
<div class="finder" data-on="supply"><div class="ftabs" role="tablist" aria-label="{t(HOME["find_h"])}">{tabs}</div><div class="fview">{scene().replace('aria-label=""', f'aria-label="{t(HOME["find_h"])}"')}</div><div class="fpan">{pans}</div></div></div></section>'''
    prods = f'''<section class="sec prods"><div class="wrap"><div class="head"><h2>{t(HOME["prod_h"])}</h2><p>{t(PL["p"])}</p></div><div class="rack">{"".join(ptile(p, x, "big" if i == 0 else "") for i, x in enumerate(PRODUCTS))}</div></div></section>'''
    steps = "".join(f'<li><video muted loop playsinline preload="none" poster="{p.a(f"assets/img/v-{v}.webp")}" data-src="{p.a(f"assets/video/{v}.mp4")}" width="1280" height="704" aria-hidden="true" tabindex="-1"></video><div><h3>{t(h)}</h3><p>{t(tx)}</p></div></li>' for v, h, tx in PROCESS)
    film = f'''<section class="sec film"><div class="wrap"><div class="head"><h2>{t(HOME["film_h"])}</h2><p>{t(HOME["film_p"])}</p></div>
<ol class="line">{steps}</ol><div class="reel"><video id="film" controls playsinline preload="metadata" poster="{p.a("assets/img/factory-floor.webp")}" width="1280" height="704"><source src="{p.a("assets/video/pcl-factory.mp4")}" type="video/mp4"></video><button type="button" class="playbtn">{icon("play")}<span><b>{t(HOME["film_play"])}</b>{t(HOME["film_len"])}</span></button></div></div></section>'''
    why = f'''<section class="sec why"><div class="wrap wgrid"><h2>{t(HOME["why_h"])}</h2><ul>{"".join(f"<li>{icon(ic)}<div><h3>{t(h)}</h3><p>{t(tx)}</p></div></li>" for ic, h, tx in WHY)}</ul></div></section>'''
    q = f'''<section class="sec qual"><div class="wrap qgrid"><div><h2>{t(HOME["q_h"])}</h2><p>{t(HOME["q_p"])}</p>{p.btn(p.l("quality/"), t(HOME["q_link"]), "shield")}</div><div class="tool-teaser"><a href="{p.l("technical/")}">{ring_svg()}<div><h3>{t(HOME["tool_h"])}</h3><p>{t(HOME["tool_p"])}</p><span class="lnk">{t(HOME["tool_link"])}{icon("arrow")}</span></div></a></div></div></section>'''
    return shell(p, HOME["title"][p.li], HOME["desc"][p.li], banner(p, "stack", t(HOME["ban_h"]), t(HOME["ban_p"]), f'<div class="acts">{p.btn(p.l("products/"), t(U["see_products"]), cls="red")}{p.btn(p.l("catalogue/"), t(U["read_cat"]), "book", "clear")}</div>', "home")+hero+find+prods+catband(p)+film+why+q+cta(p), page="home")

def catband(p):
    """The catalogue on the home page: three pages standing open, one click to read."""
    t = p.t; pg = "".join(f'<img src="{p.a(f"assets/img/cat-{n:02d}-m.webp")}" width="900" height="1272" alt="" loading="lazy" decoding="async">' for n in (3, 9, 1))
    return f'''<section class="sec catband"><div class="wrap cbg"><div><h2>{t(CATS["home_h"])}</h2><p>{t(CATS["home_p"])}</p><div class="acts">{p.btn(p.l("catalogue/"), t(U["read_cat"]), "book", "red")}{p.btn(p.a(CATALOGUE), t(U["dl"]), "download", "ghost", "download")}</div></div><a class="fan" href="{p.l("catalogue/")}" aria-label="{t(U["read_cat"])}">{pg}</a></div></section>'''

def ring_svg(cls="ring"):
    return f'<svg class="{cls}" viewBox="0 0 240 240" aria-hidden="true"><defs><linearGradient id="rg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#d5d8da"/><stop offset=".5" stop-color="#a0a5a9"/><stop offset="1" stop-color="#797f83"/></linearGradient><clipPath id="rc"><circle class="r-in" cx="120" cy="120" r="82"/></clipPath></defs><circle class="r-out" cx="120" cy="120" r="100" fill="url(#rg)"/><circle class="r-in hole" cx="120" cy="120" r="82"/><g clip-path="url(#rc)"><path class="r-wave" d="M-120 130q30-14 60 0t60 0 60 0 60 0 60 0 60 0 60 0V260H-120z" fill="#38a9e6"/><path class="r-wave b" d="M-120 138q30-12 60 0t60 0 60 0 60 0 60 0 60 0 60 0V260H-120z" fill="#0c78bf" opacity=".55"/></g></svg>'

def products(p):
    t = p.t
    f = "".join(f'<button type="button" data-f="{k}" aria-pressed="{"true" if k == "all" else "false"}">{t(PL[k])}</button>' for k in ("all", "plastic", "iron"))
    body = f'''{banner(p, "upright", t(PL["h1"]), t(PL["p"]))}<section class="wrap sec0"><div class="seg" role="group" aria-label="{t(PL["filter_l"])}">{f}</div><div class="rack flat">{"".join(ptile(p, x, h="h2") for x in PRODUCTS)}</div></section>{cta(p)}'''
    return shell(p, PL["title"][p.li], PL["desc"][p.li], body, crumbs=[(U["home"][p.li], ""), (PL["h1"][p.li], "products/")], page="products")

def product(p, x):
    t, i = p.t, PRODUCTS.index(x); nm = x["name"][p.li]
    th = "".join(f'<button type="button" aria-label="{t(PL["photo"])} {p.n(j+1)}" aria-pressed="{"true" if j == 0 else "false"}" data-full="{p.a("assets/img/"+g)}">{p.img(g, "", sizes="100px")}</button>' for j, g in enumerate(x["imgs"]))
    ul = lambda k: "<ul>" + "".join(f"<li>{t(z)}</li>" for z in x[k]) + "</ul>"
    extra = ""
    if x["tool"] == "pipe": extra = f'<section class="wrap sec">{pipetool(p, "h2")}<p class="after"><a class="lnk" href="{p.l("technical/")}#tables">{t(PL["size_link"])}{icon("arrow")}</a></p></section>'
    if x["tool"] == "fittings":
        tb = "".join(f'<button type="button" role="tab" id="f-{k}" aria-controls="fp-{k}" aria-selected="{"true" if j == 0 else "false"}" {"" if j == 0 else "tabindex=-1"}>{p.img("fit-"+k, "", sizes="80px")}<span>{t(n)}</span></button>' for j, (k, n, *_r) in enumerate(D.FITTINGS))
        pn = "".join(f'''<div role="tabpanel" id="fp-{k}" aria-labelledby="f-{k}"{"" if j == 0 else " hidden"}><div class="fdraw">{p.img("fit-"+k, t(n), sizes="(max-width:720px) 90vw, 320px")}{drawing(k, t(n)+", "+t(PL["fit_h"]))}</div><div><h3>{t(n)}</h3><div class="scroll" tabindex="0"><table><thead><tr><th scope="col">{t(PL["code"])}</th><th scope="col">{t(PL["size"])}</th>{"".join(f"<th scope=col>{h}</th>" for h in hd)}</tr></thead><tbody>{"".join("<tr><th scope=row>"+r[0]+"</th>"+"".join(f"<td>{e(str(c))}</td>" for c in r[1:])+"</tr>" for r in rows)}</tbody></table></div></div></div>''' for j, (k, n, hd, rows) in enumerate(D.FITTINGS))
        extra = f'<section class="wrap sec"><div class="head"><h2>{t(PL["fit_h"])}</h2><p>{t(PL["fit_p"])}</p></div><div class="fits"><div class="fitabs" role="tablist" aria-label="{t(PL["fit_h"])}">{tb}</div>{pn}</div></section>'
    oth = [PRODUCTS[(i+k) % len(PRODUCTS)] for k in (1, 2, 3)]
    body = f'''{banner(p, BAN[x["slug"]], e(nm), t(x["short"]))}<section class="wrap pdet"><div class="gal"><figure>{p.img(x["imgs"][0], e(nm), lazy=False, sizes="(max-width:1020px) 92vw, 600px")}</figure><div class="thumbs">{th}</div><p class="illus">{t(U["illus"])}</p></div>
<div class="ptext"><div class="pic">{icon(x["icon"])}</div><p class="lead">{t(x["lead"])}</p><div class="acts">{p.btn(p.l("contact/")+"?product="+x["slug"], t(PL["ask_this"]), "mail", "red")}{p.btn("tel:"+PHONES[0][1], PHONES[0][0], "phone", "ghost")}</div><div class="two"><div><h2>{t(PL["uses"])}</h2>{ul("uses")}</div><div><h2>{t(PL["notes"])}</h2>{ul("notes")}</div></div></div></section>{extra}
<section class="wrap sec"><h2>{t(PL["other"])}</h2><div class="rack flat three">{"".join(ptile(p, o) for o in oth)}</div></section>{cta(p)}'''
    ttl = f'{nm} | {"PCL Plastics" if p.code != "bn" else "পিসিএল প্লাস্টিকস"}{"，" if p.code == "zh" else ", "}{("Bangladesh", "বাংলাদেশ", "孟加拉国")[p.li]}'
    return shell(p, ttl, x["short"][p.li]+(" " if p.code != "zh" else "")+x["lead"][p.li].split("। " if p.code == "bn" else (". " if p.code == "en" else "。"))[0].rstrip(".।。")+(".", "।", "。")[p.li], body, crumbs=[(U["home"][p.li], ""), (PL["h1"][p.li], "products/"), (nm, f"products/{x['slug']}/")], page="product")

def frac(s): return s.replace("1/2", "½").replace("1/4", "¼").replace("3/4", "¾").replace("3/8", "⅜").replace(" ", "")
def pipetool(p, h="h2"):
    t = p.t
    js = {"iso": {"classes": D.ISO_CLASSES, "sizes": [{"l": f"{r[0]} mm", "od": [r[0], r[0]], "w": [None if w is None else [w, w] for w in r[1:]]} for r in D.ISO]},
          "bs": {"classes": D.BS_CLASSES, "sizes": [{"l": f'{frac(r[0])}″', "od": [r[1], r[2]], "w": [None if w is None else list(w) for w in r[3:]]} for r in D.BS]}, "na": TECH["na"][p.li], "l": TECH["litre"][p.li], "contact": p.l("contact/")}
    return f'''<div class="ptool" id="tool"><div class="pt-in"><{h}>{t(TECH["tool_h"])}</{h}>
<fieldset><legend>{t(TECH["std"])}</legend><div class="seg"><button type="button" data-std="bs" aria-pressed="true">BS 3505</button><button type="button" data-std="iso" aria-pressed="false">ISO 4422</button></div></fieldset>
<label class="rng"><span>{t(TECH["size"])}<output class="o-size"></output></span><input type="range" min="0" max="18" value="8"></label>
<fieldset><legend>{t(TECH["cls"])}</legend><div class="chips"></div></fieldset></div>
<div class="pt-out">{ring_svg()}<dl aria-live="polite"><div><dt>{t(TECH["wall"])}</dt><dd class="o-wall"></dd></div><div><dt>{t(TECH["od"])}</dt><dd class="o-od"></dd></div><div><dt>{t(TECH["id"])}</dt><dd class="o-id"></dd></div><div><dt>{t(TECH["vol"])}</dt><dd class="o-vol"></dd></div></dl>{p.btn(p.l("contact/"), t(TECH["ask"]), "mail", "red ask")}</div>
<script type="application/json">{json.dumps(js, ensure_ascii=False)}</script></div>'''

def technical(p):
    t = p.t; dash = '<td class="no">–</td>'
    iso = "".join(f"<tr><th scope=row>{r[0]}</th>" + "".join(dash if w is None else f"<td>{w:.1f}</td>" for w in r[1:]) + "</tr>" for r in D.ISO)
    bs = "".join(f"<tr><th scope=row>{frac(r[0])}</th><td>{r[1]:.1f}–{r[2]:.1f}</td>" + "".join(dash if w is None else f"<td>{w[0]:.1f}–{w[1]:.1f}</td>" for w in r[3:]) + "</tr>" for r in D.BS)
    st = "".join(f'<li><div class="sp">{icon(ic)}<b>{p.n(j+1)}</b></div><div class="st"><h3>{t(h)}</h3><p>{t(x)}</p></div></li>' for j, (ic, h, x) in enumerate(STEPS))
    w = TECH["wait"]; wait = "".join(f"<li><b>{t(w[i])}</b>{t(w[i+1])}</li>" for i in (0, 2, 4))
    opts = "".join(f'<option value="{g}"{" selected" if a == "4" else ""}>{frac(a)}″ ({m} mm)</option>' for a, m, g in D.CEMENT)
    faq = "".join(f"<details><summary>{t(q)}</summary><p>{t(a)}</p></details>" for q, a in FAQ)
    body = f'''{banner(p, "rings", t(TECH["h1"]), t(TECH["p"]))}
<section class="wrap first">{pipetool(p)}</section>
<section class="sec wrap" id="joining"><div class="head"><h2>{t(TECH["join_h"])}</h2><p>{t(TECH["join_p"])}</p></div><ol class="steps">{st}</ol>
<div class="cure"><ol>{wait}</ol><button type="button" class="btn timer" data-hold="{t(TECH["timer_hold"])}" data-done="{t(TECH["timer_done"])}"><span aria-live="polite">{t(TECH["timer"])}</span><i>{icon("clock")}</i></button></div></section>
<section class="cem"><div class="wrap"><div><h2>{t(TECH["cem_h"])}</h2><p>{t(TECH["cem_p"])}</p></div><form class="cemf" onsubmit="return false"><label>{t(TECH["size"])}<select>{opts}</select></label><label>{t(TECH["joints"])}<input type="number" inputmode="numeric" min="1" max="10000" value="10"></label><p class="res" aria-live="polite">{t(TECH["need"])} <b><output></output> {t(TECH["gram"])}</b><small><span></span> {t(TECH["gram"])} {t(TECH["perj"])}</small></p></form></div></section>
<section class="sec wrap" id="tables"><h2>{t(TECH["tab_h"])}</h2><div class="tabs2"><div class="scroll" tabindex="0"><table><caption>{t(TECH["bs_cap"])}</caption><thead><tr><th scope="col">{t(TECH["inch"])}</th><th scope="col">{t(TECH["odr"])}</th>{"".join(f"<th scope=col>{c.replace(' · ', '<br>')}</th>" for c in D.BS_CLASSES)}</tr></thead><tbody>{bs}</tbody></table></div>
<div class="scroll" tabindex="0"><table><caption>{t(TECH["iso_cap"])}</caption><thead><tr><th scope="col">{t(TECH["nod"])}</th>{"".join(f"<th scope=col>{c}</th>" for c in D.ISO_CLASSES)}</tr></thead><tbody>{iso}</tbody></table></div></div></section>
<section class="sec wrap lastgrid"><div><h2>{t(TECH["faq_h"])}</h2>{faq}</div><a class="cat" href="{p.l("catalogue/")}"><img src="{p.a("assets/img/cat-01-m.webp")}" width="900" height="1272" alt="" loading="lazy"><div><h2>{t(TECH["cat_h"])}</h2><p>{t(TECH["cat_p"])}</p><span class="lnk">{t(U["read_cat"])}{icon("book")}</span></div></a></section>{cta(p)}'''
    return shell(p, TECH["title"][p.li], TECH["desc"][p.li], body, crumbs=[(U["home"][p.li], ""), (TECH["h1"][p.li], "technical/")], page="tech")

def mon(p, iso):
    y, m, d = iso.split("-"); 
    if p.code == "zh": return f"{y}年{int(m)}月{int(d)}日"
    if p.code == "bn": return p.n(int(d))+" "+"জানুয়ারি ফেব্রুয়ারি মার্চ এপ্রিল মে জুন জুলাই আগস্ট সেপ্টেম্বর অক্টোবর নভেম্বর ডিসেম্বর".split()[int(m)-1]+" "+p.n(y)
    return f'{int(d)} {"Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split()[int(m)-1]} {y}'
def markpanel(p, i, m):
    k, _, h, x = m; t = p.t
    more = f'<a class="lnk" href="{p.l("technical/")}#tables">{t(PL["size_link"])}{icon("arrow")}</a>' if k == "wall" else ""
    return f'<div role="tabpanel" id="mp-{k}" aria-labelledby="m-{k}"{"" if i == 0 else " hidden"}><h3>{t(h)}</h3><p>{t(x)}</p>{more}</div>'
def quality(p):
    t = p.t
    std = "".join(f"<li><b>{a}</b><span>{t(b)}</span></li>" for a, b in STDS)
    seal = p.a("assets/img/seal.webp")
    mk = "".join(f'<button type="button" role="tab" id="m-{k}" aria-controls="mp-{k}" aria-selected="{"true" if i == 0 else "false"}" {"" if i == 0 else "tabindex=-1"} class="mk-{k}" {f"aria-label={chr(34)}{t(h)}{chr(34)}" if not tx else ""}>{f"<img src={chr(34)}{seal}{chr(34)} width=64 height=64 alt={chr(34)}{chr(34)}>" if not tx else tx}</button>' for i, (k, tx, h, _) in enumerate(MARKS))
    mp = "".join(markpanel(p, i, m) for i, m in enumerate(MARKS))
    un = "".join(f"<li><b>{a}</b><span>{t(b)}</span></li>" for a, b in UNIS)
    td = "".join(f"<li>{icon(ic)}<div><h3>{t(h)}</h3><p>{t(x)}</p></div></li>" for ic, h, x in TENDER)
    body = f'''{banner(p, "mark", t(QUAL["h1"]), t(QUAL["p"]))}
<section class="sec wrap first"><div class="head"><h2>{t(QUAL["read_h"])}</h2><p>{t(QUAL["read_p"])}</p></div><div class="reader"><div class="rpipe"><div role="tablist" aria-label="{t(QUAL["read_h"])}">{mk}</div></div><div class="rout">{mp}<p class="rn">{t(QUAL["read_n"])}</p></div></div></section>
<section class="stdsec"><div class="wrap"><div class="head"><h2>{t(QUAL["std_h"])}</h2><p>{t(QUAL["std_p"])}</p></div><ul class="stds">{std}</ul></div></section>
<section class="sec wrap tests"><div class="box lab"><div class="bh">{icon("flask")}<h2>{t(QUAL["test_h"])}</h2></div><p>{t(QUAL["test_p"])}</p><ul>{un}</ul></div><div class="box"><div class="bh">{icon("ruler")}<h2>{t(QUAL["rd_h"])}</h2></div><p>{t(QUAL["rd_p"])}</p>{p.img("pipe-ends", "", sizes="(max-width:720px) 90vw, 560px")}</div></section>
<section class="certsec"><div class="wrap cteas"><div><h2>{t(CERTS_P["teaser_h"])}</h2><p>{t(CERTS_P["teaser_p"])}</p>{p.btn(p.l("certificates/"), t(CERTS_P["teaser_b"]), "award")}</div><a class="pile" href="{p.l("certificates/")}" aria-label="{t(CERTS_P["teaser_b"])}">{"".join(p.img(f"cert-{c[0]}-s", "") for c in D.CERTS)}</a></div></section>
<section class="sec wrap"><div class="tender"><div><h2>{t(QUAL["tender_h"])}</h2><p>{t(QUAL["tender_p"])}</p>{p.btn(p.l("contact/"), t(U["ask"]), "mail", "red")}</div><ul>{td}</ul></div></section>{cta(p)}'''
    return shell(p, QUAL["title"][p.li], QUAL["desc"][p.li], body, crumbs=[(U["home"][p.li], ""), (U["nav_quality"][p.li], "quality/")], page="quality")
def certificates(p):
    t, C = p.t, CERTS_P; bsti = ("BSTI CM licence", "বিএসটিআই সিএম লাইসেন্স", "BSTI CM 许可证")[p.li]; body_b = ("Bangladesh Standards and Testing Institution", "বাংলাদেশ স্ট্যান্ডার্ডস অ্যান্ড টেস্টিং ইনস্টিটিউশন", "孟加拉国标准与检测局")[p.li]
    c = "".join(f'''<li><a href="{p.a(f"assets/img/cert-{f}.webp")}" data-zoom><div class="cim">{p.img(f"cert-{f}-s", "")}<span>{icon("plus")}{t(C["read"])}</span></div><div class="ctx">{icon({"q": "shield", "e": "leaf", "s": "helmet", "b": "stamp"}[k])}<h3>{ti if k != "b" else bsti}</h3><p>{t(CERTK[k])}</p><dl><div><dt>{t(C["by"])}</dt><dd>{by if k != "b" else body_b}</dd></div>{f'<div><dt>{t(C["no"])}</dt><dd>{no}</dd></div>' if no else ""}<div><dt>{t(QUAL["period"])}</dt><dd>{mon(p, a)} – {mon(p, b)}</dd></div></dl></div></a></li>''' for f, ti, by, a, b, k, no in D.CERTS)
    un = "".join(f"<li>{icon('flask')}<div><b>{a}</b><span>{t(b)}</span></div></li>" for a, b in UNIS)
    def award(f, y, ti, by):
        im = f'<a href="{p.a(f"assets/img/cert-{f}.webp")}" data-zoom>{p.img(f"cert-{f}-s", "")}<h3>{t(ti)}</h3></a>' if f else f'{icon("award")}<h3>{t(ti)}</h3>'
        return f"<li>{im}<p>{t(by)}, {p.n(y)}</p></li>"
    aw = f'<ul class="awards">{"".join(award(*x) for x in D.AWARDS)}</ul>' if D.AWARDS else f'<p class="noaw">{icon("award")}<span>{t(C["aw_none"])}</span></p>'
    body = f'''{banner(p, "seal", t(C["h1"]), t(C["p"]))}
<section class="sec wrap first"><div class="head"><h2>{t(C["iso"])}</h2><p>{t(QUAL["cert_p"])}</p></div><ul class="certs">{c}<li class="need">{icon("stamp")}<h3>{t(C["need_h"])}</h3><p>{t(C["need_p"])}</p>{p.btn(p.l("contact/"), t(U["nav_contact"]), "mail", "red")}</li></ul></section>
<section class="stdsec"><div class="wrap"><div class="head"><h2>{t(C["test_h"])}</h2><p>{t(QUAL["test_p"])}</p></div><ul class="unis">{un}</ul></div></section>
<section class="sec wrap" id="awards"><div class="head"><h2>{t(C["aw_h"])}</h2><p>{t(C["aw_p"])}</p></div>{aw}</section>
<dialog class="zoom"><button type="button" aria-label="{t(U["close"])}">{icon("close")}</button><img alt="" src="data:,"></dialog>{cta(p)}'''
    return shell(p, C["title"][p.li], C["desc"][p.li], body, crumbs=[(U["home"][p.li], ""), (U["nav_certs"][p.li], "certificates/")], page="certs")
def catalogue(p):
    """Online reader. Without JavaScript the same pages show as a plain list."""
    t, C = p.t, CATS; bt = lambda k, ic, c="": f'<button type="button" class="{k} {c}" aria-label="{t(C[k])}" title="{t(C[k])}">{icon(ic)}</button>'
    def pg(i, x):
        w, h = dims(f"cat-{i:02d}"); mw = dims(f"cat-{i:02d}-m")[0]
        return f'''<li id="p{i}" data-w="{w}" data-h="{h}"><a href="{p.a(f"assets/img/cat-{i:02d}.webp")}"><img src="{p.a(f"assets/img/cat-{i:02d}-t.webp")}" data-m="{p.a(f"assets/img/cat-{i:02d}-m.webp")} {mw}w, {p.a(f"assets/img/cat-{i:02d}.webp")} {w}w" width="{w}" height="{h}" alt="" loading="lazy"><b>{p.n(i)}</b><span><strong>{t(x[0])}</strong>{t(x[1])}</span></a></li>'''
    li = "".join(pg(i+1, x) for i, x in enumerate(CATP))
    body = f'''{banner(p, "book", t(C["h1"]), t(C["p"]))}
<section class="read" aria-label="{t(C["h1"])}" data-page="{t(C["page"])}" data-of="{t(C["of"])}" data-dig="{"০১২৩৪৫৬৭৮৯" if p.code == "bn" else ""}"><div class="rbar">{bt("prev", "prev")}<output class="rno" aria-live="polite"></output>{bt("next", "next")}<span class="rsp"></span>{bt("zout", "minus")}{bt("zin", "plus")}{bt("full", "full")}<a class="btn red" href="{p.a(CATALOGUE)}" download><span>{t(U["dl"])}</span><i>{icon("download")}</i></a></div>
<div class="rstage" tabindex="0"><div class="rbook"></div></div><p class="rtip">{t(C["tip"])}</p></section>
<section class="wrap sec rlist"><div class="head"><h2>{t(C["contents"])}</h2><p>{t(C["note"])} <a href="{p.l("contact/")}">{t(U["nav_contact"])}</a></p></div><ol class="rpages">{li}</ol></section>{cta(p)}'''
    return shell(p, C["title"][p.li], C["desc"][p.li], body, crumbs=[(U["home"][p.li], ""), (U["nav_cat"][p.li], "catalogue/")], page="cat")
def about(p):
    t = p.t
    tl = "".join(f"<li><b>{p.n(y)}</b><h3>{t(h)}</h3><p>{t(x)}</p></li>" for y, h, x in TIME)
    tm = "".join(f'<li><div class="ph">{p.img(ph, t(nm), sizes="260px") if ph else f"<b aria-hidden=true>{ini}</b>"}</div><div><h3>{t(nm)}</h3><p>{t(ro)}</p></div></li>' for nm, ro, ph, ini in TEAM)
    body = f'''{banner(p, "tunnel", t(ABOUT["h1"]), t(ABOUT["ban_p"]))}<section class="wrap abt"><div><h2>{t(HOME["film_h"])}</h2><p class="lead">{t(ABOUT["p"])}</p></div><figure>{p.img("pump-tubewell", "", lazy=False, sizes="(max-width:720px) 90vw, 560px")}</figure></section>
<section class="wrap team"><h2>{t(TEAM_H)}</h2><ul>{tm}</ul></section>
<section class="tl"><div class="wrap"><h2>{t(ABOUT["time_h"])}</h2><ol>{tl}</ol></div></section>
<section class="sec wrap duo"><figure>{p.img("tube-wells-range", t(PMAP["tube-wells"]["name"]), sizes="(max-width:720px) 90vw, 600px")}</figure><div><h2>{t(ABOUT["new_h"])}</h2><p>{t(ABOUT["new_p"])}</p>{p.btn(p.l("products/tube-wells/"), t(PMAP["tube-wells"]["name"]), "tubewell")}</div></section>
<section class="wrap duo rev"><figure>{p.img("pipe-ends", "", sizes="(max-width:720px) 90vw, 600px")}</figure><div><h2>{t(ABOUT["sp_h"])}</h2><p>{t(ABOUT["sp_p"])}</p>{p.btn(p.l("technical/"), t(HOME["tool_link"]), "ruler")}</div></section>{cta(p)}'''
    return shell(p, ABOUT["title"][p.li], ABOUT["desc"][p.li], body, crumbs=[(U["home"][p.li], ""), (U["nav_about"][p.li], "about/")], page="about")
def contact(p):
    t = p.t; o = "".join(f'<option value="{x["slug"]}">{t(x["name"])}</option>' for x in PRODUCTS); opt = f' <small>({t(CON["opt"])})</small>'
    body = f'''{banner(p, "net2", t(CON["h1"]), t(CON["p"]))}<section class="wrap con"><div class="cinfo"><ul class="ways">
{"".join(f'<li><a href="tel:{b}">{icon("phone")}<span><small>{t(U["phone_l"])}</small><b>{a}</b></span></a></li>' for a, b in PHONES)}
{"".join(f'<li><a href="mailto:{e}">{icon("mail")}<span><small>{t(U["email_l"])}</small><b>{e}</b></span></a></li>' for e in (EMAIL, EMAIL2) if e)}
<li><a href="{MAP_URL}" target="_blank" rel="noopener">{icon("pin")}<span><small>{t(U["address_l"])}</small><b>{t(U["address"])}</b><em>{t(CON["map"])}</em></span></a></li></ul></div>
<form class="enq" novalidate data-mail="{EMAIL}" data-cc="{EMAIL2}" data-sms="{PHONES[0][1]}" data-subject="{t(CON["subject"])}" data-err="{t(CON["err"])}" data-copied="{t(CON["copied"])}" data-opened="{t(CON["opened"])}"><h2>{t(CON["form_h"])}</h2>
<label>{t(CON["name"])}<input name="name" autocomplete="name" required></label><label>{t(CON["phone"])}<input name="phone" type="tel" autocomplete="tel" required></label>
<label>{t(CON["prod"])}<select name="product"><option value="">{t(CON["choose"])}</option>{o}</select></label><label>{t(CON["qty"])}<input name="qty" placeholder="{t(CON["qty_ph"])}"></label>
<label class="full">{t(CON["msg"])}{opt}<textarea name="msg" rows="4"></textarea></label>
<div class="acts full"><button class="btn red" type="submit" data-act="mail"><span>{t(CON["send"])}</span><i>{icon("mail")}</i></button><button class="btn ghost sms" type="button" data-act="sms"><span>{t(CON["sms"])}</span><i>{icon("sms")}</i></button><button class="btn ghost" type="button" data-act="copy"><span>{t(CON["copy"])}</span><i>{icon("copy")}</i></button></div><p class="status full" role="status"></p><p class="note full">{t(CON["note"])}</p></form></section>
<section class="wrap mapsec" id="map"><div class="mapbox"><div class="mapinfo">{icon("pin")}<h2>{t(CON["map_h"])}</h2><p><b>{NAME}</b><br>{t(U["address"])}</p><div class="acts">{p.btn(MAP_DIR, t(CON["dir"]), "pin", "red", 'target="_blank" rel="noopener"')}<a class="lnk" href="{MAP_URL}" target="_blank" rel="noopener">{t(CON["map"])}{icon("arrow")}</a></div></div><iframe src="{e(MAP_EMBED.format(lang=("en", "bn", "zh-CN")[p.li], region=("us", "bd", "cn")[p.li]))}" title="{t(CON["map_t"])}" allowfullscreen loading="lazy" referrerpolicy="strict-origin-when-cross-origin"></iframe></div></section>'''
    return shell(p, CON["title"][p.li], CON["desc"][p.li], body, crumbs=[(U["home"][p.li], ""), (U["nav_contact"][p.li], "contact/")], page="contact")

def main():
    pages = [("", home), ("products/", products), ("technical/", technical), ("quality/", quality), ("certificates/", certificates), ("catalogue/", catalogue), ("about/", about), ("contact/", contact)] + [(f"products/{x['slug']}/", lambda p, x=x: product(p, x)) for x in PRODUCTS]
    for li, L in enumerate(LANGS):
        for path, fn in pages:
            f = ROOT/L[1]/path/"index.html"; f.parent.mkdir(parents=True, exist_ok=True); f.write_text(fn(Page(li, path)), encoding="utf-8")
    base = "/" + SITE_URL.split("/", 3)[3] + "/" if SITE_URL.count("/") > 2 else "/"
    p = Page(0, ""); p.up = base
    nf = shell(p, NF["title"][0], NF["p"][0], '<section class="wrap nf">'+icon("pipe")+"".join(f'<div lang="{L[4]}"><h{1 if i == 0 else 2}>{NF["h"][i]}</h{1 if i == 0 else 2}><p>{NF["p"][i]}</p><a class="lnk" href="{base}{L[1]}">{U["home"][i]}{icon("arrow")}</a></div>' for i, L in enumerate(LANGS))+"</section>", page="nf")
    nf = nf.replace('<meta charset="utf-8">', '<meta charset="utf-8"><meta name="robots" content="noindex">', 1)
    nf = re.sub(r'<link rel="(canonical|alternate)"[^>]*>', "", nf); (ROOT/"404.html").write_text(nf, encoding="utf-8")
    sm = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">']
    for L in LANGS:
        for path, _ in pages:
            sm.append(f'<url><loc>{url(L[1], path)}</loc><lastmod>{TODAY}</lastmod>' + "".join(f'<xhtml:link rel="alternate" hreflang="{M[4]}" href="{url(M[1], path)}"/>' for M in LANGS) + f'<xhtml:link rel="alternate" hreflang="x-default" href="{url("", path)}"/></url>')
    (ROOT/"sitemap.xml").write_text("\n".join(sm+["</urlset>", ""]), encoding="utf-8")
    (ROOT/"robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {SITE_URL}/sitemap.xml\n")
    (ROOT/".nojekyll").write_text("")
    print(f"built {len(pages)*len(LANGS)} pages, sitemap and robots.txt  v={V}")
if __name__ == "__main__": main()
