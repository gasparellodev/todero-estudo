#!/usr/bin/env python3
"""Gera a prévia do lojão (index.html + img/) a partir de lojao/produtos.json, docs/lojao.json e das imagens do GPT.

Produto novo = um objeto a mais em produtos.json + imagens em arte/lojao/img/<chave>.jpg. Nada de código.

    python3 lojao/build.py

Idempotente: recria index.html, recomprime as imagens (sips) e apaga sobras de builds antigos.
CSS e JS ficam em lojao/src/ e entram embutidos no HTML.
"""
import html
import json
import re
import subprocess
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parent
DOCS = RAIZ / "docs"
ARTE = RAIZ / "arte" / "lojao" / "img"
REAIS = Path.home() / "Projects" / "garimpo-nova-loja" / "artefato" / "media"
SAIDA = AQUI / "img"
SRC = AQUI / "src"

D = json.loads((DOCS / "lojao.json").read_text(encoding="utf-8"))
MARCAS = {m["id"]: m for m in D["marcas"]}
PR = D["produtos"]
HOME = D["home"]

E = lambda s: html.escape(str(s), quote=True)


def num(n):
    return f"{int(round(n)):,}".replace(",", ".")


def pesos(n):
    return "$" + num(n)


RX_CONF = re.compile(r"\s*\[CONFIRMAR([^\]]*)\]")


def conf(txt):
    """Troca [CONFIRMAR ...] por um selo de prévia. O selo só aparece com Notas ligado (CSS);
    o espaço antes dele entra no próprio selo, para o texto do cliente não ficar com «palavra .»."""
    def rep(m):
        corpo = m.group(1).strip(" :")
        titulo = E(corpo) if corpo else "Dato por confirmar"
        return f'<span class="conf m" title="{titulo}">por confirmar</span>'
    return RX_CONF.sub(rep, E(txt))


def limpo(txt):
    """O que o cliente lê sem Notas: o texto sem os [CONFIRMAR ...]."""
    t = RX_CONF.sub("", str(txt))
    return re.sub(r"\s+([.,;:])", r"\1", t).strip()


def so_notas(txt):
    """Linha que, sem o [CONFIRMAR], fica vazia ou só com o rótulo («Medidas:», «peso máximo:.») some da loja e aparece só com Notas."""
    t = limpo(txt).rstrip(" .")
    return (not t) or t.endswith(":") or bool(re.search(r":\s*[.;,]|:\s*$", limpo(txt)))


SO_N = ' class="so-notas"'

# revisão 4 (I2): resposta que, para o cliente, é só adiamento («Te confirmamos…», «Depende…») não responde: o cartão vai para as Notas
RX_ADIA = re.compile(r"^(Te (lo |la |las |los )?(confirmamos|decimos|contamos)|Depende)\b", re.I)


def so_adia(a):
    v = frases(a, visivel_so=True)
    return bool(v) and bool(RX_ADIA.match(v)) and len(v) < 90


def tem_c(*txts):
    """Revisão 2 (B1): item que carrega [CONFIRMAR é dado não confirmado; vai inteiro para as Notas."""
    return any("[CONFIRMAR" in str(t) for t in txts)


def oculto(*txts):
    return tem_c(*txts) or any(so_notas(t) for t in txts)


def cls_n(*txts, outras=""):
    cs = " ".join(x for x in [outras, "so-notas" if oculto(*txts) else ""] if x)
    return f' class="{cs}"' if cs else ""


def frases(txt, visivel_so=False):
    """Texto corrido: a frase que contém [CONFIRMAR (ou que é seguida de um [CONFIRMAR solto) fica só nas Notas.
    Devolve (html, sobra_algo_para_o_cliente); com visivel_so=True, devolve só o texto que o cliente lê."""
    s = str(txt).strip()
    if not tem_c(s):
        if visivel_so:
            return limpo(s)
        return conf(s), bool(limpo(s))
    s = re.sub(r"^(\[CONFIRMAR[^\]]*\])\s+(?=\S)", r"\1 §", s)  # marcador no começo vale sozinho
    pedacos = [x for x in re.split(r"(?<=[.!?])\s+|\s*§", s) if x.strip()]
    unid = []  # [texto, tem_marcador]
    for x in pedacos:
        if RX_CONF.fullmatch(" " + x.strip()) or (tem_c(x) and not limpo(x).strip(" .")):
            if unid:
                unid[-1][0] += " " + x
                unid[-1][1] = True
            else:
                unid.append([x, True])
        else:
            unid.append([x, tem_c(x) or so_notas(x)])
    if visivel_so:
        return " ".join(limpo(x) for x, m in unid if not m).strip()
    out, sobra = [], False
    for x, m in unid:
        if m:
            out.append(f'<span class="so-notas">{conf(x)} </span>')
        else:
            out.append(conf(x) + " ")
            sobra = sobra or bool(limpo(x))
    return "".join(out).strip(), sobra


def norm_cenas(v):
    """cena aceita texto, lista de chaves, [chave, legenda] ou {"img", "legenda"}. Devolve [(chave, legenda)]."""
    if not v:
        return []
    if isinstance(v, (str, dict)):
        v = [v]
    out = []
    for it in v:
        if isinstance(it, str):
            k, leg = it, ""
        elif isinstance(it, (list, tuple)) and it:
            k, leg = it[0], (it[1] if len(it) > 1 else "")
        elif isinstance(it, dict):
            k, leg = it.get("img", ""), it.get("legenda", "")
        else:
            continue
        if k:
            out.append((k, leg or ""))
    return out


# ------------------------------------------------------------------ dados
PJ = json.loads((AQUI / "produtos.json").read_text(encoding="utf-8"))

# Banners da home. Nunca vit-*, vit2-* nem banner-cat-*. Banners de produto: no máximo 2.
SLIDES = [
    {"img": ["n-luces-solares-solucion", "n-parrilla-solucion"], "tag": "Patio y jardín", "tit": "El patio, listo para la noche.",
     "sub": "Luces solares que cargan con el sol, riego sin estar pendiente y parrilla para el fin de semana.", "cta": "Ver Patio y jardín", "alvo": "canto-patio"},
    {"img": "banner-1", "json": 0, "tag": "Entreno en casa", "alvo": "p-tabla"},
    {"img": ["n-org-nevera-solucion", "banner-disp-cocina"], "tag": "Cocina", "tit": "La cocina, sin perder tiempo.",
     "sub": "Nevera en orden, potes que cierran y el lavaplatos sin tapones.", "cta": "Ver Cocina", "alvo": "canto-cocina"},
    {"img": ["n-reja-mascotas-solucion", "n-quitapelos-solucion"], "tag": "Mascotas", "tit": "Para el que te espera en la puerta.",
     "sub": "Su espacio, su comedero y el sofá sin pelos.", "cta": "Ver Mascotas", "alvo": "canto-mascotas"},
    {"img": "banner-2", "json": 1, "tag": "Noche de juego", "alvo": "p-cubos"},
    {"img": ["n-sapatero-solucion"], "tag": "Lavandería y orden", "tit": "Cada cosa en su sitio.",
     "sub": "Zapatos, ropa y trapero: orden que se nota desde la entrada.", "cta": "Ver Lavandería y orden", "alvo": "canto-lavanderia"},
    {"img": "banner-4", "json": 3, "tag": "Cómo se paga", "alvo": "pago"},
]


# ------------------------------------------------------------------ imagens
IMGS = {}
PROIBIDAS = ("vit-", "vit2-", "banner-cat-")


def comprime(src, dst, lado, alvo=205_000):
    q = 80
    while True:
        subprocess.run(["sips", "-Z", str(lado), "-s", "format", "jpeg", "-s", "formatOptions", str(q), str(src), "--out", str(dst)],
                       check=True, capture_output=True)
        if dst.stat().st_size <= alvo or q <= 46:
            break
        q -= 6


CENAS_N = ("estudio", "antes", "solucion", "detalle", "uso")


def chaves_usadas():
    ks = set()
    for s_ in SLIDES:
        ks.update(s_["img"] if isinstance(s_["img"], list) else [s_["img"]])
    for c in PJ["cantos"]:
        if c.get("cena"):
            ks.add(c["cena"])
    for p in PJ["produtos"]:
        ks.update(p.get("imagens", []))
        ks.update(k for k, _ in norm_cenas(p.get("cena")))
        if p.get("estudio"):
            ks.add(p["estudio"])
        if p.get("slug_img"):
            ks.update(f'n-{p["slug_img"]}-{t}' for t in CENAS_N)
        ks.update(v for v in (p.get("banners") or {}).values() if v)
    ks.update(["tabla-1", "tabla-2", "tabla-3", "tabla-4", "cubos-1", "cubos-2", "cubos-3"] + [f"soporte-{i}" for i in range(1, 6)])
    return {k for k in ks if not k.startswith(PROIBIDAS)}


def imagens():
    SAIDA.mkdir(exist_ok=True)
    usados = set()
    meu = Path(__file__).stat().st_mtime
    for nome in sorted(chaves_usadas()):
        f = ARTE / f"{nome}.jpg"
        if not f.exists():
            continue
        dst = SAIDA / f"{nome}.jpg"
        lado = 1600 if nome.startswith("banner") or (nome.startswith("n-") and not nome.endswith("-estudio")) else 1000
        if not dst.exists() or dst.stat().st_mtime < max(f.stat().st_mtime, meu):
            comprime(f, dst, lado)
        usados.add(dst.name)
        IMGS[nome] = f"img/{dst.name}"
    for pid, pasta in {"tabla": "Tabla-Flexiones", "cubos": "Juego-Cubos-Emociones", "soporte": "Soporte-Tablet-Carro"}.items():
        src = REAIS / pasta / "foto.jpg"
        if src.exists():
            dst = SAIDA / f"real-{pid}.jpg"
            if not dst.exists() or dst.stat().st_mtime < meu:
                comprime(src, dst, 480, 90_000)
            usados.add(dst.name)
            IMGS[f"real-{pid}"] = f"img/{dst.name}"
    for f in SAIDA.iterdir():
        if f.name not in usados:
            f.unlink()


imagens()

# largura e altura reais de cada imagem servida (evita pulo de layout; vão em todo <img>)
DIM = {}
_sips = subprocess.run(["sips", "-g", "pixelWidth", "-g", "pixelHeight", *sorted(str(SAIDA / f) for f in {Path(v).name for v in IMGS.values()})],
                       capture_output=True, text=True).stdout
_atual = None
for _l in _sips.splitlines():
    if not _l.startswith(" "):
        _atual = "img/" + Path(_l.strip()).name
        DIM[_atual] = [0, 0]
    elif "pixelWidth" in _l:
        DIM[_atual][0] = int(_l.split(":")[1])
    elif "pixelHeight" in _l:
        DIM[_atual][1] = int(_l.split(":")[1])

# ------------------------------------------------------------------ ícones
IC = {
    "busca": '<circle cx="11" cy="11" r="6.5"/><path d="M16 16l4.5 4.5"/>',
    "carro": '<path d="M3 4h2.2l2.3 11h10.8l2-8H6.4"/><circle cx="9.5" cy="19" r="1.4"/><circle cx="17" cy="19" r="1.4"/>',
    "pin": '<path d="M12 21s-6.5-6.2-6.5-11A6.5 6.5 0 0 1 18.5 10c0 4.8-6.5 11-6.5 11z"/><circle cx="12" cy="10" r="2.3"/>',
    "chat": '<path d="M4 18.5l1.3-3.6A7.5 7.5 0 1 1 9 18.7z"/><path d="M9 10.5h6M9 13.5h4"/>',
    "camion": '<path d="M2.5 6.5h11v9h-11zM13.5 9.5h4l3 3v3h-7"/><circle cx="6.5" cy="17.5" r="1.8"/><circle cx="17" cy="17.5" r="1.8"/>',
    "mano": '<path d="M3 13.5h3.5l3.5 2.2h4.5a1.6 1.6 0 0 0 0-3.2H11"/><path d="M6.5 13.5V20H3"/><path d="M14.5 15.7l4.6-2.6a1.6 1.6 0 0 1 2 2.4L15 20H9"/><rect x="10" y="3.5" width="8" height="6" rx="1.2"/><circle cx="14" cy="6.5" r="1.2"/>',
    "check": '<path d="M5 12.5l4.5 4.5L19 7.5"/>',
    "caja": '<path d="M3.5 7.5L12 3.5l8.5 4v9L12 20.5l-8.5-4z"/><path d="M3.5 7.5L12 11.5l8.5-4M12 11.5v9"/>',
    "izq": '<path d="M14.5 5.5L8 12l6.5 6.5"/>',
    "der": '<path d="M9.5 5.5L16 12l-6.5 6.5"/>',
    "x": '<path d="M6 6l12 12M18 6L6 18"/>',
    "mas": '<path d="M12 5v14M5 12h14"/>',
    "menos": '<path d="M5 12h14"/>',
    "flecha": '<path d="M5 12h14M13 6l6 6-6 6"/>',
    "menu": '<path d="M4 7h16M4 12h16M4 17h16"/>',
    "abajo": '<path d="M6 9.5l6 6 6-6"/>',
    "reloj": '<circle cx="12" cy="12" r="8"/><path d="M12 7.5V12l3 2"/>',
    "campana": '<path d="M5 17.5h14"/><path d="M6.5 17.5a5.5 5.5 0 0 1 11 0"/><path d="M12 9.5V7.5M10.5 7.5h3"/><path d="M3.5 20h17"/>',
    "lista": '<path d="M9 6.5h11M9 12h11M9 17.5h11"/><path d="M4 6.5l1 1 1.8-2M4 12l1 1 1.8-2M4 17.5l1 1 1.8-2"/>',
    "regla": '<path d="M3 15.5L15.5 3l5.5 5.5L8.5 21z"/><path d="M7 11.5l2 2M10 8.5l1.5 1.5M13 5.5l2 2"/>',
    "tablet": '<rect x="5" y="3" width="14" height="18" rx="2"/><path d="M10.5 18h3"/>',
    "pesa": '<path d="M6.5 8v8M17.5 8v8M3.5 10v4M20.5 10v4M6.5 12h11"/>',
    "dados": '<rect x="3.5" y="8" width="9" height="9" rx="2"/><rect x="11.5" y="4" width="9" height="9" rx="2"/><circle cx="6.5" cy="11" r=".6"/><circle cx="9.5" cy="14" r=".6"/><circle cx="16" cy="8.5" r=".6"/>',
    "auto": '<path d="M4 15.5V12l2-4.5h12l2 4.5v3.5z"/><path d="M4 12h16"/><circle cx="7.5" cy="16.5" r="1.6"/><circle cx="16.5" cy="16.5" r="1.6"/>',
    "casa": '<path d="M4 11l8-6.5 8 6.5V20H4z"/><path d="M10 20v-5h4v5"/>',
    "olla": '<path d="M4 10h16v6a4 4 0 0 1-4 4H8a4 4 0 0 1-4-4z"/><path d="M2.5 10h19M9 6.5c0-1 .8-2 1.5-2M13.5 6.5c0-1 .8-2 1.5-2"/>',
    "ducha": '<path d="M5 20V8a4 4 0 0 1 4-4h1a4 4 0 0 1 4 4"/><path d="M10.5 8h7l-1 3h-5z"/><path d="M12 14v1.5M14 14v2.5M16 14v1.5"/>',
    "luna": '<path d="M19 14.5A7.5 7.5 0 0 1 9.5 5a7.5 7.5 0 1 0 9.5 9.5z"/>',
    "huella": '<circle cx="7" cy="10" r="1.8"/><circle cx="10.5" cy="6.5" r="1.8"/><circle cx="14.5" cy="6.5" r="1.8"/><circle cx="18" cy="10" r="1.8"/><path d="M8.5 17.5c0-3 2-5.5 4-5.5s4 2.5 4 5.5c0 1.5-1.5 2-2.5 1.5l-1.5-.6-1.5.6c-1 .5-2.5 0-2.5-1.5z"/>',
    "sol": '<circle cx="12" cy="12" r="3.8"/><path d="M12 3v2M12 19v2M3 12h2M19 12h2M5.6 5.6L7 7M17 17l1.4 1.4M5.6 18.4L7 17M17 7l1.4-1.4"/>',
    "escudo": '<path d="M12 3.5l7 2.5v5.5c0 4.5-3 7.5-7 9-4-1.5-7-4.5-7-9V6z"/><path d="M9 12l2 2 4-4"/>',
    "play": '<path d="M8 5.5v13l10-6.5z"/>',
    "pausa": '<path d="M8 5.5v13M16 5.5v13"/>',
    "reinicia": '<path d="M5 12a7 7 0 1 0 2.2-5.1"/><path d="M4.5 4.5v4h4"/>',
    "gira": '<path d="M19 12a7 7 0 1 1-2.2-5.1"/><path d="M19.5 4.5v4h-4"/>',
    "sonido": '<path d="M4 9.5h3.5L12 6v12l-4.5-3.5H4z"/><path d="M15.5 9a4 4 0 0 1 0 6M18 7a7 7 0 0 1 0 10"/>',
    "mudo": '<path d="M4 9.5h3.5L12 6v12l-4.5-3.5H4z"/><path d="M16 9.5l5 5M21 9.5l-5 5"/>',
    "info": '<circle cx="12" cy="12" r="8.5"/><path d="M12 11v5.5M12 7.8v.4"/>',
    "usuario": '<circle cx="12" cy="8.5" r="3.8"/><path d="M4.5 20a7.5 7.5 0 0 1 15 0"/>',
    "nota": '<path d="M5 4h10l4 4v12H5z"/><path d="M14.5 4v4.5H19M8.5 12.5h7M8.5 16h5"/>',
    "llave": '<path d="M14.5 4.5a4.5 4.5 0 0 0-4.2 6.1L4 16.9V20h3.1l6.3-6.3a4.5 4.5 0 0 0 5.9-5.6l-2.6 2.6-2.4-.6-.6-2.4z"/>',
    "maleta": '<rect x="3.5" y="7.5" width="17" height="12" rx="2"/><path d="M9 7.5V5.5a1.5 1.5 0 0 1 1.5-1.5h3A1.5 1.5 0 0 1 15 5.5v2M3.5 12.5h17"/>',
    "foto": '<rect x="3.5" y="6" width="17" height="13" rx="2"/><circle cx="12" cy="12.5" r="3.5"/><path d="M8.5 6l1.5-2h4l1.5 2"/>',
    "brujula": '<circle cx="12" cy="12" r="8.5"/><path d="M15.5 8.5l-2 5-5 2 2-5z"/>',
    "gota": '<path d="M12 3.5s6 6.6 6 11a6 6 0 0 1-12 0c0-4.4 6-11 6-11z"/><path d="M9.5 15a2.5 2.5 0 0 0 2.5 2.5"/>',
    "hoja": '<path d="M5 19c0-8 5-13.5 14-14-.5 9-6 14-14 14z"/><path d="M5 19l7-7"/>',
    "chispa": '<path d="M12 3.5l1.8 5.2 5.2 1.8-5.2 1.8L12 17.5l-1.8-5.2L5 10.5l5.2-1.8z"/><path d="M18.5 16v4M16.5 18h4"/>',
    "capas": '<path d="M12 4l8.5 4.5L12 13 3.5 8.5z"/><path d="M3.5 12.5L12 17l8.5-4.5M3.5 16.5L12 21l8.5-4.5"/>',
    "plegar": '<path d="M4 6h7v12H4zM13 6l7 2.5v7L13 18z"/>',
    "iman": '<path d="M6 4v8a6 6 0 0 0 12 0V4h-4v8a2 2 0 0 1-4 0V4z"/><path d="M6 7.5h4M14 7.5h4"/>',
    "tag": '<path d="M3.5 12.5V4h8.5l8.5 8.5-8.5 8.5z"/><circle cx="8" cy="8.5" r="1.4"/>',
    "x2": '<circle cx="12" cy="12" r="8.5"/><path d="M9.5 9.5l5 5M14.5 9.5l-5 5"/>',
}


def ic(nome, cls="ic"):
    return f'<svg class="{cls}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{IC[nome]}</svg>'


# ------------------------------------------------------------------ logotipos
def simbolo_todero(cor="#E4312B", fresta="#F4F1EA", puxador="#FFD21F", fundo_gaveta="#9E1E1A", cls="simb"):
    gavs = {
        "tl": "M22 0H47V47H0V22A22 22 0 0 1 22 0Z",
        "tr": "M53 0H78A22 22 0 0 1 100 22V47H53Z",
        "bl": "M0 53H47V100H22A22 22 0 0 1 0 78Z",
        "br": "M53 53H100V78A22 22 0 0 1 78 100H53Z",
    }
    out = [f'<svg class="{cls} simb-todero" viewBox="-4 -10 112 114" aria-hidden="true">']
    out.append(f'<path d="{gavs["tr"]}" fill="{fundo_gaveta}"/>')
    for k in ["tl", "bl", "br"]:
        out.append(f'<path class="gav gav-{k}" d="{gavs[k]}" fill="{cor}"/>')
    out.append(f'<g class="gav gav-tr puxada"><path d="{gavs["tr"]}" fill="{cor}"/><path d="M68 21H86" stroke="{puxador}" stroke-width="6" stroke-linecap="round"/></g>')
    out.append("</svg>")
    return "".join(out)


def simbolo_aninhado(cor, fresta, puxador, fundo_gaveta, x, y, lado):
    """O símbolo das 4 gavetas dentro da palavra, no lugar do «o». Mesmo desenho (unidades 0–100) e as mesmas classes
    da animação da gaveta (.simb-todero .gav-tr)."""
    gavs = {
        "tl": "M22 0H47V47H0V22A22 22 0 0 1 22 0Z",
        "tr": "M53 0H78A22 22 0 0 1 100 22V47H53Z",
        "bl": "M0 53H47V100H22A22 22 0 0 1 0 78Z",
        "br": "M53 53H100V78A22 22 0 0 1 78 100H53Z",
    }
    out = [f'<svg class="simb-todero" x="{x}" y="{y}" width="{lado}" height="{lado}" viewBox="0 0 100 100" overflow="visible">']
    out.append(f'<path d="{gavs["tr"]}" fill="{fundo_gaveta}"/>')
    for k in ["tl", "bl", "br"]:
        out.append(f'<path class="gav gav-{k}" d="{gavs[k]}" fill="{cor}"/>')
    out.append(f'<g class="gav gav-tr puxada"><path d="{gavs["tr"]}" fill="{cor}"/><path d="M66 22H86" stroke="{puxador}" stroke-width="9" stroke-linecap="round"/></g>')
    out.append("</svg>")
    return "".join(out)


# Letras desenhadas (sem fonte): caixa baixa estreita e pesada, cantos externos redondos como o símbolo,
# miolos retos. x-altura 18–60, ascendente em 0, traço 12. O «o» de «t·o·dero» é o próprio móvel de gavetas.
TODERO_LETRAS = (
    "M6 5L18 1V18H28V29H18V47Q18 49 20 49H28V60H16Q6 60 6 50V29H0V18H6Z"          # t
    "M108 0H120V60H92Q82 60 82 50V28Q82 18 92 18H108ZM94 30V48H108V30Z"          # d
    "M136 18H154Q164 18 164 28V43H138V50H164V60H136Q126 60 126 50V28Q126 18 136 18ZM138 29V36H152V29Z"  # e
    "M170 60V28Q170 18 180 18H198V30H182V60Z"                                     # r
    "M212 18H230Q240 18 240 28V50Q240 60 230 60H212Q202 60 202 50V28Q202 18 212 18ZM214 30V48H228V30Z"  # o
)


def logo_todero(var="claro"):
    # claro: sobre Papel · neg: sobre Rojo Caja · escuro: sobre Grafito
    if var == "neg":
        tinta, gav, fundo_gav, ponto = "#FFFFFF", "#FFFFFF", "#B8221D", "#FFD21F"
    elif var == "escuro":
        tinta, gav, fundo_gav, ponto = "#F4F1EA", "#E4312B", "#7E1814", "#FFD21F"
    else:
        tinta, gav, fundo_gav, ponto = "#17181C", "#E4312B", "#9E1E1A", "#FFD21F"
    return (f'<span class="logo logo-todero" role="img" aria-label="todero"><svg class="palavra" viewBox="-1 -10 262 72" aria-hidden="true">'
            f'<path fill="{tinta}" fill-rule="evenodd" d="{TODERO_LETRAS}"/>'
            f'{simbolo_aninhado(gav, "", ponto, fundo_gav, 34, 18, 42)}'
            f'<rect x="246" y="48" width="12" height="12" rx="2" fill="{ponto}"/></svg></span>')


def logo_atino(var="claro"):
    # Traço único de 9 com pontas redondas; «ı» sem ponto: o ponto Coral caiu dentro do aro do «o», com o rastro pontilhado.
    if var == "neg":
        tinta, aro, ponto, rastro = "#FFFFFF", "#FFFFFF", "#FF4B33", "rgba(255,255,255,.6)"
    elif var == "escuro":
        tinta, aro, ponto, rastro = "#F7F6FB", "#ECE9FF", "#FF4B33", "rgba(236,233,255,.55)"
    else:
        tinta, aro, ponto, rastro = "#3B24D6", "#3B24D6", "#FF4B33", "rgba(59,36,214,.5)"
    letras = ("M30 38A13 13 0 1 1 4 38A13 13 0 1 1 30 38ZM30 25V51"   # a
              "M46 14V43Q46 51 54 51M39 25H55"                          # t
              "M68 25V51"                                               # ı
              "M82 25V51M82 38A13 13 0 0 1 108 38V51")                  # n
    return (f'<span class="logo logo-atino" role="img" aria-label="atino"><svg class="palavra" viewBox="-1 2 158 56" aria-hidden="true">'
            f'<path d="{letras}" fill="none" stroke="{tinta}" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<path d="M68 12Q98 -4 126 20" fill="none" stroke="{rastro}" stroke-width="3" stroke-dasharray="0.1 6" stroke-linecap="round"/>'
            f'<circle cx="135" cy="38" r="13" fill="none" stroke="{aro}" stroke-width="9"/>'
            f'<circle cx="137.5" cy="36" r="5" fill="{ponto}"/></svg></span>')


def logo_sirve(var="claro"):
    # Letras largas de traço reto (ponta cortada); o «v» é o visto, que sobe acima da altura das letras.
    if var == "neg":
        tinta, visto = "#FFFFFF", "#FFE14D"
    elif var == "escuro":
        tinta, visto = "#F5F6F1", "#35D07F"
    else:
        tinta, visto = "#0F1F17", "#0E9F5A"
    letras = ("M27 25.5H12A11.5 5.75 0 0 0 12 37H17A11.5 5.75 0 0 1 17 48.5H1"   # s
              "M40 21V53"                                                     # i
              "M54 21V53M54 37Q54 25.5 66 25.5H73"                            # r
              "M112 37H140A14 11.5 0 1 0 135.7 44.4")                         # e
    return (f'<span class="logo logo-sirve" role="img" aria-label="sirve"><svg class="palavra" viewBox="-1 4 146 52" aria-hidden="true">'
            f'<path d="{letras}" fill="none" stroke="{tinta}" stroke-width="9.5" stroke-linecap="butt" stroke-linejoin="miter"/>'
            f'<rect x="35.25" y="8" width="9.5" height="9.5" fill="{tinta}"/>'
            f'<path d="M79 36L89.5 48L108 9" fill="none" stroke="{visto}" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/></svg></span>')


LOGO_DESC = {
    "todero": "Desenhado, sem fonte: letras próprias em caixa baixa, estreitas e pesadas, com os cantos de fora arredondados como o símbolo e os miolos retos. O «o» de «todero» é o próprio móvel de 4 gavetas, com a de cima à direita puxada e o puxador Amarillo Cinta; o ponto final é uma gaveta amarela. Versão reduzida: só o móvel (favicon, selo do pacote). SVG em curvas, 3 versões (claro, sobre vermelho, escuro).",
    "atino": "Desenhado, sem fonte: traço único redondo. O «ı» não tem ponto: o ponto Coral está dentro do aro do «o», e um rastro pontilhado mostra o caminho. SVG em curvas, 3 versões.",
    "sirve": "Desenhado, sem fonte: letras largas de traço reto. O «v» é um visto Verde Sí que sobe acima da altura das letras. SVG em curvas, 3 versões.",
}


def icone(mid):
    if mid == "todero":
        return simbolo_todero(cls="icone")
    if mid == "atino":
        return ('<svg class="icone" viewBox="0 0 100 100" aria-hidden="true"><rect width="100" height="100" rx="24" fill="#3B24D6"/>'
                '<path d="M22 70Q30 40 44 46" fill="none" stroke="rgba(255,255,255,.55)" stroke-width="3" stroke-dasharray="1 6" stroke-linecap="round"/>'
                '<circle cx="56" cy="52" r="22" fill="none" stroke="#fff" stroke-width="12"/><circle cx="60" cy="49" r="7.5" fill="#FF4B33"/></svg>')
    return ('<svg class="icone" viewBox="0 0 100 100" aria-hidden="true"><rect width="100" height="100" rx="24" fill="#0E9F5A"/>'
            '<path d="M27 52L44 68L76 22" fill="none" stroke="#fff" stroke-width="12" stroke-linecap="round" stroke-linejoin="round"/></svg>')


LOGOS = {"todero": logo_todero, "atino": logo_atino, "sirve": logo_sirve}


def logos_marca(var):
    return "".join(f'<span class="so-{mid}">{fn(var)}</span>' for mid, fn in LOGOS.items())



# ------------------------------------------------------------------ catálogo (tudo sai de produtos.json)
SEM_PESSOA = {"tabla-4", "cubos-2", "soporte-2"}


def margem(preco, custo, frete):
    """Fórmula do BRIEF: otimista 75% entregues (recusa = 1 frete); conservadora 60% (recusa = 2 fretes); teto de mídia = 70% da conservadora."""
    otim = 0.75 * (preco - custo) - frete
    cons = 0.6 * (preco - custo) - 1.4 * frete
    return round(cons), round(max(cons, 0) * 0.7), round(otim)


CANTO_DEF = {c["id"]: c for c in PJ["cantos"]}
ESTUDIOS = {p["estudio"] for p in PJ["produtos"] if p.get("estudio")}


def eh_estudio(k):
    return k.startswith("vit3-") or k.endswith("-estudio") or k in ESTUDIOS


def chave_n(p, tipo):
    """Imagem do molde drop: n-<slug>-<tipo>, ou a chave explícita em «banners» (especiais)."""
    bn = p.get("banners") or {}
    if tipo in bn:
        return bn[tipo] if bn[tipo] in IMGS else None
    if p.get("slug_img"):
        k = f'n-{p["slug_img"]}-{tipo}'
        return k if k in IMGS else None
    return None


def txt_de(p, campo):
    v = p.get(campo) or {}
    return v.get("tit", ""), v.get("txt", "")


PRODS = []
FORA = []
_forn = {}
for bruto in PJ["produtos"]:
    if not re.fullmatch(r"[a-z0-9-]+", bruto["id"]):
        raise SystemExit(f"id inválido em produtos.json: {bruto['id']}")
    p = dict(bruto)
    p["bn"] = {"problema": chave_n(p, "antes") if not p.get("banners") else chave_n(p, "problema"),
               "solucion": chave_n(p, "solucion"), "detalle": chave_n(p, "detalle")}
    if p.get("imagens"):  # especiais: galeria própria
        cenas = [(k, leg) for k, leg in norm_cenas(p.get("cena")) if k in IMGS]
        pedidas = p["imagens"]
    else:
        est = p.get("estudio") if p.get("estudio") in IMGS else chave_n(p, "estudio")
        # revisão 2 (I2): galeria = estúdio, solução, detalhe (+ «uso» quando existir). A cena «antes» não mostra o produto: só banner.
        uso = chave_n(p, "uso")
        cenas = [(p["bn"][t], limpo(txt_de(p, c)[0])) for t, c in (("solucion", "banner_solucion"), ("detalle", "detalle")) if p["bn"][t]]
        # revisão 3b: a cena «uso» (5ª) não entra na galeria; vai para o banner da solução e o fecho
        pedidas = ([est] if est else []) + [k for k, _ in cenas]
    fotos = list(dict.fromkeys(k for k in pedidas if k and k in IMGS))
    if not fotos or p.get("canto") not in CANTO_DEF:
        FORA.append(p["id"])
        print(f"  (fora da vitrine: {p['id']} — sem nenhuma imagem ainda ou sem canto)")
        continue
    p["cenas"] = cenas
    p["uso"] = chave_n(p, "uso") if not p.get("especial") else None
    p["cena"] = cenas[0][0] if cenas else None
    p["legenda"] = {k: leg for k, leg in cenas if leg}
    p["fotos"] = fotos
    p["img"] = IMGS[fotos[0]]
    seg = p["bn"]["solucion"] if (p["bn"]["solucion"] and p["bn"]["solucion"] != fotos[0]) else (fotos[1] if len(fotos) > 1 else None)
    p["img2"] = IMGS[seg] if seg else None
    ofs = []
    u1 = max(1, int(p["ofertas"][0].get("unidades", 1)))
    p1 = p["ofertas"][0]["preco"]
    for q, o in enumerate(p["ofertas"], 1):
        u = max(1, int(o.get("unidades", 1)))
        k = u / u1
        ofs.append({"q": q, "rotulo": limpo(o["rotulo"]), "rot_conf": o["rotulo"], "curto": limpo(o["rotulo"]).split(" · ")[0],
                    "preco": o["preco"], "unidades": u, "packs": round(k), "cada": round(o["preco"] / u),
                    "por_pack": round(o["preco"] / k), "ahorro": max(0, round(k * p1 - o["preco"]))})
    p["ofs"] = ofs
    p["pre"] = min(max(1, int(p.get("pre", 1))), len(ofs))
    p["preco"] = ofs[0]["preco"]
    n = p.get("notas", {})
    forn = n.get("fornecedor", p["id"])
    _forn.setdefault(forn, len(_forn) + 1)
    p["pac"] = _forn[forn]
    p["canto_nome"] = CANTO_DEF[p["canto"]]["nome"]
    PRODS.append(p)
PID = {p["id"]: p for p in PRODS}
CANTOS = []
for c in PJ["cantos"]:
    itens = [p for p in PRODS if p["canto"] == c["id"]]
    if not itens:
        continue
    c = dict(c)
    c["itens"] = [p["id"] for p in itens]
    c["n"] = len(itens)
    if not (c.get("cena") and c["cena"] in IMGS):  # sem cena própria: a cena «solución» de um produto do canto
        c["cena"] = next((p["bn"]["solucion"] for p in itens if p["bn"]["solucion"] and not p.get("especial")), None)
    c["tem_cena"] = bool(c.get("cena") and c["cena"] in IMGS)
    c["cena_img"] = IMGS[c["cena"]] if c["tem_cena"] else None
    c["foto"] = itens[0]["img"]
    c["cheio"] = len(itens) >= 3  # 3+ produtos: faixa completa na home; 1–2: bloco menor
    c["vis"] = len(itens) >= 2  # revisão 2 (I3): canto de 1 produto não ganha bloco, atalho, menu nem rodapé; a página e a busca seguem
    CANTOS.append(c)
CID = {c["id"]: c for c in CANTOS}
CANTOS_VIS = [c for c in CANTOS if c["vis"]]
CANTOS_SO = [c for c in CANTOS if not c["vis"]]


def amb_de(chave):
    return not eh_estudio(chave) and chave not in SEM_PESSOA


def intercala(ids_por_canto):
    out = []
    while any(ids_por_canto):
        for lst in ids_por_canto:
            if lst:
                out.append(lst.pop(0))
    return out


# Ordem das vitrines: abre com cena de gente/uso e nunca põe duas fotos de estúdio seguidas enquanto houver cena para intercalar
_por_canto = intercala([list(c["itens"]) for c in CANTOS])
_com_cena = [i for i in _por_canto if not eh_estudio(PID[i]["fotos"][0])]
_estudio = [i for i in _por_canto if eh_estudio(PID[i]["fotos"][0])]
ORDEM_MISTA = []
while _com_cena or _estudio:
    if _com_cena:
        ORDEM_MISTA.append(_com_cena.pop(0))
    if _estudio:
        ORDEM_MISTA.append(_estudio.pop(0))


# ------------------------------------------------------------------ peças
def secao_titulo(t, sub="", link="", kicker=""):
    k = f'<span class="kicker">{kicker}</span>' if kicker else ""
    s = f"<p>{sub}</p>" if sub else ""
    return f'<div class="sec-tit">{k}<h2>{t}</h2>{s}{link}</div>'


def ambientacao():
    return '<span class="amb">Foto de ambientación</span>'


def passos_pago():
    passos = [("Pides con tus datos.", "Sin tarjeta y sin pagar nada antes.", "nota"),
              ("Te confirmamos por WhatsApp", "antes de despachar: pedido y dirección.", "chat"),
              ("Recibes y pagas en la puerta.", "En efectivo, al que te entrega.", "mano")]
    lis = "".join(f'<li><span class="pp-n">{i}</span>{ic(icn, "ic pp-ic")}<b>{t}</b><span>{s}</span></li>' for i, (t, s, icn) in enumerate(passos, 1))
    return (f'<div class="pago3"><ol>{lis}</ol><p class="pago-nota">Si tu pedido sale en varios paquetes, llegan por separado y pagas cada uno al recibirlo. '
            f'<a href="#inicio" data-ir="cambios">Cambios</a> <span class="conf" title="fluxo com a transportadora">por confirmar</span></p></div>')


def confianca_cards():
    """Revisão 2 (B1): sem Notas, só o que é verdade hoje. Envío gratis e «Sabes qué llega» (fichas ainda sem dado) ficam nas Notas."""
    its = [("mano", "Pagas al recibir", "No pedimos tarjeta ni pago por adelantado. Pagas cuando el pedido llega a tu puerta.", ""),
           ("chat", "Te confirmamos por WhatsApp", "Antes de despachar te escribimos para confirmar el pedido y la dirección.", ""),
           ("caja", "Un pago por paquete", "Si tu pedido sale en varios paquetes, llegan por separado y pagas cada uno al recibirlo.", ""),
           ("camion", "Envío gratis", "A ciudades principales. [CONFIRMAR cobertura por ciudad]", "so-notas"),
           ("lista", "Sabes qué llega", "Cada ficha dice qué trae la caja y para qué no sirve. [CONFIRMAR fichas com dado do fornecedor]", "so-notas")]
    return "".join(f'<div class="conf-card{" " + x if x else ""}">{ic(icn, "ic cc-ic")}<div><b>{E(t)}</b><span>{conf(tx)}</span></div></div>' for icn, t, tx, x in its)


def seta_pass():
    return (f'<button type="button" class="pass-seta ant" data-pass="-1" aria-label="Anteriores">{ic("izq")}</button>'
            f'<button type="button" class="pass-seta prox" data-pass="1" aria-label="Siguientes">{ic("der")}</button>')


def passarela(atrib):
    return f'<div class="passarela" data-passarela><div class="pass-trilho grade-linha" {atrib}></div>{seta_pass()}</div>'


# ------------------------------------------------------------------ cabeçalho / rodapé
def cabecalho():
    cats = "".join(
        f'<li><a class="mm-cat" href="#canto-{c["id"]}">{ic(c["icone"])}<span><b>{E(c["nome"])}</b><small>{E(c["frase"])}</small></span></a></li>'
        for c in CANTOS_VIS)
    nav = "".join(f'<a href="#canto-{c["id"]}">{E(c["nome"])}</a>' for c in CANTOS_VIS)
    return f'''
<div class="aviso" role="note"><div class="cont aviso-in">
  <span>{ic("mano")}Pagas cuando recibes</span><span class="sep">·</span><span>{ic("chat")}Atención por WhatsApp</span><span class="sep so-notas">·</span><span class="so-notas">{ic("camion")}{ENVIO_NOTAS}</span>
</div></div>
<header class="cab">
  <div class="cont cab-l1">
    <a class="cab-logo" href="#inicio" aria-label="Inicio">{logos_marca("neg")}</a>
    <form class="busca" role="search" autocomplete="off" data-busca>
      <label class="sr" for="q">Buscar en la tienda</label>
      <input id="q" type="search" name="q" placeholder="Busca un producto o lo que quieres resolver…" aria-autocomplete="list" aria-controls="sug" aria-expanded="false">
      <button type="submit" class="busca-btn" aria-label="Buscar">{ic("busca")}</button>
      <div class="sug" id="sug" role="listbox" hidden></div>
    </form>
    <div class="cab-envio">{ic("pin")}<span><small>Envío a</small><b>Tu ciudad</b></span></div>
    <a class="cab-ayuda" href="#inicio" data-ir="pago">{ic("chat")}<span><small>Ayuda por</small><b>WhatsApp</b></span></a>
    <button type="button" class="cab-carro" data-abre-carro aria-label="Abrir carrito">{ic("carro")}<span class="cc-n" data-cc-n>0</span><span class="cc-tx">Carrito</span></button>
  </div>
  <nav class="cont cab-l2" aria-label="Atajos">
    <button type="button" class="nav-cat" data-abre-cats aria-expanded="false" aria-controls="megamenu">{ic("menu")}Categorías{ic("abajo", "ic ic-s")}</button>
    {nav}
    <span class="nav-dir"><a href="#inicio" data-ir="dos">Llevando dos</a><a href="#inicio" data-ir="pago">Cómo se paga</a></span>
  </nav>
  <div class="megamenu" id="megamenu" hidden><div class="cont"><p class="mm-tit">Por rincón de la casa</p><ul>{cats}</ul></div></div>
</header>'''


def rodape():
    cats = "".join(f'<li><a href="#canto-{c["id"]}">{E(c["nome"])}</a></li>' for c in CANTOS_VIS)
    return f'''
<footer class="rodape">
  <div class="cont rod-cols">
    <div><h3>Rincones</h3><ul>{cats}</ul></div>
    <div><h3>Ayuda</h3><ul><li><a href="#inicio" data-ir="pago">Cómo se paga</a></li><li><a href="#inicio" data-ir="pago">Envíos</a> <span class="conf">por confirmar</span></li><li><a href="#inicio" data-ir="cambios">Cambios</a> <span class="conf">por confirmar</span></li><li><a href="#inicio" data-ir="pago">WhatsApp</a> <span class="conf">número por confirmar</span></li></ul></div>
    <div><h3>La empresa</h3><ul><li>Quiénes somos</li><li class="so-notas">Razón social <span class="conf">por confirmar</span></li><li class="so-notas">NIT <span class="conf">por confirmar</span></li><li class="so-notas">Dirección <span class="conf">por confirmar</span></li><li class="so-notas">Correo <span class="conf">por confirmar</span></li></ul></div>
    <div><h3>Legal</h3><ul><li>Términos y condiciones</li><li>Tratamiento de datos personales</li><li>Derecho de retracto</li><li>Superintendencia de Industria y Comercio</li></ul></div>
  </div>
  <div class="cont rod-fim">
    <span class="rod-logo">{logos_marca("escuro")}</span>
    <p><b data-mk="slogan">{E(MARCAS["todero"]["slogan"])}</b> <span data-mk="apoio">{E(MARCAS["todero"]["frase_apoio"])}</span></p>
    <small>© 2026 · Vista previa de estudio. Precios en pesos colombianos (COP).</small>
  </div>
</footer>'''


# ------------------------------------------------------------------ home
def alvo_attrs(alvo):
    if alvo == "pago":
        return 'href="#inicio" data-ir="pago"'
    return f'href="#{alvo}"'


SLIDES_TAGS, SLIDES_OK = [], []


def home():
    SLIDES_TAGS.clear()
    bans = HOME["banners"]
    slides = []
    for s in SLIDES:
        k_img = next((k for k in (s["img"] if isinstance(s["img"], list) else [s["img"]]) if k in IMGS), None)
        if not k_img:
            continue
        s = dict(s, img=k_img)
        alvo = s["alvo"]
        if alvo.startswith("canto-") and alvo[6:] not in CID:
            continue
        if alvo.startswith("p-") and alvo[2:] not in PID:
            continue
        tit, sub, cta = s.get("tit"), s.get("sub"), s.get("cta")
        if "json" in s:
            b = bans[s["json"]]
            tit, sub, cta = b["titulo"], b["sub"], b["cta"]
        # «Envío gratis» só volta a ser afirmado quando a cobertura estiver fechada (I10)
        sub = re.sub(r"\s*Env[ií]o gratis\.?", "", sub).strip()
        cls = "sl-pago" if alvo == "pago" else ("sl-prod" if alvo.startswith("p-") else "sl-cat")
        carga = "eager" if not slides else "lazy"
        amb = ambientacao() if alvo != "pago" else ""
        SLIDES_TAGS.append((s["tag"], alvo))
        slides.append(f'''<div class="slide {cls}" role="group" aria-roledescription="banner">
  <img src="{IMGS[s["img"]]}" alt="{E(s["tag"])}: {E(tit)}" loading="{carga}" draggable="false">
  <div class="sl-tx"><span class="sl-tag">{E(s["tag"])}</span><h2>{E(tit)}</h2><p>{conf(sub)}</p>
  <a class="btn btn-acao" {alvo_attrs(alvo)}>{E(cta)}{ic("flecha")}</a></div>{amb}</div>''')
    n = len(slides)
    SLIDES_OK[:] = [x for x in SLIDES_TAGS]
    slides_html = "".join(sl.replace('aria-roledescription="banner"', f'aria-roledescription="banner" aria-label="{i + 1} de {n}"') for i, sl in enumerate(slides))
    pontos = "".join(f'<button type="button" class="ponto" data-ir-slide="{i}" aria-label="Banner {i + 1}"></button>' for i in range(n))

    atal = "".join(
        f'<li><a class="atalho" href="#canto-{c["id"]}"><span class="at-circ"><img src="{c["foto"]}" alt="" loading="lazy"></span>'
        f'<span class="at-nome">{E(c["nome"])}</span></a></li>' for c in CANTOS_VIS)

    # «¿Qué quieres resolver hoy?»: o antes e o depois do mesmo produto (imagens -antes e -solucion); a solução entra em diagonal
    resol = []
    for pid in ORDEM_MISTA:
        p = PID[pid]
        a_, s_ = p["bn"]["problema"], p["bn"]["solucion"]
        if not (a_ and s_) or p.get("especial"):
            continue
        resol.append(f'''<a class="resolver-t ad" href="#p-{pid}"><span class="ad-a"><img src="{IMGS[a_]}" alt="" loading="lazy"></span><span class="ad-s"><img src="{IMGS[s_]}" alt="" loading="lazy"></span>
<span class="ad-rot ad-rot-a">Antes</span><span class="ad-rot ad-rot-s">Después</span>{ambientacao()}<span class="rt-tx"><b>{E(p["problema_corto"])}</b><span>{E(p["nome"])} · {pesos(p["preco"])}{ic("flecha")}</span></span></a>''')
    for pid in [i for i in ("soporte", "tabla", "cubos") if i in PID]:  # os 3 de página especial fecham a faixa com a cena deles
        p = PID[pid]
        if p["cena"]:
            resol.append(f'<a class="resolver-t" href="#p-{pid}"><img src="{IMGS[p["cena"]]}" alt="" loading="lazy">{ambientacao()}<span class="rt-tx"><b>{E(p["problema_corto"])}</b><span>{E(p["nome"])}{ic("flecha")}</span></span></a>')

    dos = []
    for pid in ORDEM_MISTA:
        p = PID[pid]
        multi = [o for o in p["ofs"] if o["unidades"] > 1]
        if len(p["ofs"]) < 2 or not multi:
            continue
        o2 = p["ofs"][1]
        dos.append(f'''<a class="dos-card" href="#p-{pid}"><img src="{p["img"]}" alt="" loading="lazy"><span class="dos-tx"><small>{E(p["canto_nome"])}</small><b>{E(p["nome"])}</b>
<span class="dos-cuenta"><span>{E(o2["curto"])}: <strong>{pesos(o2["preco"])}</strong></span><span class="dos-cada">Ahorras {pesos(o2["ahorro"])} frente a llevar uno</span></span>
<span class="dos-uno">{E(p["ofs"][0]["curto"])}: {pesos(p["ofs"][0]["preco"])}</span><span class="btn btn-sec btn-s">Ver la oferta{ic("flecha")}</span></span></a>''')
    dos = dos[:8]

    # Canto com 3+ produtos: faixa completa (largura toda). Com 1–2: bloco menor, meia largura.
    # Sem cena: o painel é a cor do canto (ou, com 3+, uma composição dos produtos); nunca a mesma foto do produto duas vezes.
    blocos = []
    ordem_cantos = [c for c in CANTOS_VIS if c["cheio"]] + [c for c in CANTOS_VIS if not c["cheio"]]
    minis = [c for c in ordem_cantos if not c["cheio"]]
    for c in ordem_cantos:
        tam = "cb-faixa" if c["cheio"] else "cb-menor"
        if c is (minis[-1] if minis else None) and len(minis) % 2:
            tam += " cb-so"
        if c["tem_cena"]:
            fundo = f'<img src="{c["cena_img"]}" alt="" loading="lazy">{ambientacao()}'
        elif c["cheio"]:
            fundo = '<span class="cb-comp">' + "".join(f'<img src="{PID[i]["img"]}" alt="" loading="lazy">' for i in c["itens"][:3]) + "</span>"
        else:
            fundo = f'<span class="cb-marca" aria-hidden="true">{ic(c["icone"])}</span>'
        cls = "" if c["tem_cena"] else " sem-cena"
        lista = f'<div class="cb-lista" data-lista-mini="{",".join(c["itens"])}"></div>' if not c["cheio"] else \
            f'<div class="cb-lista cb-cards"><div class="pass-trilho grade-linha" data-lista="{",".join(c["itens"])}"></div></div>'
        blocos.append(f'''<section class="canto-b {tam}{cls}" style="--c-capa:{c["cor"]["capa"]};--c-hi:{c["cor"]["hi"]}">
  <a class="cb-capa" href="#canto-{c["id"]}">{fundo}<span class="cb-tx">{ic(c["icone"], "ic cb-ic")}<b>{E(c["nome"])}</b><span>{E(c["frase"])}</span><span class="cb-ver">Ver el rincón{ic("flecha", "ic ic-s")}</span></span></a>
  {lista}
</section>''')

    casa = [c for c in CANTOS_VIS if c["id"] in ("cocina", "bano", "lavanderia", "herramientas", "patio", "mascotas")]
    casa_ids = [i for i in ORDEM_MISTA if PID[i]["canto"] in {c["id"] for c in casa}]
    abas = [("Todo", casa_ids)] + [(c["nome"], c["itens"]) for c in casa]
    abas_html = "".join(f'<button type="button" role="tab" class="aba{" on" if i == 0 else ""}" aria-selected="{"true" if i == 0 else "false"}" data-aba-casa="{",".join(ids)}">{E(nm)}</button>' for i, (nm, ids) in enumerate(abas))

    return f'''
<section class="rota" data-rota="inicio" id="r-inicio" aria-label="Inicio">
  <div class="topo-grad"></div>
  <div class="resultados cont" data-resultados hidden>
    <div class="res-cab"><div><h2 data-res-tit>Resultados</h2><p data-res-sub></p></div><button type="button" class="btn btn-sec btn-s" data-res-limpa>{ic("x")}Volver al inicio</button></div>
    <div class="grade" data-res-grade></div>
  </div>
  <div class="cont car-wrap">
    <div class="carrossel" data-carrossel aria-roledescription="carrusel" aria-label="Campañas">
      <div class="car-trilho">{slides_html}</div>
      <button type="button" class="car-seta car-ant" data-car="-1" aria-label="Banner anterior">{ic("izq")}</button>
      <button type="button" class="car-seta car-prox" data-car="1" aria-label="Banner siguiente">{ic("der")}</button>
      <div class="car-pontos">{pontos}</div>
    </div>
    <div class="conf-cards">{confianca_cards()}</div>
  </div>

  <section class="cont bloco atalhos-b" aria-label="Rincones de la casa">
    <ul class="atalhos" style="--n:{len(CANTOS_VIS)}">{atal}</ul>
  </section>

  <section class="cont bloco" aria-labelledby="t-resolver">
    <div class="sec-tit"><h2 id="t-resolver">¿Qué quieres resolver hoy?</h2><p>Empieza por el problema. Te mostramos lo que lo resuelve.</p></div>
    <div class="passarela" data-passarela><div class="pass-trilho resolver">{"".join(resol)}</div>{seta_pass()}</div>
  </section>

  <section class="cont bloco">
    {secao_titulo("Elegidos de la semana", "Lo que estamos recomendando ahora, de todos los rincones.")}
    {passarela('data-lista="' + ",".join(ORDEM_MISTA) + '"')}
  </section>

  <section class="cont bloco" id="b-dos" data-ancora="dos">
    {secao_titulo("Llevando dos sale mejor", "El precio por unidad baja cuando llevas más. La cuenta está a la vista.")}
    <div class="dos">{"".join(dos)}</div>
  </section>

  <div class="cont cantos-home">
    <div class="sec-tit"><h2>Por rincón de la casa</h2><p>Cada rincón, sus problemas y lo que los resuelve.</p></div>
    <div class="cantos-grade">{"".join(blocos)}</div>
  </div>

  <section class="cont bloco uni-casa">
    {secao_titulo("Para la casa", " · ".join(c["nome"] for c in casa))}
    <div class="abas-casa" role="tablist" aria-label="Filtrar">{abas_html}</div>
    <div class="grade" data-lista="{",".join(casa_ids)}" data-casa-grade></div>
  </section>

  <section class="cont bloco" id="b-menos" data-ancora="menos">
    {secao_titulo("Hasta $120.000", "Soluciones que no pasan de ciento veinte mil.")}
    {passarela('data-lista-preco="120000"')}
  </section>

  <section class="pago-faixa" id="b-pago" data-ancora="pago">
    <div class="cont">
      <div class="sec-tit claro"><h2>Cómo se paga</h2><p>Sin tarjeta. Sin pagar nada antes. Así de simple:</p></div>
      {passos_pago()}
      <div class="cambios" data-ancora="cambios"><h3>Cambios</h3><p>Si llega incompleto, roto, con fallas o diferente a lo que pediste, escríbenos por WhatsApp dentro de los 10 días siguientes a recibirlo y lo resolvemos.<span class="so-notas"> Regra do fornecedor Drop Latam (20/12): 10 dias para produto incompleto, com defeito, quebrado ou diferente; vale para os 6 produtos já conferidos (juego-magnetico, solar, trapero, org-nevera, quitapelos, tabla). O fluxo com a transportadora (quem recolhe, quem paga a volta) ainda precisa ser confirmado. Não usar «garantía». <span class="conf">por confirmar</span></span></p></div>
    </div>
  </section>

  <section class="cont bloco" data-vistos hidden>
    {secao_titulo("Seguiste viendo", "Lo que abriste en esta visita.")}
    <div class="passarela" data-passarela><div class="pass-trilho grade-linha" data-vistos-lista></div></div>
  </section>
</section>'''


# ------------------------------------------------------------------ páginas de canto
def cor_vars(c):
    k = c["cor"]
    bg = k["bg"].lstrip("#")
    r, g, b = (int(bg[i:i + 2], 16) for i in (0, 2, 4))
    escuro = (0.299 * r + 0.587 * g + 0.114 * b) < 110
    return f'--pg-capa:{k["capa"]};--pg-hi:{k["hi"]};--pg-bg:{k["bg"]};--pg-tx:{k["tx"]}', escuro


def pagina_canto(c):
    vars_, escuro = cor_vars(c)
    linhas = []
    for i, pid in enumerate(c["itens"]):
        p = PID[pid]
        cada = f'<small>{pesos(p["ofs"][0]["cada"])} c/u</small>' if p["ofs"][0]["unidades"] > 1 else ""
        linhas.append(f'''<article class="ps-linha">
  <a class="ps-foto" href="#p-{pid}"><img src="{p["img"]}" alt="{E(p["nome"])}" loading="lazy"></a>
  <div class="ps-dor"><span class="ps-rot">El problema</span><p>{frases(p["dor"])[0]}</p></div>
  <span class="ps-seta" aria-hidden="true">{ic("flecha")}</span>
  <div class="ps-sol"><span class="ps-rot">La solución</span><h3><a href="#p-{pid}">{E(p["nome"])}</a></h3><p>{frases(p["solucao"])[0]}</p>
    <div class="ps-pe"><span class="ps-preco">{pesos(p["preco"])} {cada}</span><a class="btn btn-sec btn-s" href="#p-{pid}">Ver producto</a><button type="button" class="btn btn-acao btn-s" data-add="{pid}">{ic("carro")}Agregar</button></div></div>
</article>''')
    outros = "".join(f'<a class="chip-canto" href="#canto-{o["id"]}">{ic(o["icone"])}{E(o["nome"])}</a>' for o in CANTOS_VIS if o["id"] != c["id"])
    n = c["n"]
    cont = f'{n} solución' if n == 1 else f'{n} soluciones'
    if c["tem_cena"]:
        fundo = f'<img src="{c["cena_img"]}" alt="" loading="lazy">{ambientacao()}'
    elif n >= 3:
        fundo = '<span class="cc-comp" aria-hidden="true">' + "".join(f'<img src="{PID[i]["img"]}" alt="" loading="lazy">' for i in c["itens"][:3]) + "</span>"
    else:
        fundo = f'<span class="cc-marca" aria-hidden="true">{ic(c["icone"])}</span>'
    return f'''
<section class="rota canto{" escuro" if escuro else ""}" data-rota="canto-{c["id"]}" id="r-canto-{c["id"]}" hidden aria-label="{E(c["nome"])}" style="{vars_}">
  <div class="canto-capa{" sem-cena" if not c["tem_cena"] else ""}">{fundo}
    <div class="cont cc-in"><nav class="migas" aria-label="Ruta"><a href="#inicio">Inicio</a><span>/</span><span>{E(c["nome"])}</span></nav>
      <span class="cc-ic">{ic(c["icone"])}</span><h1>{E(c["nome"])}</h1><p>{E(c["frase"])}</p><span class="cc-cont">{cont}</span></div></div>
  <div class="cont canto-corpo">
    <div class="sec-tit"><h2>El problema, y lo que lo resuelve</h2><p>Un problema por producto. Sin relleno.</p></div>
    <div class="ps-lista">{"".join(linhas)}</div>
    <div class="outros-cantos"><h3>Otros rincones</h3><div class="chips">{outros}</div></div>
  </div>
</section>'''


# ------------------------------------------------------------------ página de produto (molde único)
DEMO_THUMB = {"tabla": ("pesa", "Elige la zona", "demo-tabla"), "cubos": ("dados", "Juega aquí", "demo-cubos"), "soporte": ("foto", "Más fotos", "demo-soporte")}


def aloca_cenas(p, especial=""):
    """Revisão 3: cada cena aparece no máximo 2 vezes na página (sem Notas). Ordem de prioridade:
    galeria (estúdio, solução, detalhe) → banner do problema → passos (3 cenas diferentes) → banner da solução → banner do detalhe → fecho.
    O que não cabe fica sem foto (banner da solução vira painel na cor do canto; banner do detalhe e foto do fecho saem)."""
    from collections import Counter
    n = Counter()
    def usa(k):
        if k and k in IMGS and n[k] < 2:
            n[k] += 1
            return k
        return None
    for k in p["fotos"]:
        usa(k)
    inv = {v: k for k, v in IMGS.items()}
    for src in re.findall(r'<img src="([^"]+)"', especial or ""):  # o especial (tábua, cubos, suporte) usa fotos próprias: contam também
        if src in inv:
            n[inv[src]] += 1
    a = {"antes": usa(p["bn"]["problema"])}
    pf = p.get("pasos_fotos") or []
    passos = []
    if pf and not p.get("especial") and p.get("pasos"):
        n_vis = sum(1 for t, x in p["pasos"][:3] if not oculto(t, x))
        # 3 passos: estúdio, detalhe, solução; 2 passos: estúdio e solução, e o detalhe fica livre para o banner do detalhe
        cand = ([p["fotos"][0], p["bn"]["detalle"], p["bn"]["solucion"]] if n_vis >= 3 else [p["fotos"][0], p["bn"]["solucion"], p["bn"]["detalle"]]) + [x.get("img") for x in pf]
        vistos = []
        for k in cand:
            if k and k in IMGS and k not in vistos and n[k] < 2:
                vistos.append(k)
        vis_i = [i for i, (t, x) in enumerate(p["pasos"][:3]) if not oculto(t, x)]  # só o passo que o cliente vê leva foto
        if vis_i and len(vistos) >= len(vis_i):
            cortes = [("50% 55%", 1.08), ("45% 45%", 1.2), ("60% 45%", 1.12)]
            passos = [None] * len(p["pasos"])
            for j, (i, k) in enumerate(zip(vis_i, vistos)):
                usa(k)
                passos[i] = {"img": k, "pos": cortes[j][0], "zoom": cortes[j][1]}
    a["passos"] = passos
    a["solucion"] = usa(p.get("uso")) or usa(p["bn"]["solucion"])
    a["detalle"] = usa(p["bn"]["detalle"])
    a["fecho"] = usa(p.get("uso")) or usa(p["bn"]["detalle"]) or usa(p["bn"]["solucion"]) or usa(p["fotos"][0] if p["fotos"] else None)
    p["_cenas"] = a
    return a


def galeria(p):
    slides, thumbs = [], []
    vs = vslot(p, "galeria")  # 20/12 (arquitetura dos concorrentes): o 1º item da galeria é o slot de vídeo 9:16
    if vs:
        slides.append(f'<figure class="gal-sl gal-vid">{vs}</figure>')
        thumbs.append(f'<button type="button" class="gal-th gal-th-vid" data-gal-ir="0" aria-label="Míralo en movimiento"><img src="{IMGS[poster_de(p, "galeria")]}" alt="" loading="lazy">{ic("play", "ic th-play")}</button>')
    base = len(slides)
    # síntese 4 (garimpo 4, item 1): 15 das 22 vitrines abrem com o objeto no ambiente onde resolve o problema.
    # No molde, a 1ª foto da galeria é a cena da solução (produto em uso); o estúdio vem logo depois.
    # O cartão da home, o carrinho e o pedido continuam com a foto de estúdio (p["fotos"] não muda).
    fotos = list(p["fotos"])
    sol = p["bn"]["solucion"]
    if not p.get("especial") and sol in fotos and fotos[0] != sol:
        fotos = [sol] + [k for k in fotos if k != sol]
    for i, k in enumerate(fotos, base):
        carga = "" if i == base else ' loading="lazy"'
        alt = p["legenda"].get(k) or (f'{p["nome"]}, foto del producto' if eh_estudio(k) else f'{p["nome"]} en uso')
        amb = ambientacao() if amb_de(k) else ""
        estudio = " estudio" if eh_estudio(k) else ""
        slides.append(f'<figure class="gal-sl{estudio}"><img src="{IMGS[k]}" alt="{E(alt)}"{carga} draggable="false">{amb}</figure>')
        thumbs.append(f'<button type="button" class="gal-th" data-gal-ir="{i}" aria-label="Foto {i + 1 - base}"><img src="{IMGS[k]}" alt="" loading="lazy"></button>')
    esp = p.get("especial")
    if esp in DEMO_THUMB:
        icn, rot, alvo = DEMO_THUMB[esp]
        thumbs.append(f'<button type="button" class="gal-th gal-demo" data-rola="{alvo}">{ic(icn)}<span>{rot}</span></button>')
    n = len(slides)
    setas = "" if n < 2 else (f'<button type="button" class="gal-seta ant" data-gal="-1" aria-label="Foto anterior">{ic("izq")}</button>'
                              f'<button type="button" class="gal-seta prox" data-gal="1" aria-label="Foto siguiente">{ic("der")}</button>'
                              f'<span class="gal-cont" data-gal-cont>1 / {n}</span>')
    return f'''<div class="galeria" data-galeria>
  <div class="gal-vis"><div class="gal-trilho">{"".join(slides)}</div>{setas}</div>
  <div class="gal-ths">{"".join(thumbs)}</div>
</div>'''


def caixa_compra(p):
    pid = p["id"]
    cards = []
    for o in p["ofs"]:
        sel = " checked" if o["q"] == p["pre"] else ""
        selo = '<span class="of-selo">La cuenta baja</span>' if o["q"] > 1 and o["por_pack"] < p["ofs"][0]["por_pack"] else ""
        cada = (f'<span class="of-cada">{pesos(o["cada"])} c/u · ahorras {pesos(o["ahorro"])}</span>' if o["q"] > 1
                else (f'<span class="of-cada">{pesos(o["cada"])} c/u</span>' if o["unidades"] > 1 else '<span class="of-cada">&nbsp;</span>'))
        cards.append(f'''<label class="of-card"><input type="radio" name="of-{pid}" value="{o["q"]}"{sel}>
<span class="of-radio"></span><span class="of-tx"><b>{conf(o["rot_conf"])}</b>{cada}</span><span class="of-preco">{pesos(o["preco"])}</span>{selo}</label>''')
    o = p["ofs"][p["pre"] - 1]
    cada_txt = (pesos(o["cada"]) + " c/u") if o["unidades"] > 1 else ""
    napa = f'<p class="cp-napa">{ic("nota")}<span><b>Ñapa:</b> {conf(p["napa"])}</span></p>' if p.get("napa") else ""
    legenda = "Elige cuántos" if len(p["ofs"]) > 1 else "Lo que pides"
    return f'''<div class="compra" data-compra="{pid}">
  <a class="cp-cat" href="#canto-{p["canto"]}">{E(p["canto_nome"])}</a>
  <h1 class="cp-nome">{E(p["nome"])}</h1>
  <p class="cp-largo">{conf(p["largo"])}</p>
  <p class="cp-gancho">{conf(p["gancho"])}</p>
  <div class="cp-preco"><span data-cp-preco>{pesos(o["preco"])}</span><small data-cp-cada>{cada_txt}</small>{chip_fornecedor(p)}</div>
  <fieldset class="ofertas" data-ofertas="{pid}"><legend>{legenda}</legend>{"".join(cards)}</fieldset>
  {napa}
  <button type="button" class="btn btn-acao btn-g btn-pulso" data-pedir="{pid}">Pedir y pagar al recibir{ic("flecha")}</button>
  <button type="button" class="link-btn cp-carro" data-carrinho="{pid}">{ic("carro")}Agregar al carrito y seguir viendo</button>
  {cod_mini(p)}
  <ul class="cp-linhas"><li class="so-notas">{ic("camion")}<span>{ENVIO_NOTAS}</span></li></ul>
</div>'''


# «Envío gratis» numa frase só, em todo lugar, e só com Notas ligado até a cobertura fechar (I10)
ENVIO_NOTAS = 'Envío gratis a ciudades principales <span class="conf m" title="cobertura por ciudad">por confirmar</span>'
# Síntese 4 (item 4): o envio tem UMA descrição para o cliente, a mesma na página, no carrinho e no formulário (app.js lê de dados.envio).
# O build falha se o texto do cliente descrever o envio de outro jeito (grátis, expresso, prioritário, prazo em dias).
ENVIO_CLIENTE = "Envío por transportadora"
ENVIO_PLAZO = "El plazo depende de tu ciudad: te lo confirmamos por WhatsApp antes de despachar."



def chip_fornecedor(p):
    st = p.get("status_fornecedor") or (p.get("notas") or {}).get("status")
    if st not in ("igual", "parecido"):
        return ""
    return f'<span class="nota-chip st-{st}" title="Modelo da Drop Latam comparado com o da foto">fornecedor: {st}</span>'


def todo_notas(xs):
    return bool(xs) and all(oculto(x) for x in xs)


def lo_que_si(si, no):
    def caixa(cls, titulo, icn, xs):
        extra = " so-notas" if todo_notas(xs) else ""
        return f'<div class="{cls}{extra}"><h3>{ic(icn)}{titulo}</h3><ul>{"".join(f"<li{cls_n(x)}>{conf(x)}</li>" for x in xs)}</ul></div>'
    um = sum(1 for x in no if not oculto(x)) == 1
    return f'<div class="sino{" um-no" if um else ""}">{caixa("si", "Lo que sí", "check", si)}\n{caixa("no", "Lo que no", "x", no)}</div>'


def faq_item(d):
    corpo, sobra = frases(d["a"])
    sobra = sobra and not so_adia(d["a"])
    cls = "faq-i" if sobra else "faq-i so-notas"
    return f'<details class="{cls}"><summary>{E(d["q"])}{ic("abajo", "ic ic-s")}</summary><p>{corpo}</p></details>'


def faq(itens):
    out = "".join(faq_item(d) for d in itens)
    return f'<div class="faq">{out}</div>'


def ficha(linhas):
    return '<table class="ficha"><tbody>' + "".join(f"<tr{cls_n(a, b)}><th>{E(a)}</th><td>{conf(b)}</td></tr>" for a, b in linhas) + "</tbody></table>"


VIZINHO = {"herramientas": ("patio", "bano", "cocina")}  # roscador de tubo PVC: encanamento do banheiro e da cozinha, mangueira do pátio


def relacionados(p):
    mesmo = [i for i in CID[p["canto"]]["itens"] if i != p["id"]]
    resto = [i for i in ORDEM_MISTA if i not in mesmo and i != p["id"]]
    ids = (mesmo + resto)[:5]
    # revisão 2 (I3): produto de canto solitário aparece nos relacionados dos cantos vizinhos
    extras = [i for c in CANTOS_SO for i in c["itens"] if p["canto"] in VIZINHO.get(c["id"], ()) and i != p["id"]]
    if extras:
        ids = [i for i in ids if i not in extras][:5 - len(extras)] + extras
    sub = f'Primero, lo del rincón {E(p["canto_nome"])}.' if mesmo else "Otras soluciones de la tienda."
    return f'<section class="pg-sec cont rel"><div class="sec-tit"><h2>Súmale algo más</h2><p>{sub}</p></div><div class="grade" data-lista="{",".join(ids)}"></div></section>'


# ------------------------------------------------------------------ molde drop (20/12): banners largos com texto em HTML por cima
def banner(p, tipo):
    """tipo: problema | solucion | detalle. Imagem larga; manchete e texto em HTML (nunca na imagem). Sem imagem: painel na cor do canto."""
    campo = {"problema": "banner_problema", "solucion": "banner_solucion", "detalle": "detalle"}[tipo]
    tit, txt = txt_de(p, campo)
    if not tit:
        return ""
    k = (p.get("_cenas") or {}).get("antes" if tipo == "problema" else tipo, p["bn"][tipo]) if p.get("_cenas") else p["bn"][tipo]
    if tipo == "detalle" and not k:
        return ""
    kicker = {"problema": "El problema", "solucion": "La solución", "detalle": "El detalle"}[tipo]
    fig = (f'<div class="bn-img"><img src="{IMGS[k]}" alt="{E(limpo(tit))}" loading="lazy" data-parallax>{ambientacao() if amb_de(k) else ""}</div>' if k
           else f'<div class="bn-img bn-cor" aria-hidden="true">{ic(CID[p["canto"]]["icone"], "ic bn-marca")}</div>')
    cta = ""
    if tipo == "solucion":
        o = p["ofs"][0]
        cta = f'<div class="bn-cta"><button type="button" class="btn btn-acao" data-abre-pedido="{p["id"]}">Lo quiero{ic("flecha")}</button><span class="bn-preco">Desde {pesos(o["preco"])}</span></div>'
    icn = "x2" if tipo == "problema" else ("check" if tipo == "solucion" else "chispa")
    if tipo == "detalle" and tem_c(txt):  # a legenda do detalhe era a lista do que falta: só a manchete fica
        corpo = f'<p class="so-notas">{conf(txt)}</p>'
    else:
        h, sobra = frases(txt)
        pcls = "" if sobra else ' class="so-notas"'
        corpo = f'<p{pcls}>{h}</p>' if txt else ""
    return f'''<section class="bn bn-{tipo}{"" if k else " sem-img"}" data-revela>
  {fig}
  <div class="cont bn-in"><div class="bn-tx"><span class="bn-kicker">{ic(icn)}{kicker}</span><h2>{conf(tit)}</h2>{corpo}{cta}</div></div>
</section>'''


def tira_oferta(p, qual):
    """Faixa curta de chamada de oferta entre as seções (só conta verdadeira)."""
    btn = ""
    if qual == "kit":
        if len(p["ofs"]) < 2:
            return ""
        o = p["ofs"][1]
        reg = f'{conf(p["regalo"])} ' if p.get("regalo") else ""  # síntese 4 (item 7): jogos em dezembro, o kit de 2 como presente
        txt = f'<b>{E(o["curto"])}: {pesos(o["preco"])}</b><span>{reg}Ahorras {pesos(o["ahorro"])} frente a llevar uno.</span>'
        btn = f'<button type="button" class="btn btn-s tira-btn" data-abre-pedido="{p["id"]}" data-q="{o["q"]}">Lo quiero{ic("flecha", "ic ic-s")}</button>'
    elif qual == "napa":
        if not p.get("napa"):
            return ""
        txt = f'<b>Ñapa con tu pedido</b><span>{conf(p["napa"])}</span>'
    else:
        txt = '<b>Pagas cuando llega.</b><span>Sin tarjeta y sin pagar nada antes. Te confirmamos por WhatsApp.</span>'
        btn = f'<button type="button" class="btn btn-s tira-btn" data-abre-pedido="{p["id"]}">Pedir ahora{ic("flecha", "ic ic-s")}</button>'
    icn = {"kit": "tag", "napa": "nota"}.get(qual, "mano")
    return f'<div class="tira-of tira-{qual}" data-revela><div class="cont tira-in">{ic(icn, "ic tira-ic")}<p>{txt}</p>{btn}</div></div>'


def beneficios(p):
    bs = p.get("beneficios") or []
    if not bs:
        return ""
    lis = "".join(f'<li{cls_n(t, x)} style="--i:{i}"><span class="bf-ic">{ic(icn if icn in IC else "check")}</span><b>{conf(t)}</b><span>{conf(x)}</span></li>' for i, (icn, t, x) in enumerate(bs))
    vis = sum(1 for _, t, x in bs if not oculto(t, x))
    if not vis:
        return f'<section class="pg-sec cont so-notas"><div class="sec-tit"><span class="kicker">Por qué funciona</span><h2>Lo que cambia en tu día</h2></div><ul class="bfs n{len(bs)}" data-revela>{lis}</ul></section>'
    return f'<section class="pg-sec cont"><div class="sec-tit"><span class="kicker">Por qué funciona</span><h2>Lo que cambia en tu día</h2></div><ul class="bfs n{vis}" data-revela>{lis}</ul></section>'


def foto_passo(p, i):
    """20/12: cada passo do «Cómo funciona» com um recorte de uma das nossas cenas (pasos_fotos)."""
    fs = (p.get("_cenas") or {}).get("passos") or []
    if i >= len(fs) or not fs[i] or fs[i].get("img") not in IMGS:
        return ""
    f = fs[i]
    z = float(f.get("zoom", 1) or 1)
    est = f'object-position:{E(f.get("pos", "50% 50%"))};transform:scale({z:g});transform-origin:{E(f.get("pos", "50% 50%"))}'
    k = f["img"]
    return f'<figure class="tp-foto"><img src="{IMGS[k]}" alt="" loading="lazy" style="{est}">{ambientacao() if amb_de(k) else ""}</figure>'


def pasos(p):
    ps = p.get("pasos") or []
    if not ps:
        return ""
    lis = "".join(f'<li{cls_n(t, x, outras="com-foto" if foto_passo(p, i) else "")}>{foto_passo(p, i)}<span class="tp-n" aria-hidden="true"></span><b>{conf(t)}</b><span>{conf(x)}</span></li>' for i, (t, x) in enumerate(ps))
    vis = sum(1 for t, x in ps if not oculto(t, x))
    tit = {1: "En un paso", 2: "En 2 pasos", 3: "En 3 pasos"}.get(vis, "Paso a paso")
    sec = "pg-sec cont" + ("" if vis >= 2 else " so-notas")
    return f'<section class="{sec}"><div class="sec-tit"><span class="kicker">Cómo funciona</span><h2>{tit}</h2></div><ol class="tres-pasos tp-cont n{vis}" data-revela>{lis}</ol></section>'


def bloco_oferta(p):
    pid = p["id"]
    cs = []
    for o in p["ofs"]:
        if o["q"] > 1:
            extra = f'<small>{pesos(o["cada"])} c/u</small><em>Ahorras {pesos(o["ahorro"])}</em>'
        else:  # revisão 4 (M2): no lugar de «Una unidad», o conteúdo do pacote que o rótulo já diz («7 recipientes», «dos termos»)
            resto = o["rotulo"].partition(" · ")[2]
            extra = f'<small>{pesos(o["cada"]) + " c/u" if o["unidades"] > 1 else (E(resto) if resto else "&nbsp;")}</small><em class="vazio">&nbsp;</em>'
        cs.append(f'<button type="button" class="or-card" data-or="{pid}" data-q="{o["q"]}" data-fica aria-pressed="false"><span class="or-rot">{E(o["curto"])}</span><b>{pesos(o["preco"])}</b>{extra}</button>')
    o = p["ofs"][p["pre"] - 1]
    # síntese 4: a ñapa entra aqui, colada à escada (a faixa «Ñapa con tu pedido» saiu para a página não crescer)
    napa = f'<p class="ob-napa">{ic("nota", "ic ic-s")}<span><b>Ñapa:</b> {conf(p["napa"])}</span></p>' if p.get("napa") else ""
    return f'''<section class="oferta-b" data-revela><div class="cont">
  <div class="ob-cab"><span class="kicker">La oferta</span><h2>Elige cuántos. Pagas en la puerta.</h2><p>La cuenta por unidad, a la vista. Sin precios tachados.</p></div>
  <div class="or-cards n{len(cs)}">{"".join(cs)}</div>
  <div class="ob-pe"><button type="button" class="btn btn-acao btn-g btn-pulso" data-abre-pedido="{pid}"><span>Pedir · <span data-ob-preco="{pid}">{pesos(o["preco"])}</span></span>{ic("flecha")}</button>
    <ul class="ob-sellos"><li>{ic("mano")}Sin tarjeta</li><li>{ic("chat")}Confirmación por WhatsApp</li><li>{ic("camion")}{ENVIO_CLIENTE}</li></ul>{napa}</div>
</div></section>'''


def recibes_corpo(p):
    """«Lo que recibes» + ficha técnica (vai dentro de «¿Te sirve?»). A ficha fica num <details> aberto no desktop e fechado no celular (app.js)."""
    rs = p.get("recibes") or []
    fic = p.get("ficha") or []
    vis_rs = [x for x in rs if not oculto(x)]
    if len(vis_rs) >= 2:
        lista = (f'<div class="rc-caixa"><h3>{ic("caja")}Lo que recibes</h3><ul>' + "".join(f"<li{cls_n(x)}>{ic('check', 'ic ic-s')}<span>{conf(x)}</span></li>" for x in rs) + "</ul></div>")
    else:  # revisão 4 (I1/M6): um item só vira uma linha; sem item confirmado, a linha diz o que o rótulo da oferta 1 já afirma
        o1 = p["ofs"][0]
        item = limpo(vis_rs[0]) if vis_rs else (o1["curto"] + ((": " + o1["rotulo"].partition(" · ")[2]) if o1["unidades"] > 1 and o1["rotulo"].partition(" · ")[2] else ""))
        notas = "".join(f'<li class="so-notas">{conf(x)}</li>' for x in rs if oculto(x))
        lista = f'<div class="rc-linha"><p>{ic("caja")}<b>Lo que recibes:</b> <span>{E(item)}</span></p>{f"<ul>{notas}</ul>" if notas else ""}</div>'
    fic_oculta = bool(fic) and sum(1 for a, b in fic if not oculto(a, b)) < 3
    fx = f'<details class="rc-ficha{" so-notas" if fic_oculta else ""}" data-ficha open><summary><h3>{ic("lista")}Ficha técnica</h3>{ic("abajo", "ic ic-s")}</summary>{ficha(fic)}</details>' if fic else ""
    tudo = False
    unb = vslot(p, "unboxing")
    unb_html = f'<div class="rc-unbox{"" if tem_video(p, "unboxing") else " so-notas"}">{unb}</div>' if unb else ""
    return f'<div class="recibes{" com-unbox" if unb else ""}{" rc-tudo-notas so-notas" if tudo else ""}">{lista}{fx}{unb_html}</div>'


OTROS_VS = [
    ("Cuándo pagas", "Muchas veces, antes: tarjeta o transferencia", "Al recibir, en la puerta"),
    ("Confirmación", "Un correo automático", "Te escribimos por WhatsApp antes de despachar"),
    ("El precio", "Precio «antes» tachado y descuentos que cambian", "El precio real y la cuenta por unidad a la vista"),
    ("Si algo llega mal", "Depende de la tienda", "Cambio según la política escrita [CONFIRMAR plazo]"),
    ("Atención", "Formulario o bot", "Una persona por WhatsApp"),
]


def otros_vs(p):
    nome = f'<span data-mk="nome">{E(MARCAS["todero"]["nome"])}</span>'
    filas = "".join(f'<tr{cls_n(n)}><th>{E(a)}</th><td class="ov-o">{ic("x2", "ic ic-s")}<span>{E(o)}</span></td><td class="ov-n">{ic("check", "ic ic-s")}<span>{conf(n)}</span></td></tr>' for a, o, n in OTROS_VS)
    return f'''<section class="pg-sec cont"><div class="sec-tit"><span class="kicker">Comprar aquí</span><h2>Otros vs. {nome}</h2><p>Hablamos de cómo compras, no de lo que no podemos probar del producto.</p></div>
  <div class="tab-w"><table class="ovs" data-revela><thead><tr><th><span class="sr">Tema</span></th><th>Lo usual en internet</th><th>{nome}</th></tr></thead><tbody>{filas}</tbody></table></div></section>'''


def confianza():
    # Revisão 2 (B1): só o que é verdade hoje. «Revisas antes de pagar» depende da transportadora: só com Notas.
    its = [("mano", "Pagas al recibir", "En efectivo, al que te entrega. Sin tarjeta."),
           ("chat", "Te confirmamos por WhatsApp", "Una persona revisa tu pedido y tu dirección antes de despachar."),
           ("caja", "Un pago por paquete", "Si tu pedido sale en varios paquetes, pagas cada uno al recibirlo."),
           ("check", "Revisas antes de pagar", "Ves el paquete en la puerta. [CONFIRMAR con la transportadora]")]
    lis = "".join(f'<li{cls_n(t, x)}>{ic(i, "ic cf-ic")}<span><b>{conf(t)}</b><span>{conf(x)}</span></span></li>' for i, t, x in its)
    return f'<section class="confia" data-revela><div class="cont"><ul>{lis}</ul></div></section>'


def fecho(p):
    cena = (p.get("_cenas") or {}).get("fecho") if p.get("_cenas") else (p["bn"]["detalle"] or p["bn"]["solucion"])
    amb = ambientacao() if cena and amb_de(cena) else ""
    bg = f' style="--fecho:url(\'{IMGS[cena]}\')"' if cena else ""
    o = p["ofs"][p["pre"] - 1]
    ofs = "".join(f'<button type="button" class="fe-of" data-or="{p["id"]}" data-q="{x["q"]}" data-fica aria-pressed="false"><span>{E(x["curto"])}</span><b>{pesos(x["preco"])}</b></button>' for x in p["ofs"]) if len(p["ofs"]) > 1 else ""
    ofs_html = f'<div class="fe-ofs">{ofs}</div>' if ofs else ""
    return f'''<section class="fecho{"" if cena else " sem-cena"}"{bg} data-revela><div class="cont fecho-in"><span class="bn-kicker">{ic("mano")}Pagas al recibir</span><h2>{conf(p["fecho"])}</h2><p>{conf(p["gancho"])}</p>
  {ofs_html}
  <button type="button" class="btn btn-acao btn-g btn-pulso" data-abre-pedido="{p["id"]}"><span>Pedir · <span data-ob-preco="{p["id"]}">{pesos(o["preco"])}</span></span>{ic("flecha")}</button></div>{amb}</section>'''


# ------------------------------------------------------------------ 20/12 · arquitetura dos concorrentes (ARQUITETURA-CONCORRENTES.md, seção 5)
def tok(p, s):
    """Tokens de preço nos textos de objeção e comparação: {p1} {c1} {p2} {c2} {a2}."""
    o = p["ofs"]
    rep = {"{p1}": pesos(o[0]["preco"]), "{c1}": pesos(o[0]["cada"])}
    if len(o) > 1:
        rep.update({"{p2}": pesos(o[1]["preco"]), "{c2}": pesos(o[1]["cada"]), "{a2}": pesos(o[1]["ahorro"])})
    s = str(s)
    for k, v in rep.items():
        s = s.replace(k, v)
    return s


def anuncio(p):
    """Promessa do anúncio (quadro zero do criativo) como manchete-pergunta no topo da página."""
    g = p.get("gancho_anuncio")
    return f'<p class="pg-anuncio">{conf(g)}</p>' if g else ""


def oferta_topo(p):
    """Síntese 4 (item 1): no celular, a escada e o pagamento na entrega aparecem já na primeira tela, entre a manchete e a galeria
    (como no topo dos concorrentes: cena, preço do kit, quantidade e COD). Toque leva à caixa de compra com a oferta marcada.
    No desktop a caixa de compra já está ao lado da galeria, então a faixa some (CSS)."""
    ofs = "".join(f'<li><button type="button" class="ot-of" data-or="{p["id"]}" data-q="{o["q"]}" aria-pressed="false"><span>{E(o["curto"])}</span><b>{pesos(o["preco"])}</b></button></li>' for o in p["ofs"])
    return f'''<div class="of-topo" data-of-topo>
    <ul class="ot-ofs n{len(p["ofs"])}">{ofs}</ul>
    <p class="ot-cod">{ic("mano", "ic ic-s")}<b>Pagas al recibir</b><span>· sin tarjeta, en efectivo en la puerta</span></p>
  </div>'''


def oferta_legenda(p):
    """Legenda fixa do vídeo, como nos anúncios dos concorrentes: pagamento na entrega + a conta do kit (verdadeira)."""
    o2 = p["ofs"][1] if len(p["ofs"]) > 1 and p["ofs"][1]["ahorro"] > 0 else None
    seg = f'Llevando {E(o2["curto"].lower())} ahorras {pesos(o2["ahorro"])}' if o2 else "Te confirmamos por WhatsApp"
    return f'<p class="vs-oferta"><b>{ic("mano", "ic ic-s")}Pagas al recibir</b><span>{seg}</span></p>'


def poster_de(p, tipo):
    v = (p.get("videos") or {}).get(tipo) or {}
    k = v.get("poster")
    if k in IMGS:
        return k
    return p["bn"]["solucion"] or p["fotos"][0]


def tem_video(p, tipo):
    v = (p.get("videos") or {}).get(tipo) or {}
    return bool(v.get("src")) and (AQUI / v["src"]).exists()


VS_CAM = [("28%", "62%", 1.12, 1.0), ("62%", "38%", 1.0, 1.1), ("55%", "45%", 1.35, 1.55)]  # câmera de cada cena: x inicial, x final, zoom inicial, final


def vslot(p, tipo):
    """Slot de vídeo 9:16. Com arquivo: <video muted playsinline loop preload="none" poster>. Sem arquivo:
    galeria e ação não aparecem (revisão 3: nada de vídeo simulado);
    o unboxing sem arquivo só aparece nas Notas. Toca ao entrar na tela e pausa ao sair (app.js)."""
    v = (p.get("videos") or {}).get(tipo)
    if not v:
        return ""
    poster = poster_de(p, tipo)
    real = tem_video(p, tipo)
    nota = '<span class="vs-nota so-notas">slot de vídeo · falta vídeo real (gravar con muestra o generar)</span>' if not real else ""
    fundo = f'<div class="vs-fundo" aria-hidden="true"><img src="{IMGS[poster]}" alt="" loading="lazy"></div>'
    if real:
        tela = (f'<video muted playsinline loop preload="none" poster="{IMGS[poster]}" aria-label="{E(p["nome"])} en uso">'
                f'<source src="{E(v["src"])}" type="video/mp4"></video>')
        ctrl = (f'<button type="button" class="vs-btn vs-play" data-vs-play aria-label="Reproducir">{ic("play")}</button>'
                f'<button type="button" class="vs-btn vs-som" data-vs-som aria-pressed="false" aria-label="Activar sonido">{ic("mudo")}</button>')
        return (f'<div class="vslot vs-{tipo} real" data-vslot="{tipo}">{fundo}<div class="vs-tela">{tela}</div>'
                f'{oferta_legenda(p) if tipo != "unboxing" else ""}<div class="vs-ctrl">{ctrl}</div></div>')
    if tipo == "unboxing":
        return (f'<div class="vslot vs-unboxing vazio">{fundo}<div class="vs-tela"><img class="vs-poster" src="{IMGS[poster]}" alt="" loading="lazy">'
                f'<span class="vs-vazio">{ic("caja")}Unboxing · lo que llega en la caja</span></div>{nota}</div>')
    return ""  # revisão 3 (B1/I5): sem MP4 real não se simula vídeo (sem play, barras de story nem laço)


def accion(p):
    """«Míralo en acción»: slot de vídeo no meio da página, ao lado de 3 linhas e do botão."""
    vs = vslot(p, "accion")
    if not tem_video(p, "accion"):
        if not (p.get("videos") or {}).get("accion"):
            return ""
        # síntese 4 (item 8): no lugar do aviso de vídeo pendente, o roteiro de prova do produto (só Notas)
        g = p.get("guion_prueba") or {}
        toms = "".join(f"<li>{E(t)}</li>" for t in g.get("tomadas", []))
        guion = (f'<div class="fc-guion" lang="pt-BR"><p><b>Roteiro de prova · {E(g.get("estrutura", ""))}</b> · ideia única: {E(g.get("ideia", ""))}</p><ol>{toms}</ol></div>') if toms else ""
        return (f'<section class="pg-sec cont accion so-notas" id="accion-{p["id"]}"><div class="sec-tit"><span class="kicker">Míralo en acción</span><h2>Así se ve en tu casa</h2></div>'
                f'{guion}<p class="fc-nota" lang="pt-BR">Gravar com a amostra ou gerar com IA a partir das nossas cenas. Arquivo: lojao/video/{E(p["id"])}-accion.mp4, 9:16, 6 a 10 s, sem texto queimado, 1º quadro já com o produto no ambiente; '
                f'com o arquivo, este bloco aparece para o cliente e a galeria ganha o vídeo (lojao/video/{E(p["id"])}-galeria.mp4). Vídeo de concorrente nunca entra.</p></section>')
    real = True
    linhas = [txt_de(p, "banner_solucion")[0], txt_de(p, "detalle")[0], p.get("fecho", "")]
    lis = "".join(f'<li style="--k:{i}"><span class="ac-n">{i + 1}</span>{conf(t)}</li>' for i, t in enumerate(linhas) if t)
    o = p["ofs"][0]
    return f'''<section class="pg-sec cont accion{" real" if real else ""}" id="accion-{p["id"]}">
  <div class="ac-grade">{vs}
    <div class="ac-tx"><span class="kicker">Míralo en acción</span><h2>Así se ve en tu casa</h2>
      <ol class="ac-lin">{lis}</ol>
      <p class="ac-pe">{ic("chat", "ic ic-s")}Te confirmamos por WhatsApp antes de despachar.</p>
      <button type="button" class="btn btn-acao" data-abre-pedido="{p["id"]}">Lo quiero{ic("flecha")}</button><span class="ac-preco">Desde {pesos(o["preco"])}</span></div>
  </div></section>'''


def numeros(p):
    """Faixa de números em 3 caixas: só dado confirmado. Com menos de 3 confirmados, só aparece nas Notas."""
    ns = p.get("numeros") or []
    if not ns:
        return ""
    vis = sum(1 for v, r in ns if not oculto(v, r))
    lis = "".join(f'<li{cls_n(v, r)}><b>{conf(v)}</b><span>{conf(r)}</span></li>' for v, r in ns)
    return f'<section class="nums{"" if vis >= 3 else " so-notas"}" data-revela><div class="cont"><span class="kicker">En números</span><ul>{lis}</ul></div></section>'


def _cota(x1, y1, x2, y2, letra):
    import math
    dx, dy = x2 - x1, y2 - y1
    L = math.hypot(dx, dy) or 1
    ux, uy = dx / L, dy / L
    def ponta(x, y, sx):
        a = math.radians(28)
        out = []
        for s in (a, -a):
            vx = -sx * (ux * math.cos(s) - uy * math.sin(s))
            vy = -sx * (ux * math.sin(s) + uy * math.cos(s))
            out.append(f"M{x:.1f} {y:.1f}l{vx * 8:.1f} {vy * 8:.1f}")
        return "".join(out)
    mx, my = (x1 + x2) / 2, (y1 + y2) / 2
    return (f'<path class="md-c" d="M{x1} {y1}L{x2} {y2}{ponta(x2, y2, 1)}{ponta(x1, y1, -1)}"/>'
            + (f'<g class="md-l"><circle cx="{mx:.1f}" cy="{my:.1f}" r="10"/><text x="{mx:.1f}" y="{my + 4:.1f}">{letra}</text></g>' if letra else ""))


def _ext(*ps):
    return "".join(f'<path class="md-e" d="M{a} {b}L{c} {d}"/>' for a, b, c, d in ps)


MEDIR_SVG = {
    "vano": lambda: ('<path class="md-o grosso" d="M40 176V22h160v154"/><path class="md-o" d="M24 176h192"/>'
                     '<rect class="md-f" x="40" y="108" width="160" height="68"/>'
                     + "".join(f'<path class="md-m" d="M{x} 108V176"/>' for x in range(56, 200, 16))
                     + "".join(f'<path class="md-m" d="M40 {y}H200"/>' for y in (125, 142, 159))
                     + '<path class="md-o" d="M40 108H200"/>' + _cota(40, 62, 200, 62, "A") + _cota(220, 176, 220, 108, "B")),
    "pared": lambda: ('<rect class="md-f" x="20" y="14" width="200" height="160"/><path class="md-m" d="M120 14V174M20 94H220"/>'
                      '<rect class="md-ok" x="34" y="34" width="72" height="40" rx="4"/><path class="md-okc" d="M60 54l8 8 14-16"/>'
                      '<path class="md-x" d="M110 84l20 20M130 84l-20 20"/>' + _cota(34, 24, 106, 24, "A")
                      + '<text class="md-t" x="134" y="124">junta</text><text class="md-t" x="150" y="58">lisa</text>'),
    "apoyacabezas": lambda: ('<rect class="md-f md-o" x="58" y="14" width="104" height="48" rx="18"/><path class="md-o grosso" d="M92 62V108M128 62V108"/>'
                             '<path class="md-f md-o" d="M44 186V126a18 18 0 0 1 18-18h96a18 18 0 0 1 18 18v60"/>'
                             + _cota(92, 86, 128, 86, "A")
                             + '<rect class="md-o" x="186" y="44" width="30" height="54" rx="5"/><path class="md-o" d="M196 92h10"/>' + _cota(226, 44, 226, 98, "B")),
    "hueco-asiento": lambda: ('<rect class="md-f md-o" x="20" y="24" width="100" height="150" rx="22"/><rect class="md-f md-o" x="152" y="48" width="64" height="126" rx="12"/>'
                              '<text class="md-t" x="44" y="106">asiento</text><text class="md-t" x="158" y="116">consola</text>'
                              + _cota(120, 36, 152, 36, "A") + _cota(136, 60, 136, 170, "B")),
    "sofa": lambda: ('<rect class="md-f md-o" x="34" y="46" width="172" height="62" rx="14"/><rect class="md-f md-o" x="16" y="78" width="30" height="78" rx="12"/>'
                     '<rect class="md-f md-o" x="194" y="78" width="30" height="78" rx="12"/><rect class="md-f md-o" x="46" y="108" width="148" height="34" rx="6"/>'
                     '<path class="md-o" d="M60 142v18M180 142v18M95 46v62M145 46v62"/>' + _cota(16, 26, 224, 26, "A") + _cota(64, 50, 64, 104, "B")),
    "cintura": lambda: ('<path class="md-f md-o" d="M60 44H180L198 176H130L120 104L110 176H42Z"/><path class="md-o" d="M58 62H182"/>'
                        + "".join(f'<rect class="md-o" x="{x}" y="40" width="10" height="26" rx="2"/>' for x in (72, 115, 158))
                        + '<ellipse class="md-c" cx="120" cy="52" rx="84" ry="16" fill="none"/><g class="md-l"><circle cx="204" cy="52" r="10"/><text x="204" y="56">A</text></g>'),
    "mueble": lambda: ('<path class="md-o" d="M10 166H230M200 10V166"/><path class="md-esp" d="M50 36H170V166H50ZM80 18H200M170 36L200 18M50 36L80 18"/>'
                       + _cota(34, 36, 34, 166, "A") + _cota(50, 178, 170, 178, "B") + _cota(180, 160, 210, 142, "C")),
    "desague": lambda: ('<rect class="md-f" x="20" y="40" width="200" height="140" rx="18"/><circle class="md-o" cx="120" cy="114" r="44"/><circle class="md-o" cx="120" cy="114" r="33"/>'
                        '<path class="md-m" d="M88 114H152M120 82V146"/>' + _ext((76, 114, 76, 22), (164, 114, 164, 22)) + _cota(76, 28, 164, 28, "A")),
    "lado-sanitario": lambda: ('<path class="md-o grosso" d="M206 8V176"/><path class="md-o" d="M10 176H230"/>'
                               '<rect class="md-f md-o" x="34" y="34" width="86" height="54" rx="6"/><path class="md-f md-o" d="M40 88H128Q126 140 100 146V176H62V146Q42 140 40 88Z"/>'
                               + _cota(128, 116, 206, 116, "A") + _cota(150, 172, 184, 152, "B")),
    "nevera": lambda: ('<rect class="md-o grosso" x="30" y="8" width="170" height="172" rx="10"/><path class="md-o" d="M30 70H200M30 128H200"/>'
                       '<rect class="md-f md-o" x="70" y="94" width="58" height="34" rx="4"/><text class="md-t" x="40" y="24">puerta</text>'
                       + _cota(180, 70, 180, 128, "A") + _cota(30, 146, 200, 146, "B")),
    "piso": lambda: ('<path class="md-f md-esp" d="M30 150L74 62H212L188 150Z"/><path class="md-o" d="M10 166H230"/>'
                     + _cota(30, 166, 188, 166, "A") + _cota(204, 152, 226, 64, "B")),
    "mascota": lambda: ('<path class="md-o" d="M10 172H230"/><ellipse class="md-f md-o" cx="106" cy="108" rx="52" ry="24"/><circle class="md-f md-o" cx="166" cy="80" r="18"/>'
                        '<path class="md-o" d="M180 86l12 4M156 66l-4-12 10 6M72 126V172M90 130V172M124 130V172M140 126V172M56 100Q38 86 44 70"/>'
                        + _ext((154, 110, 212, 110)) + _cota(206, 172, 206, 110, "A")),
    "tubo": lambda: ('<path class="md-f md-o" d="M30 70H168V120H30Z"/><ellipse class="md-f md-o" cx="168" cy="95" rx="14" ry="25"/><ellipse class="md-o" cx="168" cy="95" rx="9" ry="17"/>'
                     '<path class="md-m" d="M60 70V120M90 70V120"/>' + _ext((168, 70, 206, 70), (168, 120, 206, 120)) + _cota(200, 70, 200, 120, "A")
                     + '<text class="md-t" x="40" y="144">PVC de agua</text>'),
    "celular": lambda: ('<rect class="md-f md-o" x="14" y="58" width="44" height="80" rx="14"/><rect class="md-f md-o" x="182" y="58" width="44" height="80" rx="14"/>'
                        '<rect class="md-o grosso" x="58" y="66" width="124" height="64" rx="8"/><circle class="md-o" cx="34" cy="80" r="7"/><circle class="md-o" cx="206" cy="116" r="7"/>'
                        + _cota(58, 46, 182, 46, "A") + _ext((58, 66, 58, 40), (182, 66, 182, 40))
                        + '<rect class="md-o" x="70" y="160" width="100" height="14" rx="4"/><text class="md-t" x="72" y="154">de lado</text>' + _cota(190, 158, 190, 176, "B")),
    "superficie": lambda: ('<rect class="md-f" x="16" y="8" width="208" height="128"/><rect class="md-esp" x="50" y="40" width="140" height="88"/>'
                           '<rect class="md-f md-o" x="58" y="136" width="124" height="44" rx="4"/><path class="md-o" d="M74 136v-6h28v6M138 136v-6h28v6"/>'
                           + _cota(50, 28, 190, 28, "A") + _cota(34, 40, 34, 128, "B")),
}


def medir_grade(p):
    """«Mide antes de pedir»: produtos de encaixe e medida. Desenho simples de onde medir; medida não confirmada só com Notas."""
    m = p.get("medir")
    if not m or m.get("tipo") not in MEDIR_SVG:
        return ""
    svg = (f'<svg class="md-svg" viewBox="0 0 240 190" role="img" aria-label="Dónde medir">{MEDIR_SVG[m["tipo"]]()}</svg>')
    pas = "".join(f'<li><span class="md-let{"" if l else " sem"}">{E(l) if l else ic("check", "ic ic-s")}</span><span>{conf(t)}</span></li>' for l, t in m.get("pasos") or [])
    regra = f'<p class="md-regra">{ic("info", "ic ic-s")}<span>{conf(m["regla"])}</span></p>' if m.get("regla") else ""
    meds = m.get("medidas") or []
    tab = ""
    if meds:
        vis = sum(1 for a, b in meds if not oculto(a, b))
        tab = f'<table class="ficha md-tab{"" if vis else " so-notas"}"><tbody>' + "".join(f"<tr{cls_n(a, b)}><th>{E(a)}</th><td>{conf(b)}</td></tr>" for a, b in meds) + "</tbody></table>"
    return f'''<div class="md-grade"><figure class="md-fig">{svg}</figure>
    <div class="md-tx"><h3 class="ts-h3">{ic("regla")}Mide antes de pedir</h3><ol class="md-pasos">{pas}</ol>{regra}{tab}
      <p class="md-wa">{ic("chat", "ic ic-s")}<span>¿No estás seguro? Mándanos la medida por WhatsApp y te decimos si te sirve antes de despachar. Si no te sirve, cancelas sin pagar nada.</span></p></div>
  </div>'''


def te_sirve(p):
    """Síntese 4 (item 3): compatibilidade antes de repetir a oferta. Um bloco só, «¿Te sirve?», com o que os concorrentes espalham:
    onde medir (produtos de encaixe), o que vem na caixa, a ficha (material, superfície, montagem, limpeza) e como chega.
    Substitui as seções separadas «Mide antes de pedir» e «Lo que recibes»."""
    md = medir_grade(p)
    rc = recibes_corpo(p)
    sub = "Mide, revisa la caja y cómo llega." if md else "Lo que llega y cómo llega."
    so = ""
    return f'''<section class="pg-sec cont te-sirve{" com-medir" if md else ""}{so}" data-revela>
  <div class="sec-tit"><span class="kicker">Compatibilidad</span><h2>¿Te sirve?</h2><p>{sub}</p></div>
  {md}{rc}
  <p class="ts-envio">{ic("camion", "ic ic-s")}<span><b>{ENVIO_CLIENTE}.</b> El plazo depende de tu ciudad: te lo confirmamos por WhatsApp antes de despachar.</span></p>
</section>'''


def objeciones(p):
    """«Lo que todos preguntan antes de pedir»: cartões fortes perto da oferta, separados do FAQ."""
    obs = p.get("objeciones") or []
    if not obs:
        return ""
    cards, vis = [], 0
    for i, d in enumerate(obs):
        corpo, sobra = frases(tok(p, d["a"]))
        sobra = sobra and not so_adia(tok(p, d["a"]))
        vis += sobra
        if i == 0:  # síntese 4: a dúvida nº 1 fica aberta; as outras viram pergunta que abre (a página não cresce)
            cards.append(f'<li class="obj-c obj-1{"" if sobra else " so-notas"}" style="--i:{i}"><span class="obj-q">{E(d["q"])}</span><p>{corpo}</p></li>')
        else:
            cards.append(f'<li class="obj-c obj-mais{"" if sobra else " so-notas"}" style="--i:{i}"><details><summary><span class="obj-q">{E(d["q"])}</span>{ic("abajo", "ic ic-s")}</summary><p>{corpo}</p></details></li>')
    return f'''<section class="pg-sec cont objs{"" if vis else " so-notas"}">
  <div class="sec-tit"><span class="kicker">Sin letra pequeña</span><h2>Lo que todos preguntan antes de pedir</h2></div>
  <ul class="obj-grade n{vis}" data-revela>{"".join(cards)}</ul></section>'''


def cod_mini(p):
    """Contra-entrega em 3 passos com a linha do tempo, colado ao botão principal da caixa de compra."""
    return f'''<div class="cp-cod">
    <p class="cp-cod-t">{ic("mano", "ic ic-s")}Así funciona el pago</p>
    <ol class="cp-tl">
      <li><small>Hoy</small><b>Pides sin tarjeta</b><span>Sin pagar nada antes.</span></li>
      <li><small>Antes de despachar</small><b>Te escribimos por WhatsApp</b><span>Confirmas pedido y dirección.</span></li>
      <li><small>Cuando llega <span class="conf" title="plazo real por ciudad">plazo por confirmar</span></small><b>Pagas en la puerta</b><span>En efectivo, al que te entrega.</span></li>
    </ol>
  </div>'''


NO_ESTOY = ("En el WhatsApp de confirmación nos dices quién recibe o a qué hora te sirve más. Como pagas en la puerta, no pierdes plata si el paquete no te encuentra. "
            "Intentos de entrega, portería o vecino: [CONFIRMAR con la transportadora].")


def no_estoy(cls):
    corpo, _ = frases(NO_ESTOY)
    return f'<details class="{cls}"><summary>¿Y si no estoy cuando llegue?{ic("abajo", "ic ic-s")}</summary><p>{corpo}</p></details>'


def cod_pdp(p):
    """Pagamento contra entrega explicado na página de produto: 3 passos com a linha do tempo e as perguntas que travam o pedido."""
    o = p["ofs"][p["pre"] - 1]
    passos = [("Hoy", "nota", "Pides con tus datos", "Nombre, celular y dirección, sin tarjeta."),
              ("Antes de despachar", "chat", "Te escribimos por WhatsApp", "Una persona confirma el pedido, la dirección y quién recibe."),
              ("Cuando llega", "mano", "Pagas en la puerta", "En efectivo, al que te entrega.")]
    lis = "".join(f'<li style="--i:{i}"><span class="cl-quando">{E(q)}</span><span class="cl-pt" aria-hidden="true">{i + 1}</span>{ic(icn, "ic cl-ic")}<b>{E(t)}</b><span class="cl-tx">{E(x)}</span></li>' for i, (q, icn, t, x) in enumerate(passos))
    qs = [("¿Y si no estoy cuando llegue?", NO_ESTOY),
          ("¿Y si me arrepiento antes de que salga?", "Nos escribes por WhatsApp y lo cancelamos. Todavía no has pagado nada."),
          ("¿Y si pido varias cosas?", "Si salen en paquetes distintos, llegan por separado y pagas cada uno al recibirlo.")]
    qs_html = "".join(f'<details class="cod-q{"" if frases(a)[1] else " so-notas"}"><summary>{E(q)}{ic("abajo", "ic ic-s")}</summary><p>{frases(a)[0]}</p></details>' for q, a in qs)
    conf_its = [("chat", "Una persona por WhatsApp", ""), ("caja", "Un pago por paquete", ""), ("check", "Revisas antes de pagar", "[CONFIRMAR con la transportadora]")]
    conf_html = "".join(f'<li{SO_N if tem_c(x) else ""}>{ic(i, "ic ic-s")}{E(t)}{(" " + conf(x)) if x else ""}</li>' for i, t, x in conf_its)
    return f'''<section class="pg-sec cont cod-pdp" data-revela>
  <div class="sec-tit"><span class="kicker">Pago contra entrega</span><h2>Así va tu pedido</h2><p class="so-notas"><span class="conf" title="plazo real por ciudad">plazo por confirmar</span></p></div>
  <ol class="cod-tl">{lis}</ol>
  <div class="cod-qs">{qs_html}</div>
  <ul class="cod-conf">{conf_html}</ul>
  <div class="cod-pe"><button type="button" class="btn btn-acao btn-g" data-abre-pedido="{p["id"]}"><span>Pedir · <span data-ob-preco="{p["id"]}">{pesos(o["preco"])}</span></span>{ic("flecha")}</button></div>
</section>'''


def vs_hoy(p):
    """«Contra lo que haces hoy»: o produto contra a alternativa real do cliente (só fato de uso) e, ao lado, o jeito de comprar aqui."""
    v = p.get("vs_hoy")
    aqui = "".join(f'<li{cls_n(n)}>{ic("check", "ic ic-s")}<span><b>{E(a)}</b>{conf(n)}</span></li>' for a, o, n in OTROS_VS)
    nome = f'<span data-mk="nome">{E(MARCAS["todero"]["nome"])}</span>'
    lado = f'<aside class="vs-aqui"><h3>Y comprarlo en {nome}</h3><ul>{aqui}</ul></aside>'
    if not v or not v.get("filas"):
        return otros_vs(p)
    filas = "".join(f'<tr{cls_n(tok(p, n))}><th>{E(a)}</th><td class="ov-o" data-rot="{E(v["hoy"])}">{ic("x2", "ic ic-s")}<span>{E(tok(p, o))}</span></td>'
                    f'<td class="ov-n" data-rot="{E(v["con"])}">{ic("check", "ic ic-s")}<span>{conf(tok(p, n))}</span></td></tr>' for a, o, n in v["filas"])
    return f'''<section class="pg-sec cont vs-sec"><div class="sec-tit"><span class="kicker">Contra lo que haces hoy</span><h2>{E(v.get("tit") or "Contra lo que haces hoy")}</h2><p>Solo cómo se usa, sin números inventados.</p></div>
  <div class="vs-grade"><div class="tab-w"><table class="ovs vsh" data-revela><thead><tr><th><span class="sr">Tema</span></th><th>{E(v["hoy"])}</th><th>{E(v["con"])}</th></tr></thead><tbody>{filas}</tbody></table></div></div></section>'''


def fotos_clientes(p):
    """Prova real: vazio e honesto, só com Notas, até existir foto de cliente com autorização."""
    n = p.get("notas") or {}
    est = n.get("estoque")
    est_txt = (f"estoque do fornecedor: {E(est)} un." if isinstance(est, int) else (f"estoque do fornecedor: {E(est)}" if est else "estoque do fornecedor ainda não lido"))
    if n.get("drop_id"):
        est_txt += f" (Drop Latam {E(n['drop_id'])})"
    fr = "".join(f'<li>{ic("foto")}<span>Foto de cliente</span></li>' for _ in range(3))
    return f'''<section class="pg-sec cont fclientes so-notas"><div class="sec-tit"><span class="kicker">Prueba real</span><h2>Fotos de clientes</h2><p>Se llena con fotos reales después del primer pedido.</p></div>
  <ul class="fc-grade">{fr}</ul>
  <p class="fc-nota" lang="pt-BR">Prova que é verdade hoje: {est_txt} e a explicação do pagamento na entrega (bloco «Así va tu pedido»). Depois da 1ª entrega: pedir foto por WhatsApp com autorização escrita; sem estrela, nota ou depoimento antes disso.</p></section>'''


def pagina_produto(p):
    c = CID[p["canto"]]
    vars_, escuro = cor_vars(c)
    esp = p.get("especial")
    especial = ESPECIAIS[esp](p) if esp in ESPECIAIS else ""
    fx_ = p.get("faixa", [])
    faixa = "".join(f"<li{cls_n(t)}>{ic(icn if icn in IC else 'check')}{conf(t)}</li>" for icn, t in fx_)
    fx_cls = "pg-faixa" + (" so-notas" if sum(1 for _, t in fx_ if not oculto(t)) < 2 else "")
    aloca_cenas(p, especial)  # revisão 3: no máximo 2 aparições por cena; «Pagas al recibir» só na caixa, na faixa do kit, na oferta e no fecho
    # ordem do esqueleto dos concorrentes (ARQUITETURA seção 5.4), ajustada ao molde e à síntese 4 (garimpo 4, 20/12):
    # topo = cena + oferta + COD na 1ª tela; prova (passos com foto / demonstração) logo depois do par problema/solução;
    # «¿Te sirve?» (medida, caixa, ficha, envio) antes da escada 1/2/3; objeções com a dúvida nº 1 do produto no 1º cartão.
    return f'''
<section class="rota pg pg-{p["id"]}{" escuro" if escuro else ""}" data-rota="p-{p["id"]}" id="r-p-{p["id"]}" hidden aria-label="{E(p["nome"])}" style="{vars_}">
  <div class="pg-capa"><div class="cont">
    <nav class="migas" aria-label="Ruta"><a href="#inicio">Inicio</a><span>/</span><a href="#canto-{c["id"]}">{E(c["nome"])}</a><span>/</span><span>{E(p["nome"])}</span></nav>
    {anuncio(p)}
    {oferta_topo(p)}
    <div class="pdp">{galeria(p)}
    {caixa_compra(p)}</div>
    <ul class="{fx_cls}">{faixa}</ul>
  </div></div>
  {banner(p, "problema")}
  {banner(p, "solucion")}
  {especial or pasos(p)}
  {accion(p)}
  {tira_oferta(p, "kit")}
  {beneficios(p)}
  {numeros(p)}
  {banner(p, "detalle")}
  {te_sirve(p)}
  {objeciones(p)}
  {bloco_oferta(p)}
  {cod_pdp(p)}
  {vs_hoy(p)}
  <section class="pg-sec cont{" so-notas" if todo_notas(p["si"]) and todo_notas(p["no"]) else ""}"><div class="sec-tit"><h2>Antes de pedir</h2><p>Lo que hace y lo que no.</p></div>{lo_que_si(p["si"], p["no"])}</section>
  {fotos_clientes(p)}
  <section class="pg-sec cont{" so-notas" if sum(1 for d in p["faq"] if frases(d["a"])[1] and not so_adia(d["a"])) < 2 else ""}"><div class="sec-tit"><h2>Preguntas</h2></div>{faq(p["faq"])}</section>
  {fecho(p)}
  {relacionados(p)}
</section>'''



# ------------------------------------------------------------------ revisão 3: o build falha se a página se repetir
from html.parser import HTMLParser
from collections import Counter

VOID = {"img", "br", "hr", "input", "meta", "link", "source", "wbr", "path", "circle", "rect", "line", "polyline", "polygon", "use", "ellipse"}


class _Leitor(HTMLParser):
    """Lê a página de produto como o cliente vê (sem .so-notas, sem miniaturas da galeria) e anota, por bloco de 1º nível, imagens e legendas."""
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.pilha, self.bloco, self.blocos = [], -1, []
        self.imgs, self.txt = Counter(), []
        self.leg = None

    def oculto(self):
        return any(o for _, o, _c in self.pilha)

    def handle_starttag(self, tag, at):
        a = dict(at)
        cls = (a.get("class") or "").split()
        esc = self.oculto() or "so-notas" in cls or "conf" in cls or "gal-th" in cls or ("hidden" in a and len(self.pilha) > 0)
        if len(self.pilha) == 1:
            self.bloco += 1
            self.blocos.append({"cls": " ".join(cls), "imgs": [], "legs": []})
        if tag == "img" and not esc and self.bloco >= 0 and a.get("src"):
            self.blocos[self.bloco]["imgs"].append(a["src"])
            self.imgs[a["src"]] += 1
        if tag in VOID:
            return
        pai_lin = any(t == "ol" and "lin" in c for t, _, c in self.pilha)
        if not esc and self.bloco >= 0 and self.leg is None and (tag == "figcaption" or (tag == "li" and pai_lin)):
            self.leg = [tag, ""]
        self.pilha.append((tag, esc, " ".join(cls)))

    def handle_endtag(self, tag):
        if tag in VOID:
            return
        while self.pilha:
            t, _, _c = self.pilha.pop()
            if t == tag:
                break
        if self.leg and self.leg[0] == tag:
            if self.bloco >= 0 and self.leg[1].strip():
                self.blocos[self.bloco]["legs"].append(self.leg[1].strip())
            self.leg = None

    def handle_data(self, d):
        if not self.oculto():
            self.txt.append(d)
            if self.leg is not None:
                self.leg[1] += d


AVISO_PAG = []
ERROS_BUILD = []  # todas as páginas são conferidas; o build para no fim, com a lista completa



# ------------------------------------------------------------------ síntese 4 (item 4): coerência da oferta, da categoria e do envio
# Os concorrentes vazam aqui (garimpo 4): banner 2×1 contra o seletor (luzes), preço do anúncio ≠ página (mop),
# FAQ de outra categoria (churrasqueira). O build falha se a nossa página repetir qualquer um desses erros.
NUM_PAL = {"un": 1, "una": 1, "uno": 1, "dos": 2, "dúo": 2, "duo": 2, "tres": 3, "cuatro": 4, "cinco": 5, "seis": 6,
           "siete": 7, "ocho": 8, "nueve": 9, "diez": 10, "doce": 12, "veinte": 20}
RX_NUM = r"(\d+|" + "|".join(NUM_PAL) + r")"


def _n(x):
    x = x.lower()
    return int(x) if x.isdigit() else NUM_PAL[x]


def _sem_acento(s):
    import unicodedata
    return "".join(c for c in unicodedata.normalize("NFD", s.lower()) if unicodedata.category(c) != "Mn")


# termos que só fazem sentido num produto (o outro produto não pode citá-los em FAQ ou objeção)
PRODUTO_TERMOS = {
    "tabla": r"\bflexiones\b", "cubos": r"\bcubos\b", "soporte": r"\btablets?\b", "termo": r"\btermos?\b",
    "pelafacil": r"\bpelador(es)?\b", "tapete": r"\bgrama\b", "roscador": r"\brosca(dor|s)?\b|\bpvc\b",
    "caneca": r"\bcanecas?\b", "cinturon": r"\bhebillas?\b|\bpresillas?\b", "org-nevera": r"\bnevera\b",
    "papel-cocina": r"\bpapel adhesivo\b", "potes": r"\brecipientes?\b|\bhermetic", "filtro-lavaplatos": r"\bdesague\b|\btapon(es)?\b",
    "repisa-ducha": r"\brepisas?\b", "tapete-bano": r"\btapete absorbente\b", "escobilla": r"\bescobillas?\b|\binodoro\b",
    "sapatero": r"\bzapateros?\b", "trapero": r"\btraperos?\b|\bmopas?\b", "panos": r"\bmicrofibra\b", "tendedero": r"\btendederos?\b",
    "parrilla": r"\bparrillas?\b|\bcarbon\b", "aspersor": r"\baspersor(es)?\b|\bmangueras?\b", "pala": r"\bpalas?\b",
    "solar": r"\bpanel solar\b|\bluces solares\b", "reja-mascotas": r"\brejas?\b", "quitapelos": r"\bquitapelos\b",
    "comedero": r"\bcomederos?\b", "bolsa-viaje": r"\bbolsos?\b", "kit-viaje": r"\bkit de viaje\b", "relleno-asiento": r"\brellenos?\b",
    "bandas": r"\bbandas?\b", "pedalera": r"\bpedaler", "protector-sofa": r"\bprotector(es)? de sofa\b", "juego-magnetico": r"\bpiedras? (magneticas?|imantadas?)\b",
    "gamepad": r"\bgamepad\b|\bjoysticks?\b",
}
# palavras de canto que denunciam FAQ copiada de outra categoria
CANTO_TERMOS = {"mascotas": r"\bperros?\b|\bgatos?\b|\bmascotas?\b", "carro": r"\bcarros?\b|\bvehiculos?\b|\bconductor\b",
                "entreno": r"\bmusculos?\b|\bflexiones\b|\bbajar de peso\b"}


def _vocab(p):
    """O vocabulário do próprio produto: o que está nele não conta como «outro produto»."""
    partes = [p.get(k) or "" for k in ("nome", "largo", "kw", "dor", "solucao", "gancho", "problema_corto", "gancho_anuncio")]
    partes += [str(x) for x in (p.get("recibes") or [])] + [f"{a} {b}" for a, b in (p.get("ficha") or [])]
    partes += [o["rotulo"] for o in p.get("ofertas", [])]
    return _sem_acento(" ".join(partes))


AVISO_COER = []

# revisão 4 (I4): lista única de proibidas, aplicada ao texto do cliente de TODAS as rotas e ao app.js (sem acento, minúsculas)
PROIBIDAS = [
    (r"(?<!sin )\bgarantias?\b", "garantía sem regra escrita"),
    (r"\b\d+\s*(a|-|–|y)?\s*\d*\s*dias\b(?! siguientes a recibirlo)", "prazo em dias"),  # exceção única: a regra de cambios de 10 dias do fornecedor
    (r"\b\d+\s*horas\b", "horas sem medida"),
    (r"\b(llega|llegan|entrega|entregamos|recibes|despach\w*)\s+(\w+\s+){0,2}manana\b", "prazo «mañana»"),
    (r"\bsin costo\b|\bgratis\b", "grátis sem regra"),
    (r"★|\bresenas?\b|\bcalificacion", "avaliação"),
    (r"\bvendid[oa]s\b", "contador de vendidos"),
    (r"\bquedan\s+(solo\s+)?\d", "escassez"),
    (r"\btermina hoy\b|\bultimas? (horas|unidades)\b", "urgência"),
    (r"\bantes\s+\$", "preço riscado"),
    (r"-?\d+\s*%", "porcentagem de desconto"),
    (r"\b\d\s*[x×]\s*[12]\b", "promoção NxN"),
    (r"\bdescuento", "desconto fora da escada"),
    (r"\benvoltura\b|\bempaque de regalo\b|\bpapel de regalo\b", "embrulho de presente"),
    (r"\bproveedor|\bbodega\b|\bnintendo\b|\bswitch\b|\bjoy-?con", "palavra interna ou marca"),
    (r"\bla muestra\b", "«la muestra» conta que a loja ainda não viu o produto"),
    (r"\[confirmar|\bpor confirmar\b", "[CONFIRMAR] no texto do cliente"),
    (r"\b(absorbe|aguanta|soporta|resiste|dura|duran|seca|carga|alumbra|alumbran)\w*\s+(hasta\s+|en\s+|mas de\s+)?\d", "desempenho com número sem medida"),
]
# só valem fora de frase negativa («no es para bebés», «no es un aparato médico ni de terapia»)
PROIBIDAS_NEG = [(r"\bbebes?\b", "bebê"), (r"\balivia|\bdolor\b|\bterapia|\bterapeutic", "promessa terapêutica")]
RX_NEG = re.compile(r"\b(no|ni|sin|nunca)\b")


def confere_proibidas(t):
    """t = texto do cliente. Devolve os erros de palavra/promessa proibida."""
    erros = []
    tn = _sem_acento(t)
    for rx, motivo in PROIBIDAS:
        for m in re.finditer(rx, tn):
            erros.append(f"{motivo}: «{t[max(0, m.start() - 50):m.end() + 20]}»")
    fs = re.split(r"(?<=[.!?])\s+", tn)
    for i, frase in enumerate(fs):
        ctx = frase + (" " + fs[i + 1] if frase.endswith("?") and i + 1 < len(fs) else "")  # pergunta vale com a resposta («¿Sirve para bebés? No.»)
        for rx, motivo in PROIBIDAS_NEG:
            if re.search(rx, frase) and not RX_NEG.search(ctx):
                erros.append(f"{motivo} fora de frase negativa: «{frase[:120]}»")
    return erros


def valores_pesos(t):
    """Todo valor em pesos que o cliente lê: «$139.900», «$139900», «COP 139.900», «139.900 pesos», «139 mil»."""
    for m in re.finditer(r"(?:\$|\bCOP)\s?(\d{1,3}(?:\.\d{3})+|\d{4,})|\b(\d{1,3}(?:\.\d{3})+|\d{4,})\s*pesos\b|\b(\d{1,3})\s*mil\b", t, re.I):
        if m.group(3):
            yield m, int(m.group(3)) * 1000
        else:
            yield m, int((m.group(1) or m.group(2)).replace(".", ""))


TODOS_VALORES = set()  # preenchido no fim da montagem: escadas de todos os produtos (para a home e os cantos)


def confere_coerencia(p, txt):
    """txt = texto do cliente na página (sem Notas). Devolve a lista de erros."""
    erros = []
    t = re.sub(r"\s+", " ", txt)
    # 1. todo valor em pesos visível pertence à escada do produto (preço, preço por unidade ou economia), em qualquer formato
    ok = {o[k] for o in p["ofs"] for k in ("preco", "cada", "ahorro")}
    for m, v in valores_pesos(t):
        if v not in ok:
            erros.append(f"preço {m.group(0)} fora da escada {sorted(ok)}: «{t[max(0, m.start() - 50):m.end() + 10]}»")
    # 1b. «ahorras $X» usa uma economia; «$X c/u» e «cada uno $X» usam um preço por unidade; «N … por $X» usa o preço dessa oferta
    for m in re.finditer(r"ahorras\s+\$\s?([\d.]+)", t, re.I):
        if int(m.group(1).replace(".", "").rstrip(".") or 0) not in {o["ahorro"] for o in p["ofs"]}:
            erros.append(f"«ahorras» com valor que não é economia: «{t[max(0, m.start() - 30):m.end() + 10]}»")
    for m in re.finditer(r"\$\s?([\d.]+)\s*(?:c/u|cada un[oa])|cada un[oa]\s+(?:a\s+)?\$\s?([\d.]+)", t, re.I):
        v = int((m.group(1) or m.group(2)).replace(".", "").rstrip(".") or 0)
        if v not in {o["cada"] for o in p["ofs"]} | {o["por_pack"] for o in p["ofs"]}:
            erros.append(f"preço por unidade errado: «{t[max(0, m.start() - 30):m.end() + 10]}»")
    for o in p["ofs"]:
        nome_of = _sem_acento(o["curto"])
        for m in re.finditer(re.escape(nome_of) + r"\W{0,3}\$\s?([\d.]+)\s*(?:c/u|cada un[oa])", _sem_acento(t)):
            if int(m.group(1).replace(".", "").rstrip(".")) != o["cada"]:
                erros.append(f"«{o['curto']}» com preço por unidade de outra oferta: «{m.group(0)}»")
        for m in re.finditer(re.escape(nome_of) + r"\s+(?:por|a|en)\s+\$\s?([\d.]+)", _sem_acento(t)):
            if int(m.group(1).replace(".", "").rstrip(".")) != o["preco"]:
                erros.append(f"«{o['curto']}» com preço de outra oferta: «{m.group(0)}»")
    # 1c. escada: cada degrau custa mais no total e menos por pacote
    for a, b in zip(p["ofs"], p["ofs"][1:]):
        if b["preco"] <= a["preco"]:
            erros.append(f"escada: «{b['rotulo']}» não custa mais que «{a['rotulo']}»")
        if b["por_pack"] >= a["por_pack"]:
            erros.append(f"escada: «{b['rotulo']}» não sai mais barato por pacote que «{a['rotulo']}»")
        if b["packs"] != a["packs"] + 1:
            erros.append(f"escada: pacotes {a['packs']} → {b['packs']} (cada degrau soma um)")
    # 1d. palavra/promessa proibida em qualquer lugar da página
    erros += confere_proibidas(t)
    # 2. promoção que a escada não tem (2x1, 3×1, «lleva 2», «gratis» na oferta) nas chamadas
    chamadas = [p.get(k) or "" for k in ("gancho_anuncio", "gancho", "largo", "fecho", "napa", "problema_corto", "regalo")]
    chamadas += [v for k in ("banner_problema", "banner_solucion", "detalle") for v in (p.get(k) or {}).values()]
    chamadas += [x for _, x in p.get("faixa", [])] + [o["rotulo"] for o in p["ofertas"]]
    chamadas += [f"{a} {b}" for _, a, b in p.get("beneficios") or []]
    for c in chamadas:
        if re.search(r"\b\d\s*[x×]\s*\d\b|\blleva\s+\d|\bgratis\b|%\s*(off|de descuento)", limpo(c), re.I):
            erros.append(f"chamada com promoção fora da escada: «{limpo(c)}»")
    # 3. quantidade do rótulo = número de pacotes da oferta; contagens internas proporcionais («3 rollos» → «6 rollos»)
    razoes, contas = {}, {}
    for o in p["ofs"]:
        cab, _, resto = limpo(o["rot_conf"]).partition(" · ")
        m = re.search(r"\b" + RX_NUM + r"\b", _sem_acento(" ".join(cab.split()[:3])))
        if m and _n(m.group(1)) != o["packs"]:
            erros.append(f"rótulo «{limpo(o['rot_conf'])}» diz {_n(m.group(1))}, a oferta tem {o['packs']} pacote(s)")
        if not m and o["packs"] > 1:
            erros.append(f"rótulo «{limpo(o['rot_conf'])}» não diz quantos pacotes leva ({o['packs']})")
        vistos = {}
        for m in re.finditer(r"\b" + RX_NUM + r"\s+([a-zñ]+)", _sem_acento(resto)):
            vistos.setdefault(m.group(2).rstrip("s"), []).append(_n(m.group(1)))
        for m in re.finditer(r"(?<!de )\b(\d+)\s+([a-zñ]{4,})", _sem_acento(resto)):  # contagem em algarismo no rótulo («7 recipientes»), não medida («de 3 puestos»)
            if m.group(2) not in ("para", "como"):
                contas.setdefault(m.group(2).rstrip("s"), set()).add(int(m.group(1)) / o["packs"])
        for nome, vs in vistos.items():
            if len(vs) == 1:
                razoes.setdefault(nome, set()).add(vs[0] / o["packs"])
    for nome, rs in razoes.items():
        if len(rs) > 1:
            erros.append(f"contagem de «{nome}» não acompanha a quantidade nas ofertas: {sorted(rs)} por pacote")
    # 3b. a contagem do rótulo («7 recipientes») vale para a página toda: «trae 9 recipientes» falha
    tn0 = _sem_acento(t)
    for nome, rs in contas.items():
        if len(rs) == 1:
            base = next(iter(rs))
            permitidos = {round(base * o["packs"]) for o in p["ofs"]}
            for m in re.finditer(r"(?<![\d.$])\b(\d+)\s+" + re.escape(nome) + r"s?\b", tn0):
                if int(m.group(1)) not in permitidos:
                    erros.append(f"contagem «{m.group(0)}» não bate com os rótulos ({sorted(permitidos)})")
    # 4. FAQ e objeções não citam outro produto nem outra categoria
    voc = _vocab(p)
    for d in (p.get("faq") or []) + (p.get("objeciones") or []):
        alvo = _sem_acento(limpo(d["q"] + " " + d["a"]))
        for oid, rx in PRODUTO_TERMOS.items():
            if oid != p["id"] and re.search(rx, alvo) and not re.search(rx, voc):
                erros.append(f"pergunta «{d['q']}» cita termo de {oid} ({rx})")
        for cid, rx in CANTO_TERMOS.items():
            if cid != p["canto"] and re.search(rx, alvo) and not re.search(rx, voc):
                erros.append(f"pergunta «{d['q']}» usa palavra do canto {cid}")
    # 5. envio descrito de um jeito só
    tn = _sem_acento(t)
    for m in re.finditer(r"env[i]os?\b[^.!?]{0,30}", tn):
        frase = m.group(0)
        if not frase.startswith(_sem_acento(ENVIO_CLIENTE)):
            erros.append(f"envio descrito fora do padrão «{ENVIO_CLIENTE}»: «{t[max(0, m.start() - 60):m.end()]}»")
    if _sem_acento(ENVIO_CLIENTE) not in tn:
        erros.append(f"a página não diz «{ENVIO_CLIENTE}»")
    m = re.search(r"\bexpres[so]?\b|\bprioritari", tn)
    if m:
        erros.append(f"promessa de envio sem regra: «{t[max(0, m.start() - 40):m.end() + 20]}»")
    return erros


def confere_rota(nome, h):
    """Home e cantos (revisão 4, I4.5): as mesmas proibidas e todo valor em pesos dentro de alguma escada."""
    r = _Leitor()
    r.feed(h)
    t = re.sub(r"\s+", " ", " ".join(r.txt))
    erros = confere_proibidas(t)
    for m, v in valores_pesos(t):
        if v not in TODOS_VALORES and not re.search(r"hasta\s*$", t[max(0, m.start() - 8):m.start()], re.I):
            erros.append(f"preço {m.group(0)} fora de todas as escadas: «{t[max(0, m.start() - 50):m.end() + 10]}»")
    if erros:
        ERROS_BUILD.append(f"build parado · {nome}: " + " | ".join(erros))
    return h


def confere_app_js(js):
    """Barra fixa, carrinho e formulário saem do app.js lendo dados.produtos[].ofs e dados.envio: nada de preço ou envio escrito à mão."""
    erros = []
    sem_notas = re.sub(r'<(span|p|li)[^>]*so-notas[^>]*>.*?</\1>', "", js)
    sem_notas = re.sub(r"/\*.*?\*/|^\s*//.*$", "", sem_notas, flags=re.S | re.M)  # comentários não chegam ao cliente
    for m in re.finditer(r"pesos\(\s*\d", sem_notas):
        erros.append(f"app.js formata um valor fixo: «{sem_notas[max(0, m.start() - 40):m.end() + 20]}»")
    lits = " ".join(x for x in re.findall(r"`[^`]*`|'[^'\n]*'", sem_notas) if not re.search(r"\dpx|^'\[", x))  # CSS e seletores não são texto
    erros += [f"app.js: {e}" for e in confere_proibidas(lits)]
    for m in re.finditer(r"\$\s?\d|\b\d{2,3}\.\d{3}\b", sem_notas):
        erros.append(f"app.js tem valor escrito à mão: «{sem_notas[max(0, m.start() - 40):m.end() + 20]}»")
    for m in re.finditer(r"[Ee]nv[ií]o\s+(gratis|express|prioritario)|\d+\s*d[ií]as h[aá]biles", sem_notas):
        erros.append(f"app.js descreve o envio fora do padrão: «{sem_notas[max(0, m.start() - 40):m.end() + 20]}»")
    return erros


def confere_pagina(p, h):
    r = _Leitor()
    r.feed(h)
    erros = []
    for b in r.blocos:
        rep = [k for k, n in Counter(b["imgs"]).items() if n > 1]
        if rep:
            erros.append(f"mesma cena 2× no bloco «{b['cls']}»: {rep}")
        rl = [k for k, n in Counter(b["legs"]).items() if n > 1]
        if rl:
            erros.append(f"mesma legenda 2× no bloco «{b['cls']}»: {rl}")
    mais = {k: n for k, n in r.imgs.items() if n > 2}
    if mais:
        erros.append(f"cena mais de 2× na página: {mais}")
    erros += confere_coerencia(p, " ".join(r.txt))
    if erros:
        ERROS_BUILD.append(f"build parado · {p['id']}: " + " | ".join(erros))
    txt = " ".join(r.txt)
    n_rec = len(re.findall(r"al recibir\b", txt, re.I))
    n_con = len(re.findall(r"consola de mano", txt, re.I))
    if n_rec > 4 or n_con > 2:
        AVISO_PAG.append(f"{p['id']}: «al recibir» {n_rec}×, «consola de mano» {n_con}×")
    return h

# ------------------------------------------------------------------ seções especiais dos 3 principais
ZONAS = [("rojo", "Pecho", "#E5342B"), ("azul", "Hombros", "#1E6BFF"), ("amarillo", "Espalda", "#FFD22E"), ("verde", "Tríceps", "#19A85B")]


def esp_tabla(p):
    zonas_btn = "".join(f'<button type="button" class="zona" data-zona="{k}" aria-pressed="false" style="--z:{c}"><i></i>{n}</button>' for k, n, c in ZONAS)
    zonas_r10 = "".join(f'<button type="button" class="zona" data-r10-add="{k}" style="--z:{c}"><i></i>{n}</button>' for k, n, c in ZONAS)
    pecas = [("Tabla plegable", "Dos mitades de plástico ABS con los huecos marcados por color.", "tabla"),
             ("2 asas", "Los mangos: se encajan en el color de la zona.", "mango")]
    pecas_html = "".join(f'<li class="peca" style="--i:{i}"><svg viewBox="0 0 120 90" aria-hidden="true" data-peca="{k}"></svg><b>{E(n)}</b><span>{E(d)}</span></li>' for i, (n, d, k) in enumerate(pecas))
    return f'''
  <section class="pg-sec cont demo-sec" id="demo-tabla">
    <div class="sec-tit"><span class="kicker">Demostración</span><h2>Elige la zona</h2><p>Toca una zona: se enciende en el cuerpo, los huecos de ese color se encienden en la tabla y los mangos se mueven a su sitio.</p></div>
    <div class="zona-demo" data-tabla-demo>
      <div class="zd-corpo"><svg viewBox="0 0 340 330" data-corpo aria-label="Mapa del cuerpo, de frente y de espalda" role="img"></svg></div>
      <div class="zd-tabla"><div class="tb-palco" data-tb-palco><div class="tb" data-tb><div class="tb-meia" data-meia="0"></div><div class="tb-meia dir" data-meia="1"></div></div></div>
        <div class="zd-ctrl"><div class="zonas" role="group" aria-label="Zonas">{zonas_btn}</div><button type="button" class="btn btn-sec btn-s" data-dobra aria-pressed="false">{ic("caja")}Doblar la tabla</button></div>
        <p class="zd-msg" data-tb-msg aria-live="polite">Arrastra la tabla para inclinarla. Toca una zona.</p></div>
      <div class="zd-rutina" data-zd-rutina><h3>Rutina de la zona</h3><p class="zd-vacia">Elige una zona y aquí aparecen 3 ejercicios con series y descanso.</p></div>
    </div>
    <p class="aviso-uso">{ic("info")}Guía de uso. No reemplaza la orientación de un profesional.<span class="so-notas"> El color de cada zona sigue lo impreso en la tabla <span class="conf">confirmar en la muestra</span></span></p>
  </section>

  <section class="pg-sec cont demo-sec" id="rutina-tabla">
    <div class="sec-tit"><span class="kicker">Tu rutina</span><h2>Tu rutina de 10 minutos</h2><p>Arma 3 zonas y elige el nivel. El cronómetro te lleva: 40 segundos de trabajo, 20 de descanso.</p></div>
    <div class="rutina10" data-rutina10>
      <div class="r10-arma"><h3>1 · Arma tus 3 zonas</h3><ol class="r10-slots" data-r10-slots><li></li><li></li><li></li></ol>
        <div class="zonas zonas-r10" role="group" aria-label="Agregar zona">{zonas_r10}</div>
        <button type="button" class="link-btn" data-r10-limpa>Empezar de nuevo</button>
        <h3>2 · Elige el nivel</h3><div class="niveis" role="radiogroup" aria-label="Nivel"><button type="button" role="radio" aria-checked="true" class="nivel on" data-nivel="0">Rodillas apoyadas</button><button type="button" role="radio" aria-checked="false" class="nivel" data-nivel="1">Clásica</button><button type="button" role="radio" aria-checked="false" class="nivel" data-nivel="2">Con pausa</button></div></div>
      <div class="r10-relogio"><svg viewBox="0 0 200 200" aria-hidden="true"><circle cx="100" cy="100" r="86" fill="none" stroke="rgba(255,255,255,.08)" stroke-width="12"/><circle data-r10-arco cx="100" cy="100" r="86" fill="none" stroke="var(--pg-hi)" stroke-width="12" stroke-linecap="round" pathLength="100" stroke-dasharray="0 100" transform="rotate(-90 100 100)"/></svg>
        <div class="r10-mostra"><span class="r10-fase" data-r10-fase>Listo</span><b data-r10-seg>10:00</b><span class="r10-ex" data-r10-ex>Arma tus 3 zonas</span></div>
        <div class="r10-btns"><button type="button" class="btn btn-acao" data-r10-play disabled>{ic("play")}<span>Empezar</span></button><button type="button" class="btn-ic claro" data-r10-reset aria-label="Reiniciar">{ic("reinicia")}</button></div>
        <ol class="r10-lista" data-r10-lista></ol></div>
    </div>
  </section>

  <section class="pg-sec cont">
    <div class="sec-tit"><span class="kicker">Lo que llega</span><h2>Lo que llega en la caja</h2><p>Pieza por pieza: la tabla y 2 asas. Abierta mide 59,5 × 18,3 cm y pesa 1,1 kg.<span class="so-notas"> Ficha Drop Latam 2200223: bandas e almofadas NÃO vêm; a bolsa preta das fotos do fornecedor não está no «incluye» <span class="conf">confirmar a bolsa</span></span></p></div>
    <ul class="pecas" data-pecas>{pecas_html}</ul>
  </section>

  <section class="pg-sec cont">
    <div class="bens">
      <div class="ben"><figure><img src="{IMGS["tabla-2"]}" alt="" loading="lazy">{ambientacao()}</figure><div><h3>En la sala o en el gimnasio del barrio</h3><p>Se dobla por la mitad para guardarla.<span class="so-notas"> Medidas doblada: {conf("[CONFIRMAR con la muestra]")}</span></p></div></div>
      <div class="ben inv"><figure><img src="{IMGS["tabla-3"]}" alt="" loading="lazy">{ambientacao()}</figure><div><h3>Entrena con alguien</h3><p>El dúo trae dos kits completos: una tabla para cada uno, la misma rutina y la cuenta baja a {pesos(p['ofs'][1]['cada']) if len(p['ofs']) > 1 else ''} cada una.</p></div></div>
    </div>
  </section>'''


def esp_cubos(p):
    formas = [("Duelo", "Dos jugadores, la misma carta. Gana quien toca la campana primero."),
              ("Relevos", "Por equipos: cada uno arma una cara y pasa el turno."),
              ("Contrarreloj", "Una persona, cinco cartas, el cronómetro corriendo."),
              ("Imita la cara", "Antes de armarla, hay que poner esa cara."),
              ("¿Cuándo te sentiste así?", "Para hablar en casa o en el aula, sin presión.")]
    formas_html = "".join(f'<li><span class="fm-n">{i}</span><b>{E(a)}</b><span>{E(b)}</span></li>' for i, (a, b) in enumerate(formas, 1))
    teclas = "".join(f'<button type="button" class="jg-tecla" data-jg-gira="{i}" aria-label="Girar cubo {i + 1}">{ic("gira", "ic ic-s")}<span>{i + 1}</span></button>' for i in range(4))
    cubos = "".join(f'<div class="cubo-cel"><div class="cubo" data-cubo="{i}" role="button" tabindex="0" aria-label="Cubo {i + 1}"></div></div>' for i in range(4))
    campana_svg = '<svg viewBox="0 0 120 80" aria-hidden="true"><rect x="10" y="58" width="100" height="16" rx="8" fill="#2E6FD6"/><path d="M22 58a38 38 0 0 1 76 0z" fill="#fff"/><rect x="54" y="10" width="12" height="12" rx="4" fill="#2E6FD6"/><rect x="58" y="20" width="4" height="8" fill="#9AA3B5"/></svg>'
    return f'''
  <section class="pg-sec cont">
    <div class="sec-tit"><span class="kicker">Así se juega</span><h2>Tres pasos. Treinta segundos.</h2></div>
    <ol class="tres-pasos"><li><span class="tp-n">1</span><b>Ves la carta</b><span>Sale una cara.</span></li><li><span class="tp-n">2</span><b>Armas la cara</b><span>Giras tus cubos hasta copiarla.</span></li><li><span class="tp-n">3</span><b>Tocas la campana</b><span>Primero que toca, gana la carta.</span></li></ol>
  </section>

  <section class="pg-sec demo-sec jogo-sec" id="demo-cubos">
    <div class="cont">
      <div class="sec-tit"><span class="kicker">Juega una ronda</span><h2>Arma la cara y toca la campana</h2><p>Arrastra cada cubo hacia los lados (o tócalo) para girarlo. Cuando la cara coincida con la carta, toca la campana.</p></div>
      <div class="jogo" data-jogo>
        <div class="jg-mesa"><div class="cubos-grade" data-jg-grade>{cubos}</div><div class="jg-teclas" role="group" aria-label="Girar cubos">{teclas}</div></div>
        <aside class="jg-hud">
          <div class="jg-modo" role="radiogroup" aria-label="Modo"><button type="button" role="radio" aria-checked="true" class="on" data-jg-modo="solo">Solo</button><button type="button" role="radio" aria-checked="false" data-jg-modo="reta">Reta a alguien</button></div>
          <div class="jg-carta-w"><span class="jg-rot">La carta</span><div class="jg-carta" data-jg-carta></div><span class="jg-carta-n" data-jg-carta-n></span></div>
          <div class="jg-placar" data-jg-placar></div>
          <p class="jg-msg" data-jg-msg aria-live="polite"></p>
          <button type="button" class="jg-campana" data-jg-campana>{campana_svg}<span>Tocar la campana</span></button>
          <div class="jg-fim" data-jg-fim hidden></div>
          <div class="jg-pie"><button type="button" class="link-btn" data-jg-reinicia>{ic("reinicia")}Reiniciar</button><button type="button" class="link-btn" data-jg-som aria-pressed="false">{ic("mudo")}<span>Sonido apagado</span></button></div>
        </aside>
      </div>
    </div>
  </section>

  <section class="pg-sec cont">
    <div class="sec-tit"><span class="kicker">Variantes</span><h2>5 formas de jugar</h2><p>Dinámicas sugeridas por nosotros. <span class="conf">confirmar con la guía del producto</span></p></div>
    <ol class="formas">{formas_html}</ol>
  </section>

  <section class="aula"><div class="cont aula-in">
    <figure><img src="{IMGS["cubos-3"]}" alt="Docente con niños en el aula usando el juego" loading="lazy">{ambientacao()}</figure>
    <div><span class="kicker">Para el aula y el consultorio</span><h2>Material para hablar de caras y emociones</h2>
      <p>En el aula o en consulta, puede servir para nombrar una cara, imitarla y contar cuándo se sintieron así.</p>
      <ul><li>Nombrar la emoción de la carta antes de armarla.</li><li>Imitar la cara y que el otro la adivine.</li><li>Contar un momento en que se sintieron así.</li></ul>
      <p class="aula-aviso">{ic("info")}<span>No es una terapia ni un instrumento de diagnóstico, y no reemplaza a un profesional.</span></p></div>
  </div></section>'''


def esp_soporte(p):
    legs = [("soporte-1", "Atrás, cada uno en su plan. La pantalla a la altura de los ojos."),
            ("soporte-4", "De noche, la película sigue sin que nadie sostenga nada."),
            ("soporte-5", "Se instala en minutos, con el carro detenido."),
            ("soporte-2", "Se engancha en las dos varillas del apoyacabezas."),
            ("soporte-3", "En la parada, todos afuera. El soporte se queda en su sitio.")]
    fotos = [(k, t) for k, t in legs if k in IMGS]
    edit = "".join(f'<figure class="ed-f ed-{i}"><img src="{IMGS[k]}" alt="{E(t)}" loading="lazy"><figcaption>{E(t)}</figcaption>{ambientacao() if amb_de(k) else ""}</figure>' for i, (k, t) in enumerate(fotos))
    return f'''
  <section class="pg-sec cont" id="demo-soporte">
    <div class="sec-tit"><span class="kicker">En la carretera</span><h2>Así se ve en el carro</h2><p>Puente festivo, visita a los abuelos, el trayecto largo de todos los días.</p></div>
    <div class="editorial n{len(fotos)}">{edit}</div>
  </section>
  <section class="pg-sec cont">
    <div class="sec-tit"><span class="kicker">Instalación</span><h2>Se instala en 3 pasos</h2><p>Siempre <b>con el carro detenido</b>.<span class="so-notas"> Sin herramientas <span class="conf">confirmar con la muestra</span></span></p></div>
    <ol class="tres-pasos inst"><li><span class="tp-n">1</span><b>Engancha</b><span>La base va en las dos varillas del apoyacabezas.</span></li><li><span class="tp-n">2</span><b>Estira</b><span>Abre el brazo a la distancia que quieras y bloquéalo.</span></li><li><span class="tp-n">3</span><b>Aprieta</b><span>La garra sujeta la tablet arriba y abajo. Gírala a gusto.</span></li></ol>
  </section>'''


ESPECIAIS = {"tabla": esp_tabla, "cubos": esp_cubos, "soporte": esp_soporte}


# ------------------------------------------------------------------ estudo de marca (português)
def pagina_marca():
    cols = []
    for mid in ["todero", "atino", "sirve"]:
        m = MARCAS[mid]
        rec = mid == D["recomendacao_marca"]["id"]
        sw = "".join(f'<li><i style="background:{c["hex"]}"></i><b>{E(c["nome"])}</b><code>{E(c["hex"])}</code><span>{E(c["papel"])}</span></li>' for c in m["cores"])
        tit, txt = m["fontes"]["titulo"], m["fontes"]["texto"]
        cols.append(f'''<article class="mc mc-{mid}{" rec" if rec else ""}">
  {'<span class="mc-rec">Recomendada</span>' if rec else ""}
  <div class="mc-logo claro">{LOGOS[mid]("claro")}</div>
  <div class="mc-logo neg">{LOGOS[mid]("neg")}</div>
  <div class="mc-logo escuro">{LOGOS[mid]("escuro")}</div>
  <div class="mc-icones">{icone(mid)}<span>Ícone / favicon</span></div>
  <h3>{E(m["nome"])}</h3>
  <p class="mc-slogan">«{E(m["slogan"])}»</p>
  <p class="mc-apoio">{E(m["frase_apoio"])}</p>
  <h4>Ideia</h4><p>{E(m["ideia"])}</p>
  <h4>Paleta</h4><ul class="mc-paleta">{sw}</ul>
  <h4>Tipos</h4><p class="mc-tipo-t">{E(tit.split(" (")[0])}</p><p class="mc-tipo-x">{E(txt.split(" (")[0])} · Ñandú, ¿cuánto cuesta? ¡Pagas al recibir!</p>
  <p class="mc-pq">{E(tit)}<br>{E(txt)}</p>
  <h4>Logotipo</h4><p>{E(LOGO_DESC.get(mid, m["logo"]))}</p>
  <h4>Efeito assinatura</h4><p>{E(m["efeito"])}</p>
  <h4>Checagem do nome</h4><p>{E(m["checagem"])}</p>
  <h4>Risco</h4><p>{E(m["risco"])}</p>
  <button type="button" class="btn btn-sec btn-s mc-ver" data-ver-marca="{mid}">Ver a loja com {E(m["nome"])}</button>
</article>''')

    margens = []
    for p in PRODS:
        n = p.get("notas", {})
        if not n.get("custo"):
            continue
        for o in p["ofs"]:
            custo = n["custo"] * o["unidades"]
            m, t, _ot = margem(o["preco"], custo, n.get("frete", 24000))
            cls = ' class="neg"' if m < 8000 else ""
            margens.append(f'<tr{cls}><td>{E(p["nome"])}</td><td>{E(o["rotulo"])}</td><td>{pesos(o["preco"])}</td><td>{pesos(custo)}</td><td>{pesos(m) if m >= 0 else "−" + pesos(-m)}</td><td>{pesos(t)}</td></tr>')
    vit = "".join(f'<tr><td><a href="#p-{p["id"]}">{E(p["nome"])}</a></td><td>{E(p["canto_nome"])}</td><td>{pesos(p["preco"])}</td><td><small>{E(p["notas"].get("fornecedor", ""))}</small></td><td>{E(p.get("status_fornecedor") or "a conferir")}</td></tr>' for p in PRODS)
    riscos = "".join(f"<li>{E(r)}</li>" for r in D["riscos"])
    reais = "".join(f'<figure><img src="{IMGS[k]}" alt="" loading="lazy"><figcaption>{nm}</figcaption></figure>' for k, nm in [("real-tabla", "Tábua · criativo do concorrente"), ("real-cubos", "Cubos · criativo do concorrente"), ("real-soporte", "Suporte · foto de anúncio")] if k in IMGS)
    cantos_txt = ", ".join(c["nome"] for c in CANTOS)
    return f'''
<section class="rota estudo" data-rota="marca" id="r-marca" hidden aria-label="Estudo de marca" lang="pt-BR">
  <div class="cont">
    <header class="est-cab"><span class="kicker">Estudo · 20/12/2026</span><h1>Três marcas para o lojão</h1>
      <p>Mesmo sistema de loja (home no formato Mercado Livre, cantos da casa e um molde único de página de produto). Muda o nome, o logotipo, a paleta, os tipos e o gesto de marca. Use a barra de cima para ver a loja inteira vestida com cada uma.</p></header>
    <div class="mc-grade">{"".join(cols)}</div>

    <section class="est-bloco rec-bloco"><h2>Recomendação: {E(MARCAS[D["recomendacao_marca"]["id"]]["nome"])}</h2><p>{E(D["recomendacao_marca"]["porque"])}</p><p><b>Segunda opção:</b> {E(D["recomendacao_marca"]["segunda"])}</p></section>

    <section class="est-bloco"><h2>Como a loja cresce sem mexer no código</h2>
      <ul class="est-lista">
        <li><b>Arquivo único:</b> <code>lojao/produtos.json</code>. Cada produto é um objeto (id, nome, canto, ofertas 1/2/3, dor, solução, ficha, FAQ, imagens, cena e notas de validação). Rodar <code>python3 lojao/build.py</code> gera a home, as páginas de canto e a página de cada produto.</li>
        <li><b>Imagens:</b> <code>arte/lojao/img/&lt;chave&gt;.jpg</code>. Produto sem a primeira imagem fica fora da vitrine até a foto chegar.</li>
        <li><b>Cantos de agora:</b> {E(cantos_txt)}. Canto ganha página quando entra o primeiro produto dele; com 2 ganha bloco menor na home, atalho e item de menu; com 3 ou mais, a faixa completa. Com 1 só, fica fora da home e do menu (o produto segue na busca e nos relacionados).</li>
        <li><b>Campos novos por produto:</b> <code>cena</code> (lista de cenas de uso, cada uma chave ou [chave, legenda]; com 2 ou mais a página ganha a galeria «Así se usa»), <code>estudio</code> (foto de estúdio), <code>criativos_ref</code> (lista de {{titulo, metricas, pasta}}, só nas Notas) e <code>status_fornecedor</code> («igual» ou «parecido», só nas Notas). Sem <code>imagens</code>, a galeria é estúdio, solução e detalhe (<code>n-&lt;slug&gt;-estudio/-solucion/-detalle</code>); os banners usam antes, solução e detalhe; o fecho usa o detalhe.</li>
        <li><b>Página de produto:</b> molde drop (galeria, caixa de compra com escada, banner do problema, faixa de oferta, banner da solução, benefícios, passos, banner do detalhe, bloco de oferta, ñapa, o que chega, «Otros vs.», confiança, sim/não, perguntas, fecho com foto e relacionados). Tábua, cubos e suporte ganham seções próprias dentro do molde. Item com [CONFIRMAR] só aparece com Notas.</li>
      </ul></section>

    <section class="est-bloco"><h2>Como a loja se mantém congruente</h2><ul class="est-lista">{"".join(f"<li>{E(x)}</li>" for x in HOME["layout"])}</ul></section>

    <section class="est-bloco"><h2>Ofertas e margem (não aparece na loja)</h2><p>Fórmula do JSON: margem conservadora = 0,6 × (preço − custo) − 1,4 × frete; teto de mídia = 70% dela. Custo = custo por unidade × unidades da oferta. Linhas em vermelho: margem abaixo de 8.000.</p>
      <div class="tab-w"><table class="est-tab"><thead><tr><th>Produto</th><th>Oferta</th><th>Preço</th><th>Custo</th><th>Margem conservadora</th><th>Teto de mídia</th></tr></thead><tbody>{"".join(margens)}</tbody></table></div></section>

    <section class="est-bloco"><h2>Pendências antes de ir ao ar</h2>
      <ul class="est-lista">
        <li><b>[CONFIRMAR] na loja (só aparece com Notas):</b> prazo de entrega por cidade, cobertura de envio por cidade, política de trocas e garantia, razão social, NIT, endereço e e-mail, conteúdo exato de cada kit, medidas, peso máximo da tábua, faixa real da garra do suporte, idade e número de jogadores dos cubos, mapa cor → zona impresso na tábua.</li>
        <li><b>Vitrine só com o que existe:</b> os {len(PRODS)} produtos abaixo têm fornecedor mapeado na Drop Latam. Todos seguem a regra de preço de 20/12: o maior entre a oferta do concorrente e custo + 89.333 (margem conservadora ≥ 20.000 com frete 24.000), em …900; kits de 2 e 3 com desconto real e margem ≥ 30.000 (lojao/precos_drop.py). Custo, fornecedor e margens de cada um estão nas Notas da página do produto.</li>
        <li><b>Atenção por item:</b> o roscador tem só 4 unidades num único fornecedor; o cinturão só fecha a conta com 2 pares; a caneca da Drop Latam não cita a escova do anúncio; o comedouro disponível é outro modelo; as luzes solares disponíveis não são a lanterna do anúncio e o número de unidades do pack muda a conta.</li>
        <li><b>Nome:</b> SIC (classe 35), RUES, Instagram, TikTok e compra do domínio para a marca escolhida.</li>
        <li><b>Imagens:</b> cenas e fotos de estúdio geradas por IA. Pessoas usando produto levam a etiqueta «Foto de ambientación». Antes de anunciar, trocar pela foto da amostra onde o produto real for diferente.</li>
        <li><b>Rastreio:</b> «Rastrea tu pedido» fica fora do cabeçalho até existir rastreio real.</li>
      </ul>
      <div class="tab-w"><table class="est-tab"><thead><tr><th>Produto</th><th>Canto</th><th>Preço na loja</th><th>Fornecedor</th><th>Modelo × foto</th></tr></thead><tbody>{vit}</tbody></table></div></section>

    <section class="est-bloco"><h2>Riscos</h2><ul class="est-lista">{riscos}</ul></section>

    <section class="est-bloco"><h2>Referência do produto real</h2><p>Criativos de concorrentes usados como referência para gerar as cenas. Não entram na loja (têm marca, preço riscado e textos de terceiros).</p><div class="reais">{reais}</div></section>

    <section class="est-bloco creditos"><h2>Quem fez o quê</h2>
      <ul><li><b>Fable</b> planejou as três marcas, o sistema da home e o ângulo de cada produto (docs/lojao.json).</li>
      <li><b>GPT</b> gerou as imagens: banners, cenas dos produtos e fotos de estúdio da vitrine.</li>
      <li><b>Sonnet</b> fez as referências, o catálogo e a anatomia medida da home do Mercado Livre.</li>
      <li><b>Opus</b> montou esta prévia: loja, cantos, páginas de produto, demonstrações, carrinho e este estudo.</li></ul></section>
  </div>
</section>'''


# ------------------------------------------------------------------ notas e tour (português)
def li(xs):
    return "<ul>" + "".join(f"<li>{x}</li>" for x in xs) + "</ul>"


TODOS_VALORES.update(o[k] for p in PRODS for o in p["ofs"] for k in ("preco", "cada", "ahorro", "por_pack"))
HOME_HTML = confere_rota("inicio", home())
_precos = sorted(p["preco"] for p in PRODS)
_n_par = sum(1 for p in PRODS if (p.get("status_fornecedor") or p.get("notas", {}).get("status")) == "parecido")
_n_igual = sum(1 for p in PRODS if (p.get("status_fornecedor") or p.get("notas", {}).get("status")) == "igual")
_n_esp = sum(1 for p in PRODS if p.get("especial"))
_n_prod_bn = sum(1 for _, a in SLIDES_OK if a.startswith("p-"))
_caros = [p for p in PRODS if p.get("notas", {}).get("ref_concorrente") and p["preco"] > p["notas"]["ref_concorrente"] * 1.25]
NOTAS = {
    "inicio": li([
        "Home no esqueleto do Mercado Livre medido: contêiner de 1200 px, 16 px entre cartões, banner largo de 360 px, cartão com foto quadrada e preço grande. As laterais são só o fundo neutro. Só a home tem cara de Mercado Livre; as páginas de produto seguem o molde drop.",
        f"Vitrine = os {len(PRODS)} produtos com fornecedor mapeado na Drop Latam ({_n_esp} com página especial + {len(PRODS) - _n_esp} no molde drop). Modelo do fornecedor × foto: {_n_igual} «igual», {_n_par} «parecido» (conferir a foto do fornecedor antes de anunciar; o link está nas Notas de cada produto), o resto ainda não comparado.",
        f"{len(CANTOS)} cantos: " + E(", ".join(f'{c["nome"]} ({c["n"]})' for c in CANTOS)) + ". "
        + (("Canto com 1 produto só não ganha bloco na home, atalho, menu nem rodapé (revisão 2, I3): " + E(", ".join(c["nome"] for c in CANTOS_SO))
            + ". O produto continua na busca, em «Elegidos de la semana», nos relacionados de Patio y jardín, Baño e Cocina e na página do canto (link pelo caminho de migalhas). Volta sozinho quando o canto tiver 2 produtos.") if CANTOS_SO else "Todos os cantos têm 2 ou mais produtos."),
        f"Carrossel sem autoplay: {len(SLIDES_OK)} banners, {_n_prod_bn} de produto (" + E(", ".join(t for t, a in SLIDES_OK if a.startswith("p-"))) + "); os outros são de canto (" + E(", ".join(t for t, a in SLIDES_OK if a.startswith("canto-"))) + ") e o do pagamento na porta.",
        "As faixas repetem produtos em recortes diferentes (Elegidos, Llevando dos, Para la casa, Hasta $120.000), como o Mercado Livre.",
        f"Preços pela regra de 20/12 (max(concorrente, custo + 89.333) em …900): de {pesos(_precos[0])} a {pesos(_precos[-1])} na oferta de 1. Quando o custo não deixava margem, o preço subiu acima do concorrente (decisão de 20/12: manter o produto e trabalhar a margem). Mais de 25% acima da referência do concorrente: "
        + E(", ".join(f'{p["nome"]} {pesos(p["preco"])} (ref. {pesos(p["notas"]["ref_concorrente"])})' for p in _caros)) + ". Escolher quais vão para anúncio primeiro.",
        "Faixa de confiança sem Notas: só o que é verdade hoje (Pagas al recibir, Te confirmamos por WhatsApp, Un pago por paquete). «Envío gratis» não é afirmado em lugar nenhum; o cabeçalho diz «Envío a · Tu ciudad» e o envio aparece como «por transportadora».",
        "Selos «por confirmar» e itens com [CONFIRMAR] (medida, material, capacidade, prazo, trocas, dados da empresa) só aparecem com Notas ligado. Sem Notas, o item, a linha ou a frase inteira some; a seção que fica vazia some junto.",
        "Fotos (revisão 3): galeria = estúdio, solução, detalhe; banner do problema = antes; «Cómo funciona» = 3 cenas diferentes; cada cena aparece no máximo 2 vezes por página, então o banner da solução vira painel na cor do canto, o banner do detalhe e a foto do fecho saem quando a cena já foi usada 2 vezes (build falha se passar).",
        "Página de produto no esqueleto dos concorrentes (docs/ARQUITETURA-CONCORRENTES.md e docs/APLICACAO-SINTESE-4.md, 20/12): manchete do anúncio e, logo abaixo, a escada de ofertas com «Pagas al recibir» (1ª tela do celular); galeria abrindo na cena de solução (produto no ambiente) → estúdio → detalhe (vídeo só com arquivo real); problema → solução → passos com foto (prova cedo); benefícios; «¿Te sirve?» (medir, o que vem, ficha e envio) antes da oferta; «Lo que todos preguntan antes de pedir» com a dúvida nº 1 aberta e as outras fechadas; bloco de oferta com a ñapa; «Así va tu pedido»; «Contra lo que haces hoy»; «Fotos de clientes» vazio (só Notas). Formulário com departamento (32 + Bogotá D.C.) e resumo de quantidade, total, envio e pagamento. O build para se preço/quantidade sair da escada, se FAQ/objeção citar outro produto ou canto, ou se o envio for descrito de outro jeito.",
        "Vídeo (revisão 3): sem MP4 real nada simula vídeo. «Míralo en acción», o item de vídeo da galeria e o unboxing só aparecem para o cliente quando o arquivo existir; até lá ficam nas Notas como «slot de vídeo · falta vídeo real (gravar con muestra o generar)». A aba «Recursos adicionales» da Drop Latam não tem vídeo em nenhum produto conferido, gamepad incluído. Vídeo de concorrente nunca entra. Arquivo novo: lojao/video/<id>-<galeria|accion|unboxing>.mp4 em «videos.<slot>.src».",
    ]),
    "marca": li(["Página de estudo, fora da loja. A barra de cima troca a marca da loja inteira (nome, logotipo, cores e fontes).", "Logotipos desenhados em SVG; na versão final o texto vira curvas.",
                 f"Números de 20/12: {len(PRODS)} produtos, {len(CANTOS)} cantos ({len(CANTOS_VIS)} com bloco na home), {len(SLIDES_OK)} banners no carrossel, preços de {pesos(_precos[0])} a {pesos(_precos[-1])} na oferta de 1, {_n_par} produtos «parecido» a conferir com a foto do fornecedor."]),
}
for c in CANTOS:
    NOTAS[f"canto-{c['id']}"] = li([
        f"Página de canto gerada de produtos.json: {c['n']} produto(s) agora. Cada produto novo com canto «{E(c['id'])}» entra aqui sozinho.",
        *(["Canto de 1 produto (revisão 2, I3): sem bloco na home, sem atalho, sem item no menu e no rodapé. Decisão: manter o canto separado em vez de juntar num vizinho («Casa y arreglos» misturaria o roscador com produtos de banheiro e lavanderia sem ganho de busca). O produto aparece na busca, em «Elegidos de la semana» e nos relacionados; volta ao menu quando entrar o 2º produto de ferramenta com fornecedor na Drop Latam."] if not c["vis"] else []),
        "Formato «el problema → la solución»: uma dor por produto, sem texto genérico de categoria.",
        "Cena do canto: " + ("banner/cena gerada (ambientação)." if c["tem_cena"] else "ainda não tem cena própria; a capa fica na cor do canto (com 3+ produtos, uma composição deles). Pedir uma cena ao GPT."),
    ])

EXTRA_NOTA = {
    "tabla": ["«Elige la zona»: a zona acende no mapa do corpo, os furos da cor acendem na tábua 3D e os mangos encaixam. O mapa cor → zona precisa ser conferido na amostra.",
              "«Tu rutina de 10 minutos»: 3 zonas, nível e cronômetro de 40 s/20 s. A guia em PDF precisa de revisão de um profissional antes de publicar."],
    "cubos": ["Jogo em CSS 3D: uma única perspectiva na grade 2×2, cada cubo com preserve-3d e faces a meia aresta; em repouso a face da frente fica no plano da grade, então as quatro formam a cara sem degrau.",
              "Modo «Reta a alguien»: os dois passam o celular, mesma carta, vence o menor tempo, melhor de 3. Som só se ligar."],
    "soporte": ["Sem demonstração interativa (reprovada). No lugar, galeria editorial de fotos ambientadas com legenda curta; medidas e compatibilidade só na ficha técnica."],
}


def nota_produto(p):
    n = p.get("notas", {})
    linhas = []
    if n.get("custo"):
        for o in p["ofs"]:
            custo = n["custo"] * o["unidades"]
            m, t, ot = margem(o["preco"], custo, n.get("frete", 24000))
            mtxt = pesos(m) if m >= 0 else "−" + pesos(-m)
            linhas.append(f'<tr><td>{E(o["rotulo"])}</td><td>{pesos(o["preco"])}</td><td>{pesos(custo)}</td><td>{pesos(ot)}</td><td>{mtxt}</td><td>{pesos(t)}</td><td>{pesos(o["ahorro"])}</td></tr>')
    tab = (f'<table class="nv-tab"><thead><tr><th>Oferta</th><th>Preço</th><th>Custo</th><th>Margem otim.</th><th>Margem cons.</th><th>Teto mídia</th><th>«Ahorras»</th></tr></thead><tbody>{"".join(linhas)}</tbody></table>'
           f'<p class="nv-pe">Frete {pesos(n.get("frete", 24000))} · otimista 0,75 × (preço − custo) − frete · conservadora 0,6 × (preço − custo) − 1,4 × frete. {E(n.get("regra_preco", ""))}</p>') if linhas else ""
    cri = n.get("criativos") or []
    cri_html = (li([E(x) for x in cri]) + (f'<p class="nv-pe">Pasta: <code>{E(n.get("pasta", ""))}</code></p>' if n.get("pasta") else "")) if cri else "<p>Sem criativo de referência levantado ainda.</p>"
    refs = p.get("criativos_ref") or []
    if refs:
        cri_html += "<h5>Criativos que estão rodando (referência)</h5>" + li([
            f'<b>{E(r.get("titulo", ""))}</b>' + (f' · {E(r["metricas"])}' if r.get("metricas") else "") + (f'<br><code>{E(r["pasta"])}</code>' if r.get("pasta") else "")
            for r in refs if isinstance(r, dict)])
    st = p.get("status_fornecedor")
    st_txt = {"igual": "igual ao da foto", "parecido": "parecido, não igual ao da foto: ajustar foto ou texto antes de anunciar"}.get(st, "ainda não comparado com a foto")
    preco_nota = ("Preço pela regra de 20/12: P1 = max(oferta do concorrente, custo + 89.333) em …900; 2 = max(2C + 106.000, 1,5 × P1); 3 = max(3C + 106.000, 2 × P1) (lojao/precos_drop.py). "
                  + (f'Ref. do concorrente: {pesos(n["ref_concorrente"])}. ' if n.get("ref_concorrente") else "")
                  + (f'Drop Latam id {n["drop_id"]} · <a href="{E(n["link"])}" target="_blank" rel="noopener">abrir produto</a> · estoque {E(n.get("estoque") or "não lido")}. ' if n.get("drop_id") else "")
                  + (E(n["nota_custo"]) if n.get("nota_custo") else ""))
    extra = li(EXTRA_NOTA.get(p.get("especial"), [])) if p.get("especial") in EXTRA_NOTA else ""
    # 20/12 · arquitetura dos concorrentes: o que cada bloco novo mostra para o cliente e o que falta
    obs = p.get("objeciones") or []
    ob_vis = sum(1 for d in obs if frases(tok(p, d["a"]))[1])
    vids = p.get("videos") or {}
    vid_txt = "; ".join(f'{t}: ' + ("vídeo real no ar" if tem_video(p, t) else "slot de vídeo · falta vídeo real (gravar con muestra o generar); sem o arquivo, não aparece para o cliente")
                        for t in ("galeria", "accion", "unboxing") if t in vids)
    ns = p.get("numeros") or []
    ns_vis = sum(1 for v, r in ns if not oculto(v, r))
    med = p.get("medir")
    vs_ = p.get("vs_hoy") or {}
    arq = li([
        f'Manchete do anúncio no topo: «{E(p.get("gancho_anuncio", "—"))}»' + (f' (criativo de referência: {E(p["criativos_ref"][0].get("titulo", ""))})' if p.get("criativos_ref") else ""),
        f"Objeções: {ob_vis} de {len(obs)} cartões visíveis sem Notas; o resto depende de [CONFIRMAR].",
        f'Contra lo que haces hoy: «{E(vs_.get("hoy", "—"))}», {sum(1 for f in vs_.get("filas", []) if not oculto(tok(p, f[2])))} de {len(vs_.get("filas", []))} linhas visíveis.' if vs_ else "Sem comparação por produto (usa «Otros vs.»).",
        (f'«¿Te sirve?» · Mide antes de pedir: desenho «{E(med["tipo"])}», {sum(1 for a, b in med.get("medidas", []) if not oculto(a, b))} de {len(med.get("medidas", []))} medidas confirmadas.' if med else "Sem bloco de medida (não é produto de encaixe)."),
        (f"Faixa de números: {ns_vis} de {len(ns)} confirmados" + (" (aparece para o cliente)." if ns_vis >= 3 else " (só nas Notas até ter 3 confirmados).") if ns else "Faixa de números: sem 3 dados confirmados na ficha; não aparece."),
        f"Vídeo · {vid_txt}." if vid_txt else "Vídeo: sem slot.",
        (f'Roteiro de prova (guion_prueba): {E(p["guion_prueba"]["estrutura"])}, {len(p["guion_prueba"]["tomadas"])} tomadas; aparece em «Míralo en acción» com Notas ligado.' if p.get("guion_prueba") else "Sem roteiro de prova."),
        "Fotos de clientes: bloco vazio, só nas Notas, até a primeira entrega com foto autorizada.",
    ])
    confere = ""
    if st == "parecido":  # revisão 2 (I6): imagem gerada a partir do modelo parecido; conferir antes de anunciar
        lk = n.get("link")
        confere = (f'<p class="nv-alerta"><b>Conferir foto do fornecedor:</b> ' + (f'<a href="{E(lk)}" target="_blank" rel="noopener">{E(lk)}</a>' if lk else "link não registrado")
                   + ' · imagem da loja gerada a partir do modelo parecido; conferir antes de anunciar.</p>')
    return f'''<div class="nv">
<h4>Validação · {E(p["nome"])}</h4>
<p><b>Fornecedor:</b> {E(n.get("fornecedor", "—"))} · <b>custo por unidade:</b> {pesos(n["custo"]) if n.get("custo") else "—"} · <b>modelo:</b> {E(st_txt)}</p>
{confere}
<p>{preco_nota}</p>
{tab}
<h5>Criativos de referência</h5>{cri_html}
<h5>Página no padrão dos concorrentes (20/12)</h5>{arq}
<div class="nv-fhf"><div><h5>Fato</h5>{li([E(x) for x in n.get("fato", [])])}</div><div><h5>Hipótese</h5>{li([E(x) for x in n.get("hipotese", [])])}</div><div><h5>Falta validar</h5>{li([E(x) for x in n.get("falta", [])])}</div></div>
{extra}
</div>'''


for p in PRODS:
    NOTAS[f"p-{p['id']}"] = nota_produto(p)

TOUR = [
    {"rota": "inicio", "sel": ".pv-marcas", "t": "Troque a marca", "o": "Todero, Atino ou Sirve: muda nome, logotipo, cores e fontes da loja inteira. O sistema é o mesmo nas três."},
    {"rota": "inicio", "sel": ".cab", "t": "Cabeçalho de lojão", "o": "Busca grande que funciona (digite «perro», «tinto» ou «viaje»), envio para a cidade do cliente, categorias por canto da casa e carrinho com contador."},
    {"rota": "inicio", "sel": ".car-wrap", "t": "Carrossel e confiança", "o": f"{len(SLIDES_OK)} banners: {len(SLIDES_OK) - _n_prod_bn} de canto ou da loja, só {_n_prod_bn} de produto. Troca por seta, ponto ou arrasto. Os cartões do pagamento na entrega sobem sobre o banner."},
    {"rota": "inicio", "sel": ".atalhos", "t": "Cantos da casa", "o": "A loja se organiza por canto e momento: " + ", ".join(c["nome"] for c in CANTOS_VIS) + "."},
    {"rota": "inicio", "sel": ".cantos-home", "t": "Cada canto, um bloco", "o": "Cena do canto e a faixa dos produtos dele. Produto novo no JSON aparece aqui sozinho."},
    {"rota": "canto-mascotas", "sel": ".ps-lista", "t": "Página de canto", "o": "Uma dor por produto: o problema à esquerda, a solução à direita, com preço e botão de adicionar."},
    {"rota": "p-termo", "sel": ".pdp", "t": "Página de produto · molde único", "o": "Todo produto tem página: galeria, caixa de compra com a escada de oferta e «Pagas al recibir». Ligue «Notas» para ver custo, margem, criativos e o que falta validar."},
    {"rota": "p-tabla", "sel": "#demo-tabla", "t": "Tábua · elige la zona", "o": "Toque numa zona: o corpo acende, os furos acendem e os mangos encaixam. Arraste a tábua para inclinar."},
    {"rota": "p-cubos", "sel": "#demo-cubos .jogo", "t": "Cubos · jogo alinhado", "o": "Arraste ou toque nos cubos até a cara bater com a carta e toque a campainha. Experimente «Reta a alguien»."},
    {"rota": "p-soporte", "sel": "#demo-soporte", "t": "Suporte · fotos de uso", "o": "Sem demonstração: galeria grande de fotos no carro, com legenda curta. Medidas só na ficha técnica."},
    {"rota": "p-soporte", "sel": ".cab-carro", "t": "Carrinho por pacote", "o": "Peça produtos de fornecedores diferentes: o carrinho separa os pacotes e mostra quanto se paga na porta em cada um."},
    {"rota": "marca", "sel": ".mc-grade", "t": "Estudo das marcas", "o": "As três lado a lado, a recomendação, a margem de cada oferta, as pendências e quem fez o quê."},
]
TOUR = [t for t in TOUR if t["rota"] in ("inicio", "marca") or t["rota"][2:] in PID or t["rota"][6:] in CID]

# ------------------------------------------------------------------ montagem
dados = {
    "produtos": [{"id": p["id"], "nome": p["nome"], "largo": p["largo"], "canto": p["canto"], "cantoNome": p["canto_nome"], "preco": p["preco"],
                  "img": p["img"], "img2": p["img2"], "ofs": [{k: v for k, v in o.items() if k != "rot_conf"} for o in p["ofs"]], "pre": p["pre"], "pac": p["pac"], "kw": p.get("kw", ""),
                  "problema": p["problema_corto"], "ref": False, "napa": limpo(p["napa"]) if p.get("napa") else ""} for p in PRODS],
    "cantos": [{"id": c["id"], "nome": c["nome"], "frase": c["frase"], "itens": c["itens"], "vis": c["vis"]} for c in CANTOS],
    "marcas": {mid: {"nome": m["nome"], "slogan": m["slogan"], "apoio": m["frase_apoio"]} for mid, m in MARCAS.items()},
    "notas": NOTAS,
    "tour": TOUR,
    "dim": DIM,
    "envio": {"cliente": ENVIO_CLIENTE, "plazo": ENVIO_PLAZO},
}

css = (SRC / "style.css").read_text(encoding="utf-8")
js = (SRC / "app.js").read_text(encoding="utf-8")
_ejs = confere_app_js(js)
if _ejs:
    raise SystemExit("build parado · app.js: " + " | ".join(_ejs))
FONTES = ("https://fonts.googleapis.com/css2?family=Big+Shoulders+Display:wght@700;800;900&family=Chivo:wght@400;500;700"
          "&family=Unbounded:wght@600;700;800&family=Hanken+Grotesk:wght@400;500;700&family=Anybody:wdth,wght@125..150,700..900"
          "&family=Instrument+Sans:wght@400;500;700&family=IBM+Plex+Mono:wght@500;600&display=block")

marca_btns = "".join(f'<button type="button" class="pv-m{" on" if mid == "todero" else ""}" data-marca="{mid}" aria-pressed="{"true" if mid == "todero" else "false"}">{E(MARCAS[mid]["nome"])}</button>' for mid in ["todero", "atino", "sirve"])
pv_prods = "".join(f'<option value="p-{p["id"]}">{E(p["nome"])}</option>' for p in PRODS)
pv_cantos = "".join(f'<option value="canto-{c["id"]}">{E(c["nome"])}</option>' for c in CANTOS)
dados_json = json.dumps(dados, ensure_ascii=False).replace("</", "<\\/")

pagina = f'''<!DOCTYPE html>
<html lang="es-CO" class="carregando" data-marca="todero">
<head>
<meta charset="utf-8">
<title>Lojão · prévia</title>
<meta name="claude:search" content="Prévia navegável de uma loja online de várias categorias com pagamento na entrega na Colômbia. A loja é organizada por cantos da casa, com home no formato de marketplace, página para cada produto e carrinho por pacote. Inclui um estudo que compara três opções de marca.">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="{FONTES}">
<style>
{css}
</style>
</head>
<body data-rota="inicio">
<a class="pular" href="#principal">Saltar al contenido</a>
<div class="pv-bar" lang="pt-BR" role="region" aria-label="Controles da prévia">
  <div class="pv-in">
    <span class="pv-tag">Prévia</span>
    <div class="pv-marcas" role="group" aria-label="Marca">{marca_btns}</div>
    <nav class="pv-pags" aria-label="Páginas da prévia"><a href="#inicio">Home</a>
      <label class="pv-sel"><span class="sr">Ir para um canto</span><select data-pv-ir><option value="">Cantos</option>{pv_cantos}</select></label>
      <label class="pv-sel"><span class="sr">Ir para um produto</span><select data-pv-ir><option value="">Produtos</option>{pv_prods}</select></label>
      <a href="#marca">Estudo de marca</a></nav>
    <button type="button" class="pv-btn" data-notas aria-expanded="false" aria-controls="pv-notas">Notas</button>
    <button type="button" class="pv-btn" data-tour>Ver o tour</button>
  </div>
  <div class="pv-notas" id="pv-notas" hidden><div class="pv-notas-in" data-notas-corpo></div></div>
</div>
{cabecalho()}
<main id="principal">
{HOME_HTML}
{"".join(confere_rota("canto-" + c["id"], pagina_canto(c)) for c in CANTOS)}
{"".join(confere_pagina(p, pagina_produto(p)) for p in PRODS)}
{pagina_marca()}
</main>
{rodape()}

<div class="veu" data-veu hidden></div>
<aside class="gaveta" data-gaveta role="dialog" aria-modal="true" aria-label="Carrito" aria-hidden="true" tabindex="-1">
  <div class="gv-cab"><h2>Tu carrito</h2><button type="button" class="btn-ic" data-fecha-carro aria-label="Cerrar carrito">{ic("x")}</button></div>
  <div class="gv-corpo" data-gv-corpo></div>
  <div class="gv-pe" data-gv-pe></div>
</aside>
<aside class="gaveta pedido" data-pedido role="dialog" aria-modal="true" aria-label="Tu pedido" aria-hidden="true" tabindex="-1">
  <div class="gv-cab"><h2>Pide y paga al recibir</h2><button type="button" class="btn-ic" data-fecha-pedido aria-label="Cerrar pedido">{ic("x")}</button></div>
  <div class="gv-corpo pd-corpo" data-pd-corpo></div>
</aside>
<div class="barra-compra" data-barra-compra hidden><div class="bc-tx"><b data-bc-nome></b><span data-bc-preco></span><small data-bc-q></small></div><button type="button" class="btn btn-acao" data-bc-btn>Pedir ahora</button></div>
<div class="toast" data-toast role="status" aria-live="polite"></div>
<div class="tour-anel" data-tour-anel hidden></div>
<div class="tour-card" data-tour-card lang="pt-BR" role="dialog" aria-label="Tour da prévia" hidden></div>
<script type="application/json" id="dados">{dados_json}</script>
<script>
{{
{js}
}}
</script>
</body>
</html>
'''


def _com_dim(m):
    tag = m.group(0)
    if " width=" in tag:
        return tag
    w, h = DIM.get(m.group(1), (0, 0))
    return tag[:-1] + f' width="{w}" height="{h}">' if w else tag


pagina = re.sub(r'<img src="(img/[^"]+)"[^>]*>', _com_dim, pagina)
for _p in PRODS:  # texto do cliente que, sem os selos, ficaria com resto de rótulo («Medidas: .»)
    for _x in _p["si"] + _p["no"] + [b for _, b in _p["ficha"]] + [d["a"] for d in _p["faq"]]:
        _l = limpo(_x)
        if not so_notas(_x) and re.search(r":\s*[.,]|\s[.,]$|^[.,]", _l):
            print(f"  (aviso de texto: {_p['id']}: «{_l}»)")
print("  sobra para o cliente (sem Notas) · benefícios / «lo que sí» / passos / faq:")
for _p in PRODS:  # revisão 2 (B1.4): produto com menos de 3 benefícios ou 2 «sí» visíveis precisa de frase sem dado
    _b = sum(1 for _, t, x in (_p.get("beneficios") or []) if not oculto(t, x))
    _s = sum(1 for x in _p["si"] if not oculto(x))
    _ps = sum(1 for t, x in (_p.get("pasos") or []) if not oculto(t, x))
    _f = sum(1 for d in _p["faq"] if frases(d["a"])[1])
    _alerta = " ← reescrever" if ((_p.get("beneficios") and _b < 3) or _s < 2) else ""
    print(f"    {_p['id']:<18} {_b}/{len(_p.get('beneficios') or [])} · {_s}/{len(_p['si'])} · {_ps}/{len(_p.get('pasos') or [])} · {_f}/{len(_p['faq'])}{_alerta}")
if ERROS_BUILD:
    raise SystemExit("\n".join(ERROS_BUILD))
(AQUI / "index.html").write_text(pagina, encoding="utf-8")
tot = (AQUI / "index.html").stat().st_size + sum(f.stat().st_size for f in SAIDA.iterdir())
for _a in AVISO_PAG:
    print("  aviso de repetição:", _a)
print(f"{len(PRODS)} produtos · {len(CANTOS)} cantos · index.html {(AQUI / 'index.html').stat().st_size / 1024:.0f} KB · img/ {len(list(SAIDA.iterdir()))} arquivos · total {tot / 1024 / 1024:.2f} MB")

# revisão 4 (I4.6): coerência em tempo de execução (barra fixa, caixa, botões, carrinho com «+», formulários) contra a escada.
# Leva ~3 min para os 35 produtos: roda com «python3 build.py --completo» (ou LOJAO_COMPLETO=1); IDS=potes,solar limita os produtos.
if "--completo" in __import__("sys").argv or __import__("os").environ.get("LOJAO_COMPLETO"):
    _rt = subprocess.run(["node", str(AQUI / "confere_runtime.cjs")], capture_output=True, text=True)
    print(_rt.stdout.strip())
    if _rt.returncode != 0:
        raise SystemExit("build parado · tempo de execução:\n" + (_rt.stdout + _rt.stderr).strip()[-3000:])
