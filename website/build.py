#!/usr/bin/env python3
"""
Emberdawn player website builder
================================

Builds the GitHub Pages site at the repo root:

    index.html            the front door: choose a world
    brightvale.html       Brightvale (400 AA, West Marches)
    old-armis.html        Old Armis (4850 AF)
    shattered-crown.html  The Shattered Crown (5107 AF, the Aldari Realm)

plus website/site.css and resized images in website/img/.

Everything on these pages is PLAYER-FACING. Each world page only says what a character
living in that world would know. Content lives in website/content/*.py and in the
Brightvale markdown under Codex/Brightvale Campaign/WestmarchesWebsite/.

Run from anywhere:   python website/build.py
Needs: Pillow, Markdown  (pip install pillow markdown)

To add or swap art: edit IMAGES below (key -> path in the vault). Resized copies are
regenerated only when the source is newer than the copy.
"""
import html
import importlib
import json
import pathlib
import re
import sys

import markdown
from PIL import Image, ImageOps

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent
IMG_DIR = HERE / "img"
WWW_MD = ROOT / "Codex" / "Brightvale Campaign" / "WestmarchesWebsite"
SITE_URL = "https://cfonsecahenrique.github.io/Brightvale/"

sys.path.insert(0, str(HERE / "content"))
import brightvale_data as BV  # noqa: E402
import old_armis as OA  # noqa: E402
import old_armis_cultures as OC  # noqa: E402
import shattered_crown as SC  # noqa: E402

# ─── Art ──────────────────────────────────────────────────────────────────────
OAL = "Assets/ui/library/old-armis/"
SCL = "Assets/ui/library/shattered-crown/"
BVL = "Assets/ui/library/brightvale/"
AI = "Assets/images/"

IMAGES = {
    # front door
    "world_map": "Assets/ui/maps/World Map.jpg",
    "card_bv": BVL + "Brightvale.jpg",
    "card_oa": AI + "Old Armis.webp",
    "card_sc": SCL + "shattered crown2.jpg",
    "home_medal": "Assets/ui/home/world-map.jpg",
    # Old Armis
    "oa_hero": OAL + "old armis illustration.jpg",
    "oa_medal": OAL + "Old Armis 2.jpg",
    "oa_armis_caen": AI + "Old Armis.webp",
    "oa_pattis": OAL + "pattis.jpg",
    "oa_himilkos": OAL + "Himilkos.jpg",
    "oa_lissipos": OAL + "Lissipo.jpg",
    "oa_lyx": OAL + "Armisian Cities.jpg",
    "oa_anhiseret": OAL + "seretian cities.jpg",
    "oa_zergas": OAL + "Armisian Cities 3.jpg",
    "oa_athregal": OAL + "athregalian town.jpg",
    "oa_ziramat": OAL + "Ziramatian city.jpg",
    "oa_adamantis": OAL + "adamantis.jpg",
    "oa_rhetor": OAL + "armisian rhetor.jpg",
    "oa_anhiseret_people": OAL + "an'hiseret 2.jpg",
    "oa_aldari": OAL + "northern aldari town.jpg",
    "oa_dwarf": OAL + "athregalian warchief.jpg",
    "oa_dragonkin": OAL + "Ziramati adventurer.jpg",
    "oa_admiral": OAL + "armisian admiral.jpg",
    "oa_weave": OAL + "Aetherweavers.jpg",
    "oa_temples": OAL + "Altars and temples.jpg",
    "oa_adamantis2": OAL + "Hannor.jpg",
    "oa_dragon": OAL + "ziramat dragon.jpg",
    "oa_seretis": OAL + "seretian cities.jpg",
    "oa_warchief": SCL + "Athregalian cities.jpg",
    "oa_forum": OAL + "old armis center.jpg",
    "oa_reef": OAL + "Armisian Cities 2.jpg",
    "oa_edges": OAL + "ziramat 5.jpg",
    # Known World galleries
    "oa_ezaro": OAL + "ezaro.jpg",
    "oa_triverium": OAL + "Armisian city (2).jpg",
    "oa_aelunos": OAL + "Armisian Cities 2.jpg",
    "oa_thespis": OAL + "armisian city.jpg",
    "oa_asimo": OAL + "Exotic far cities.jpg",
    "oa_aldergaard": OAL + "aldergaard.webp",
    "oa_harvel": OAL + "Harvel.jpg",
    "oa_aldari_town": OAL + "aldari town.webp",
    "oa_aldari_village": OAL + "aldari village.webp",
    "oa_old_forest": OAL + "the old forest.webp",
    "oa_aldar_ruins": OAL + "aldar ruins.jpeg",
    "oa_north_wallia": OAL + "north wallian city.webp",
    "oa_south_wallia": OAL + "southern wallia city.webp",
    "oa_wallian_village": OAL + "wallian village.webp",
    "oa_wallian_plateau": OAL + "Wallian plateau.webp",
    "oa_wallgant": OAL + "Mount Wallgant.webp",
    "oa_telmutos": OAL + "telmutos vale.webp",
    "oa_orierba": OAL + "orierban city.webp",
    "oa_orierba_river": OAL + "orierban city.jpg",
    "oa_atir": OAL + "seretian temple.jpg",
    "oa_xol": OAL + "an'hiseret.jpg",
    "oa_saidz": OAL + "seretian town.jpg",
    "oa_atnas": OAL + "seretian town (2).jpg",
    "oa_anhiseret_land": OAL + "an'hiseret 2.jpg",
    "oa_zir_coast": OAL + "ziaramatian coast 2.jpg",
    "oa_asharhadae": OAL + "ziramatian mountains.jpg",
    "oa_elikrys": OAL + "ziramatian cities 3.jpg",
    "oa_hiraks": OAL + "ziramatian cities.jpg",
    "oa_arakses": OAL + "ziramat 3.jpg",
    "oa_yaviks": OAL + "Ziramatian city.jpg",
    "oa_eldion": OAL + "Eldion.webp",
    "oa_medessos": OAL + "halfling village.jpg",
    "oa_wildlands": OAL + "Norhtern Wildlands.jpg",
    # The Shattered Crown
    "sc_hero": SCL + "wallia.jpg",
    "sc_medal": SCL + "Ruins of the Empire 1.jpg",
    "sc_legend": SCL + "shattered crown2.jpg",
    "sc_legend2": SCL + "shattered crown.jpg",
    "sc_scroll": SCL + "hills rive scroll.jpg",
    "sc_ezaro": OAL + "ezaro.jpg",
    "sc_himilkos": OAL + "Himilkos.jpg",
    "sc_lissipos": OAL + "Lissipo.jpg",
    "sc_lyx": OAL + "Armisian Cities.jpg",
    "sc_thornfield": SCL + "aldari villages.jpg",
    "sc_krieghorn": SCL + "aldari towns.jpg",
    "sc_woods": SCL + "hills mountains 0.jpg",
    "sc_mountains": SCL + "Shattered Keep.jpg",
    "sc_pass": SCL + "aldar-wallia pass.jpg",
    "sc_alder": OAL + "halfling village.jpg",
    "sc_castle": SCL + "castle 2.jpg",
    # Brightvale
    "bv_hero": BVL + "ancient ruins.jpg",
    "bv_medal": AI + "medsen.png",
    "bv_map": AI + "maps/BRIGHTVALE_MAP.jpg",
    "bv_valley": BVL + "Brightvale.jpg",
    "bv_medsen": AI + "medsen 2.png",
    "bv_aurore": AI + "Aurore.png",
    "bv_hvergi": AI + "Hvergi.jpg",
    "bv_aeldenbarrow": AI + "aeldenbarrow.png",
    "bv_emberfort": AI + "emberfort.jpg",
    "bv_hearthlands": AI + "hearthlands 2.jpg",
    "bv_villages": AI + "other villages.jpg",
    "bv_caretakers": AI + "beacon caretakers.png",
    "bv_emberguard": AI + "emberguard.png",
    "bv_slayers": AI + "slayers.png",
    "bv_explorers": AI + "explorers.png",
    "bv_academy": AI + "aetherweaver academy.png",
    "bv_umbra": BVL + "umbra monsters (3).jpg",
    "bv_trail": BVL + "venturer's trail.jpg",
    "bv_chronicle": AI + "century of blood (2).png",
    "bv_w1": AI + "wastes 2.jpg",
    "bv_w2": BVL + "33d8c9539ffe717953df09345d90620f.jpg",
    "bv_w3": BVL + "Gemini_Generated_Image_mogmtxmogmtxmogm.jpg",
    "bv_chron2": BVL + "Gemini_Generated_Image_nluaconluaconlua.jpg",
    "bv_orcs": "Assets/ui/library/shared/orcenfolk.jpg",
    "bv_hdragon": AI + "hollowed dragon.jpg",
    **{f"bv_m{i}": AI + f"monster {i}.png" for i in range(1, 11)},
}
# Generated art: drop "<key>.jpg|png|webp" into this folder and it replaces the image above,
# or fills one of the OPTIONAL slots (used only once its art exists). See website/ILLUSTRATION_PROMPTS.md.
GEN_DIR = "Assets/ui/library/web/"
OPTIONAL = ["oa_elves", "oa_god_anaru", "oa_god_thalassos", "oa_god_eanna",
            "oa_god_aetheon", "oa_god_kothar", "oa_god_elenne", "oa_god_kerdous", "oa_god_setharis",
            "oa_god_thespis", "oa_god_kythera", "oa_god_aelun", "oa_god_terra", "oa_god_korax",
            "sc_roderic",
            "bv_anc_humankind", "bv_anc_elves", "bv_anc_dwarvenkind", "bv_anc_halflings",
            "bv_anc_orcenfolk", "bv_anc_infernis"]
for _f in sorted((ROOT / GEN_DIR).glob("*")) if (ROOT / GEN_DIR).is_dir() else []:
    if _f.suffix.lower() in (".jpg", ".jpeg", ".png", ".webp"):
        IMAGES[_f.stem] = GEN_DIR + _f.name
SYSTEMS = {"old-armis": ["D&amp;D", "Daggerheart"], "shattered-crown": ["D&amp;D"], "brightvale": ["Daggerheart"]}


def systems(world, cls="systems"):
    s = SYSTEMS[world]
    return f'<p class="{cls}"><span>Play it in</span> ' + ' <span class="or">or</span> '.join(f"<b>{x}</b>" for x in s) + "</p>"


HERO_W = (800, 1400, 2000)
MAP_W = (900, 1800, 2800)
CARD_W = (480, 960, 1600)
HEROES = {
    "bv_w1", "oa_hero", "sc_hero", "bv_hero", "bv_umbra", "oa_forum", "sc_castle",
    "oa_cult_aldari", "oa_cult_elves", "oa_cult_anhiseret", "oa_cult_athregal", "oa_cult_steppes", "oa_cult_ziramat",
}
MAPS = {"world_map", "bv_map"}
META = {}
FOCUS_FILE = HERE / "focus.json"
FOCUS = {}


def load_focus():
    FOCUS.clear()
    if FOCUS_FILE.exists():
        try:
            data = json.loads(FOCUS_FILE.read_text(encoding="utf-8"))
            if isinstance(data, dict):
                FOCUS.update(data)
        except Exception as e:
            print(f"  ! could not read {FOCUS_FILE.name}: {e}")


load_focus()


def build_images():
    IMG_DIR.mkdir(parents=True, exist_ok=True)
    cache_f = IMG_DIR / "_meta.json"
    cache = json.loads(cache_f.read_text()) if cache_f.exists() else {}
    for key, rel in IMAGES.items():
        src = ROOT / rel
        if not src.exists():
            print(f"  ! missing image for {key}: {rel}")
            continue
        widths = MAP_W if key in MAPS else HERO_W if key in HEROES else CARD_W
        c = cache.get(key)
        fresh = c and c.get("src") == rel and c.get("mtime") == src.stat().st_mtime and all(
            (IMG_DIR / f"{key}-{w}.jpg").exists() for w in c["ws"])
        if fresh:
            META[key] = c
            continue
        im = ImageOps.exif_transpose(Image.open(src))
        if im.mode in ("RGBA", "LA", "P"):
            im = im.convert("RGBA")
            bg = Image.new("RGB", im.size, (12, 11, 13))
            bg.paste(im, mask=im.split()[-1])
            im = bg
        else:
            im = im.convert("RGB")
        eff = sorted({min(w, im.width) for w in widths})
        for w in eff:
            out = im.copy()
            out.thumbnail((w, w * 4), Image.LANCZOS)
            out.save(IMG_DIR / f"{key}-{w}.jpg", "JPEG", quality=76, optimize=True, progressive=True)
            last = out.size
        META[key] = {"src": rel, "mtime": src.stat().st_mtime, "ws": eff, "w": last[0], "h": last[1]}
        print(f"  image {key}: {eff}")
    cache_f.write_text(json.dumps(META, indent=1))


def esc(s):
    return html.escape(str(s), quote=True)


def strip_tags(s):
    return re.sub(r"<[^>]+>", "", html.unescape(s))


def ed(ref):
    return f' data-e="{esc(ref)}"' if ref else ""


def pic(key, alt="", sizes="100vw", cls="", eager=False, slot=None):
    m = META.get(key)
    if not m:
        return ""
    ws = m["ws"]
    use_ws = [w for w in ws if w >= 720] or [ws[-1]]
    srcset = ", ".join(f"website/img/{key}-{w}.jpg {w}w" for w in use_ws)
    mid = use_ws[0]
    load = 'fetchpriority="high"' if eager else 'loading="lazy"'
    c = f' class="{cls}"' if cls else ""
    cid = slot or key
    f = FOCUS.get(cid) or FOCUS.get(key)
    st = ""
    if isinstance(f, dict):
        parts = []
        if f.get("pos"):
            parts.append(f'--fp:{f["pos"]}')
        z = f.get("zoom")
        if z is not None and abs(float(z) - 1.0) > 0.005:
            parts.append(f'--fz:{float(z):.3g}')
        if parts:
            st = f' style="{";".join(parts)}"'
    elif isinstance(f, str) and f.strip():
        st = f' style="--fp:{esc(f.strip())}"'
    return (f'<img{c} src="website/img/{key}-{mid}.jpg" srcset="{srcset}" sizes="{sizes}" '
            f'width="{m["w"]}" height="{m["h"]}" alt="{esc(alt)}" data-full="website/img/{key}-{ws[-1]}.jpg" '
            f'data-crop="{esc(cid)}"{st} {load} decoding="async">')


def biggest(key):
    m = META.get(key)
    return f"website/img/{key}-{m['ws'][-1]}.jpg" if m else "#"


# ─── Ornaments (the vault's line language) ────────────────────────────────────
SPARK = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 0C13 8 16 11 24 12 16 13 13 16 12 24 11 16 8 13 0 12 8 11 11 8 12 0Z" fill="currentColor"/></svg>'
RINGS = ('<svg viewBox="0 0 200 200" fill="none" stroke="currentColor" stroke-width=".6" aria-hidden="true">'
         '<circle cx="100" cy="100" r="96"/><circle cx="100" cy="100" r="70" stroke-dasharray="1 3"/>'
         '<circle cx="100" cy="100" r="44"/><line x1="100" y1="0" x2="100" y2="200" stroke-dasharray="2 4"/>'
         '<line x1="0" y1="100" x2="200" y2="100" stroke-dasharray="2 4"/>'
         '<circle cx="100" cy="4" r="2.5" fill="currentColor"/><circle cx="100" cy="196" r="2.5" fill="currentColor"/>'
         '<circle cx="4" cy="100" r="2.5" fill="currentColor"/><circle cx="196" cy="100" r="2.5" fill="currentColor"/>'
         '<circle cx="100" cy="30" r="1.8" fill="currentColor"/><circle cx="170" cy="100" r="1.8" fill="currentColor"/></svg>')
ROSETTE = ('<svg viewBox="0 0 100 100" fill="none" stroke="currentColor" stroke-width=".8" aria-hidden="true">'
           + "".join(f'<ellipse cx="50" cy="27" rx="7" ry="22" transform="rotate({i * 30} 50 50)"/>' for i in range(12))
           + '<circle cx="50" cy="50" r="9"/><circle cx="50" cy="50" r="48"/></svg>')
SUN = ('<svg viewBox="0 0 120 120" fill="none" stroke="currentColor" stroke-width="1.2" aria-hidden="true">'
       '<circle cx="60" cy="60" r="22" fill="currentColor" fill-opacity=".14"/><circle cx="60" cy="60" r="30" stroke-dasharray="1 3"/>'
       + "".join(f'<line x1="60" y1="6" x2="60" y2="22" transform="rotate({i * 22.5} 60 60)"/>' for i in range(16))
       + "</svg>")
LAUREL = ('<svg viewBox="0 0 120 40" fill="none" stroke="currentColor" stroke-width="1.1" aria-hidden="true">'
          '<path d="M60 34C44 32 26 24 12 8M60 34c16-2 34-10 48-26"/>'
          + "".join(f'<ellipse cx="{x}" cy="{y}" rx="5" ry="2.2" transform="rotate({r} {x} {y})"/>'
                    for x, y, r in [(20, 15, -40), (28, 21, -32), (37, 26, -24), (46, 30, -16),
                                    (100, 15, 40), (92, 21, 32), (83, 26, 24), (74, 30, 16)])
          + '<circle cx="60" cy="34" r="2.4" fill="currentColor"/></svg>')
CROWN = ('<svg viewBox="0 0 120 70" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linejoin="round" aria-hidden="true">'
         '<path d="M10 58 6 22l22 16L40 10l9 22"/><path d="M57 34l7-24 10 30" transform="translate(2 -3) rotate(4 64 30)"/>'
         '<path d="M80 30l10-20 12 28 12-16-4 36" transform="translate(4 1) rotate(6 98 36)"/>'
         '<path d="M10 58h38M58 60h20M86 62h26" /><circle cx="6" cy="22" r="2.6" fill="currentColor"/>'
         '<circle cx="40" cy="10" r="2.6" fill="currentColor"/><circle cx="92" cy="12" r="2.6" fill="currentColor"/>'
         '<circle cx="117" cy="21" r="2.6" fill="currentColor"/></svg>')
TREE = ('<svg viewBox="0 0 48 48" fill="none" stroke="currentColor" stroke-width="1.3" aria-hidden="true">'
        '<path d="M24 44V22M24 30l-8-6M24 26l9-7M24 36l7-4"/><circle cx="24" cy="16" r="12"/><path d="M10 44h28"/></svg>')
ICONS = BV.ICONS


def svg(markup, cls):
    return f'<span class="svg {cls}">{markup}</span>'


# ─── Shared page parts ────────────────────────────────────────────────────────
FONTS = {
    "home": "family=Cinzel:wght@400;500;600;700&family=Cormorant+Garamond:ital,wght@0,400;0,500;0,600;1,400;1,500&family=Josefin+Sans:wght@400;600",
    "old-armis": "family=Cinzel:wght@400;500;600;700&family=Cormorant+Garamond:ital,wght@0,400;0,500;0,600;1,400;1,500&family=Josefin+Sans:wght@400;600",
    "shattered-crown": "family=IM+Fell+English:ital@0;1&family=IM+Fell+English+SC&family=EB+Garamond:ital,wght@0,400;0,500;0,600;1,400&family=Josefin+Sans:wght@400;600",
    "brightvale": "family=Cinzel:wght@400;500;600;700&family=Cormorant+Garamond:ital,wght@0,400;0,500;0,600;1,400;1,500&family=Josefin+Sans:wght@400;600",
}
THEME = {"home": "#0b0b0d", "old-armis": "#f2e9d6", "shattered-crown": "#0a1120", "brightvale": "#0b0b0d"}
FAVICON = ("data:image/svg+xml," + re.sub(r"\s+", " ", SPARK.replace('fill="currentColor"', 'fill="%23d9b56e"')
                                            .replace('"', "'").replace("<svg ", "<svg xmlns='http://www.w3.org/2000/svg' ")))


def head(world, title, desc, og_img):
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<meta name="theme-color" content="{THEME[world]}">
<meta property="og:type" content="website">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:image" content="{SITE_URL}{biggest(og_img)}">
<link rel="icon" href="{FAVICON}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?{FONTS[world]}&display=swap">
<link rel="stylesheet" href="website/site.css">
<script>document.documentElement.classList.add('js')</script>
</head>
"""


def topbar(name, nav, back_href="index.html", back_label="All worlds"):
    chips = "".join(f'<a class="chip" href="#{i}">{l}</a>' for i, l in nav)
    return f"""<a class="skip" href="#main">Skip to content</a>
<header class="top"><div class="wrap top-in">
  <a class="brand" href="{back_href}"><span aria-hidden="true">&larr;</span> {back_label}</a>
  <span class="top-name">{name}</span>
  <nav class="chips" aria-label="Sections">{chips}</nav>
</div></header>
"""


def divider(id_, label, cap="", ornament=SPARK):
    idattr = f' id="{id_}"' if id_ else ""
    capt = f'<p class="cap">{cap}</p>' if cap else ""
    return (f'<div class="divider reveal"{idattr}><h2>{label}</h2>{capt}'
            f'<span class="line" aria-hidden="true"></span>{svg(ornament, "orn")}</div>')


SIZES_CARD = "(min-width:1200px) 640px, (min-width:620px) 55vw, 96vw"


def card(key, title, sub, text, cls="", alt=None, slot=None, e_title=None, e_sub=None, e_text=None, href=None, cta=None):
    p = (f'<div class="pic"><div class="pic-in">{pic(key, alt if alt is not None else strip_tags(title), SIZES_CARD, slot=slot)}</div></div>' if key in META
         else f'<div class="pic blank"><div class="pic-in">{svg(ROSETTE, "rose")}<span class="initial">{strip_tags(title).replace("The ", "")[0]}</span></div></div>')
    s = f'<p class="sub"{ed(e_sub)}>{sub}</p>' if sub else ""
    foot = f'<span class="card-cta">{cta} <span aria-hidden="true">&rarr;</span></span>' if cta else ""
    inner = f'{p}<div class="body"><h3{ed(e_title)}>{title}</h3>{s}<p{ed(e_text)}>{text}</p>{foot}</div>'
    if href:
        return f'<a class="card reveal {cls}" href="{href}">{inner}</a>'
    return f'<article class="card reveal {cls}">{inner}</article>'


def medallion(key, alt, cls=""):
    return (f'<figure class="medallion {cls}">{pic(key, alt, "(min-width:960px) 380px, 70vw")}'
            f'{svg(RINGS, "rings")}</figure>')


def atlas(key, caption, alt, e_cap=None):
    return f"""<figure class="atlas reveal">
  <a href="{biggest(key)}" data-lightbox data-alt="{esc(alt)}" aria-label="Open the full map">{pic(key, alt, "(min-width:1240px) 1240px, 100vw")}</a>
  {svg(RINGS, "atlas-rings")}
  <figcaption><span class="micro">The Atlas</span><span class="atlas-cap"{ed(e_cap)}>{caption}</span><span class="atlas-hint">Tap to enlarge</span></figcaption>
</figure>"""


def footer(name, extra_link=None):
    ext = f'<a href="{extra_link[0]}">{extra_link[1]}</a>' if extra_link else ""
    return f"""<footer class="foot"><div class="wrap foot-in">
  {svg(SPARK, "orn")}
  <p>{"Emberdawn &middot; a player's primer" if name == "Emberdawn" else name + " &middot; a world of Emberdawn"}. These pages hold what your character would know. Your GM keeps the rest.</p>
  <div class="foot-links"><a href="#top">Back to the top</a>{ext}<a href="index.html">All worlds</a></div>
</div></footer>
<dialog id="lightbox" aria-label="Illustration">
  <div class="lb-shell">
    <button type="button" class="lb-close" aria-label="Close">&times;</button>
    <div class="lb-stage">
      <button type="button" class="lb-nav lb-prev" aria-label="Previous illustration" hidden>&#8249;</button>
      <div class="lb-frame"><img alt=""></div>
      <button type="button" class="lb-nav lb-next" aria-label="Next illustration" hidden>&#8250;</button>
    </div>
    <div class="lb-info">
      <p class="lb-meta micro" hidden></p>
      <h3 class="lb-cap"></h3>
      <p class="lb-sub" hidden></p>
      <div class="lb-body" hidden></div>
      <p class="lb-hint micro">Click outside or press Esc to close</p>
    </div>
  </div>
</dialog>
<script>{JS}</script>
</body></html>
"""


JS = r"""(()=>{const d=document,html=d.documentElement;
const chips=[...d.querySelectorAll('.chips a')],byId=new Map(chips.map(a=>[a.hash.slice(1),a]));
const reveals=d.querySelectorAll('.reveal');
if('IntersectionObserver' in window){
 const io=new IntersectionObserver(es=>es.forEach(e=>{if(!e.isIntersecting)return;const a=byId.get(e.target.id);if(!a)return;
  chips.forEach(c=>c.classList.toggle('on',c===a));const n=a.parentElement;n.scrollTo({left:a.offsetLeft-n.clientWidth/2+a.clientWidth/2,behavior:'smooth'})}),{rootMargin:'-40% 0px -55% 0px'});
 byId.forEach((a,id)=>{const s=d.getElementById(id);if(s)io.observe(s)});
 const rv=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');rv.unobserve(e.target)}}),{rootMargin:'0px 0px -6% 0px'});
 reveals.forEach(el=>rv.observe(el));
}else reveals.forEach(el=>el.classList.add('in'));
const dlg=d.getElementById('lightbox');
let lbList=[],lbIdx=0,panRaf=0,panTimer=0;
const stopPan=()=>{if(panRaf){cancelAnimationFrame(panRaf);panRaf=0}if(panTimer){clearTimeout(panTimer);panTimer=0}};
const q=(el,sel)=>el?el.querySelector(sel):null;
const txt=(el)=>el?el.textContent.trim():'';
const startTallPan=(frame)=>{
 stopPan();
 const max=frame.scrollHeight-frame.clientHeight;
 if(max<=8)return;
 frame.scrollTop=max;
 if(matchMedia('(prefers-reduced-motion: reduce)').matches)return;
 panTimer=setTimeout(()=>{
  let last=0,pos=frame.scrollTop;
  const speed=28; // px per second upward
  const step=(ts)=>{
   if(!dlg||!dlg.open||!frame.classList.contains('is-tall')){panRaf=0;return}
   if(!last)last=ts;
   const dt=Math.min(0.05,(ts-last)/1000);last=ts;
   pos=Math.max(0,pos-speed*dt);
   frame.scrollTop=pos;
   if(pos>0.5)panRaf=requestAnimationFrame(step);else panRaf=0;
  };
  panRaf=requestAnimationFrame(step);
 },450);
};
const extractItem=(el)=>{
 const isLink=el.matches&&el.matches('a[data-lightbox]');
 const im=isLink?(q(el,'img')||el):el;
 const src=isLink?el.href:(im.dataset.full||im.src);
 const galEl=el.closest('[data-gallery]');
 const gallery=galEl?galEl.dataset.gallery:'';
 const facEl=el.closest('.faction');
 const facName=facEl?txt(q(facEl,'.faction-head h3')):'';
 let title='',sub='',body='';
 const card=el.closest('.card');
 const god=el.closest('.god');
 const hook=el.closest('.hook');
 const wrow=el.closest('.wrow');
 if(card){
  const b=q(card,'.body');
  title=q(b,'h3')?q(b,'h3').innerHTML:'';
  sub=q(b,'.sub')?q(b,'.sub').innerHTML:'';
  const parts=[];
  if(b){
   [...b.children].forEach(ch=>{
    if(ch.matches('p:not(.sub)'))parts.push('<p>'+ch.innerHTML+'</p>');
    else if(ch.matches('details')){
     [...ch.children].forEach(dc=>{if(!dc.matches('summary'))parts.push('<p>'+dc.innerHTML+'</p>')});
    }
   });
  }
  body=parts.join('');
 }else if(god){
  title=q(god,'h3')?q(god,'h3').innerHTML:'';
  sub=q(god,'.micro')?q(god,'.micro').innerHTML:'';
  body=[...god.querySelectorAll(':scope > p:not(.micro)')].map(p=>'<p>'+p.innerHTML+'</p>').join('');
 }else if(hook){
  title=q(hook,'h3')?q(hook,'h3').innerHTML:'';
  const hn=txt(q(hook,'.hook-n'));
  sub=hn?'Design '+hn:'';
  body=[...hook.querySelectorAll('.body p')].map(p=>'<p>'+p.innerHTML+'</p>').join('');
 }else if(wrow){
  const wt=q(wrow,'.wrow-text');
  title=q(wt,'.micro')?q(wt,'.micro').innerHTML:'';
  body=wt?[...wt.children].filter(ch=>!ch.matches('.micro')).map(ch=>ch.outerHTML).join(''):'';
 }else if(el.closest('.weave-fig')){
  title='The Weave';
  const l=q(el.closest('.weave-grid'),'.lead');
  body=l?l.outerHTML:'';
 }else if(el.closest('.gods-intro')){
  title='The Gods';
  const l=q(el.closest('.gods-intro'),'.lead');
  body=l?l.outerHTML:'';
 }else if(el.closest('.cult-extra')){
  const ce=el.closest('.cult-extra');
  title=q(ce,'.cult-extra-text h3')?q(ce,'.cult-extra-text h3').innerHTML:'';
  sub=q(ce,'.cult-extra-text .micro')?q(ce,'.cult-extra-text .micro').innerHTML:'';
  body=[...ce.querySelectorAll('.cult-extra-text p:not(.micro)')].map(p=>'<p>'+p.innerHTML+'</p>').join('');
 }else if(el.closest('.legend-fig')){
  title='The Legend of the Crown';
  const pa=q(el.closest('.legend'),'.parchment');
  body=pa?pa.innerHTML:'';
 }else if(el.closest('.atlas')){
  const at=el.closest('.atlas');
  title=q(at,'.atlas-cap')?q(at,'.atlas-cap').innerHTML:(el.dataset.alt||im.alt||'');
  sub='The Atlas';
 }else{
  title=im.alt||el.dataset.alt||'';
 }
 return {src,alt:im.alt||el.dataset.alt||'',gallery,facName,title,sub,body};
};
const renderLb=()=>{
 if(!dlg||!lbList.length)return;
 stopPan();
 const item=lbList[lbIdx];
 const frame=q(dlg,'.lb-frame'),img=q(frame,'img');
 frame.classList.remove('is-tall');frame.scrollTop=0;
 const meta=q(dlg,'.lb-meta'),cap=q(dlg,'.lb-cap'),sub=q(dlg,'.lb-sub'),body=q(dlg,'.lb-body'),hint=q(dlg,'.lb-hint');
 const prev=q(dlg,'.lb-prev'),next=q(dlg,'.lb-next');
 const multi=lbList.length>1;
 prev.hidden=!multi;next.hidden=!multi;
 const crumbs=[];
 if(item.gallery)crumbs.push(item.gallery);
 if(item.facName&&item.facName!==item.gallery)crumbs.push(item.facName);
 if(multi)crumbs.push(`${lbIdx+1} / ${lbList.length}`);
 meta.textContent=crumbs.join(' \u00b7 ');meta.hidden=!crumbs.length;
 cap.innerHTML=item.title||item.alt||'';cap.hidden=!cap.innerHTML;
 sub.innerHTML=item.sub||'';sub.hidden=!sub.innerHTML;
 body.innerHTML=item.body||'';body.hidden=!body.innerHTML;
 dlg.classList.toggle('lb-compact',!item.body);
 q(dlg,'.lb-info').scrollTop=0;
 const setHint=(tall)=>{
  const p=[];
  if(tall)p.push('Scroll or \u2191 \u2193 to pan');
  if(multi)p.push('\u2190 \u2192 to browse');
  p.push('Esc or click outside to close');
  hint.textContent=p.join(' \u00b7 ');
 };
 setHint(false);
 const onImgReady=()=>{
  if(img.getAttribute('src')!==item.src)return;
  const tall=img.naturalWidth>0&&(img.naturalHeight/img.naturalWidth)>=1.45;
  frame.classList.toggle('is-tall',tall);
  setHint(tall);
  if(tall)requestAnimationFrame(()=>startTallPan(frame));
 };
 img.onload=onImgReady;
 img.src=item.src;img.alt=item.alt;
 if(img.complete&&img.naturalWidth)onImgReady();
 if(multi){
  [lbList[(lbIdx+1)%lbList.length],lbList[(lbIdx-1+lbList.length)%lbList.length]].forEach(n=>{const p=new Image();p.src=n.src});
 }
};
const openLb=(trigger)=>{
 if(d.body.classList.contains('editing')||!dlg||!dlg.showModal)return false;
 const galEl=trigger.closest('[data-gallery]');
 if(galEl){
  const els=[...galEl.querySelectorAll('img[data-full]')].filter(i=>!i.closest('a,.umbra-bg,.annals-bg'));
  lbList=els.map(extractItem);
  const targetImg=trigger.matches('img[data-full]')?trigger:q(trigger,'img[data-full]');
  lbIdx=Math.max(0,els.indexOf(targetImg));
 }else{
  lbList=[extractItem(trigger)];lbIdx=0;
 }
 if(!dlg.open)dlg.showModal();
 renderLb();
 return true;
};
const stepLb=(delta)=>{if(lbList.length<2)return;lbIdx=(lbIdx+delta+lbList.length)%lbList.length;renderLb()};
d.querySelectorAll('a[data-lightbox]').forEach(a=>a.addEventListener('click',e=>{if(d.body.classList.contains('editing')){e.preventDefault();return}if(openLb(a))e.preventDefault()}));
d.querySelectorAll('img[data-full]').forEach(im=>{if(im.closest('a,.umbra-bg,.annals-bg'))return;const host=im.closest('.shards')||im;
 host.classList.add('zoomable');if(host.dataset.zoom)return;host.dataset.zoom=1;host.tabIndex=0;host.setAttribute('role','button');host.setAttribute('aria-label','View full size'+(im.alt?': '+im.alt:''));
 const go=()=>{if(d.body.classList.contains('editing'))return;openLb(im)};
 host.addEventListener('click',go);host.addEventListener('keydown',e=>{if(e.key==='Enter'||e.key===' '){e.preventDefault();go()}})});
if(dlg){
 const frame=q(dlg,'.lb-frame');
 q(dlg,'.lb-close').addEventListener('click',()=>dlg.close());
 q(dlg,'.lb-prev').addEventListener('click',e=>{e.stopPropagation();stepLb(-1)});
 q(dlg,'.lb-next').addEventListener('click',e=>{e.stopPropagation();stepLb(1)});
 dlg.addEventListener('close',stopPan);
 dlg.addEventListener('click',e=>{if(e.target===dlg||e.target.matches('.lb-shell,.lb-stage')||(e.target===frame&&!frame.classList.contains('is-tall')))dlg.close()});
 ['wheel','touchstart','pointerdown'].forEach(ev=>frame.addEventListener(ev,stopPan,{passive:true}));
 dlg.addEventListener('keydown',e=>{
  if(e.key==='ArrowLeft'){e.preventDefault();stepLb(-1)}
  else if(e.key==='ArrowRight'){e.preventDefault();stepLb(1)}
  else if(frame.classList.contains('is-tall')&&(e.key==='ArrowUp'||e.key==='ArrowDown')){
   e.preventDefault();stopPan();
   frame.scrollBy({top:e.key==='ArrowUp'?-160:160,behavior:'smooth'});
  }
 });
 let sx=0,sy=0;
 const st=q(dlg,'.lb-stage');
 st.addEventListener('touchstart',e=>{if(e.touches.length===1){sx=e.touches[0].clientX;sy=e.touches[0].clientY}},{passive:true});
 st.addEventListener('touchend',e=>{if(!sx||e.changedTouches.length!==1)return;const dx=e.changedTouches[0].clientX-sx,dy=e.changedTouches[0].clientY-sy;sx=0;sy=0;if(Math.abs(dx)>44&&Math.abs(dx)>Math.abs(dy)*1.3)stepLb(dx<0?1:-1)},{passive:true});
}
d.querySelectorAll('[data-era-filter]').forEach(b=>b.addEventListener('click',()=>{const era=b.dataset.eraFilter;
 d.querySelectorAll('[data-era-filter]').forEach(x=>x.setAttribute('aria-pressed',String(x===b)));
 d.querySelectorAll('.tl-item').forEach(li=>{li.hidden=!(era==='all'||li.dataset.era===era)})}));
if(/[?&](edit|crop)=1/.test(location.search)){const s=d.createElement('script');s.src='website/editor.js';d.body.appendChild(s)}
})();"""


# ─── Front door ───────────────────────────────────────────────────────────────
WORLD_CARDS = [
    ("old-armis", "old-armis.html", "card_oa", "I", "An age of discovery", "Old Armis",
     "An empire at its zenith: sea-lanes, aetherweavers, and an untamed island in the western ocean.",
     "4850 AF", "After Founding"),
    ("shattered-crown", "shattered-crown.html", "card_sc", "II", "The Aldari Realm", "The Shattered Crown",
     "A frontier village, a young realm, and a broken crown whose pieces were meant to stay lost.",
     "5107 AF", "After Founding"),
    ("brightvale", "brightvale.html", "card_bv", "III", "A West Marches campaign", "Brightvale",
     "One valley endures beneath a dimming Beacon. Beyond its walls, the Umbra.",
     "400 AA", "After Apostasy"),
]


def page_home():
    cards = "".join(f"""
    <a class="age" data-world="{k}" href="{href}">
      <div class="age-arch"><div class="age-img">{pic(img, "", "(min-width:1100px) 400px, (min-width:700px) 31vw, 92vw", eager=True)}</div><span class="age-num">{num}</span></div>
      <div class="age-plaque"><p class="micro"{ed(f'bp:WORLD_CARDS[{idx}][4]')}>{label}</p><h2{ed(f'bp:WORLD_CARDS[{idx}][5]')}>{name}</h2><p class="age-text"{ed(f'bp:WORLD_CARDS[{idx}][6]')}>{blurb}</p>
        <div class="age-foot">{"".join(f'<span class="sys">{x}</span>' for x in SYSTEMS[k])}<span class="enter">Enter <span aria-hidden="true">&rarr;</span></span></div></div>
    </a>""" for idx, (k, href, img, num, label, name, blurb, _yr, _era) in enumerate(WORLD_CARDS))
    tl_items = []
    for idx, (k, href, _img, _num, _label, name, _blurb, year, era) in enumerate(WORLD_CARDS):
        if k == "brightvale":
            tl_items.append(f"""
      <li class="htl-break">
        <div class="htl-break-label"><span class="htl-break-name">The Apostasy</span><span class="htl-break-cal">0 AA</span></div>
        <span class="htl-break-mark" aria-hidden="true">{svg(SPARK, "htl-spark")}</span>
      </li>""")
        tl_items.append(f"""
      <li class="htl-stop" data-world="{k}">
        <span class="htl-stem" aria-hidden="true"></span>
        <a class="htl-link" href="{href}">
          <span class="htl-dot" aria-hidden="true"></span>
          <span class="htl-info">
            <span class="htl-year"{ed(f'bp:WORLD_CARDS[{idx}][7]')}>{year}</span>
            <span class="htl-world">{name}</span>
            <span class="htl-era"{ed(f'bp:WORLD_CARDS[{idx}][8]')}>{era}</span>
          </span>
        </a>
      </li>""")
    return (head("home", "Emberdawn: Choose Your World",
                 "The player's primer for the worlds of Emberdawn: Old Armis, The Shattered Crown and Brightvale.", "card_bv")
            + f"""<body class="w-home" id="top">
<a class="skip" href="#main">Skip to the worlds</a>
<main id="main" class="wrap">
  <header class="divider home-head" id="worlds">
    <h1>Emberdawn</h1>
    <p class="cap">choose where your story begins</p>
    <span class="line" aria-hidden="true"></span>
    {svg(SPARK, "orn")}
  </header>
  <div class="ages">{cards}
  </div>
  <section class="home-tl" aria-label="Campaign timeline">
    <div class="htl-track" aria-hidden="true"></div>
    <ol class="htl-stops">{"".join(tl_items)}
    </ol>
  </section>
</main>
""" + footer("Emberdawn"))


# ─── Old Armis (Hub + Culture Pages) ──────────────────────────────────────────
def _oa_god_pic(n, sizes="(min-width:980px) 380px, 92vw", cult_id=None):
    slug = re.sub(r"[^a-z0-9]", "", html.unescape(strip_tags(n)).lower().replace("ē", "e").replace("š", "s").replace("â", "a"))
    ck = f"oa_god_{cult_id}_{slug}" if cult_id else None
    k = ck if (ck and ck in META) else ("oa_god_" + slug)
    return f'<div class="god-pic pic"><div class="pic-in">{pic(k, strip_tags(n), sizes)}</div></div>' if k in META else ""


def _culture_switcher(active_id=None):
    links = "".join(
        f'<a href="{c["slug"]}" class="{"on" if c["id"] == active_id else ""}">{c["short"]}</a>'
        for c in OC.CULTURES
    )
    return f'<nav class="cult-nav reveal" aria-label="Cultures of Old Armis">{links}</nav>'


def page_old_armis():
    nav = [("premise", "Premise"), ("world", "Atlas"), ("peoples", "Peoples &amp; Cultures"),
           ("frontiers", "Frontiers"), ("weave", "The Weave"), ("designs", "Designs"), ("chronicle", "Chronicle")]
    premise = "".join(f'<p{ed(f"oa:PREMISE[{i}]")}>{p}</p>' for i, p in enumerate(OA.PREMISE))
    peoples = "".join(card(k, n, s, t, "oa-card oa-person oa-link",
                           slot=(f"oa_{k}" if not k.startswith("oa_") else k),
                           e_title=f"oa:PEOPLES[{i}][1]", e_sub=f"oa:PEOPLES[{i}][2]", e_text=f"oa:PEOPLES[{i}][3]",
                           href=href, cta=("Explore Halflings" if "#halflings" in href else "Explore culture"))
                      for i, (k, n, s, t, href) in enumerate(OA.PEOPLES))
    frontiers = "".join(card(k, n, s, t, "oa-card",
                             e_title=f"oa:FRONTIERS[{i}][1]", e_sub=f"oa:FRONTIERS[{i}][2]", e_text=f"oa:FRONTIERS[{i}][3]")
                        for i, (k, n, s, t) in enumerate(OA.FRONTIERS))
    weave = "".join(f'<div class="weave-item reveal"><h3{ed(f"oa:WEAVE[{i}][0]")}>{t}</h3><p{ed(f"oa:WEAVE[{i}][1]")}>{x}</p></div>'
                    for i, (t, x) in enumerate(OA.WEAVE))
    hooks = "".join(f"""<li class="hook reveal"><div class="pic">{pic(k, strip_tags(t), SIZES_CARD, slot=f"oa_hook_{i}")}</div>
      <div class="body"><span class="hook-n">{['I', 'II', 'III', 'IV', 'V', 'VI', 'VII'][i]}</span><h3{ed(f"oa:HOOKS[{i}][1]")}>{t}</h3><p{ed(f"oa:HOOKS[{i}][2]")}>{x}</p></div></li>"""
                    for i, (k, t, x) in enumerate(OA.HOOKS))
    chron = "".join(f'<li class="reveal"><span class="when"{ed(f"oa:CHRONICLE[{i}][0]")}>{w}</span><div><h3{ed(f"oa:CHRONICLE[{i}][1]")}>{t}</h3><p{ed(f"oa:CHRONICLE[{i}][2]")}>{x}</p></div></li>'
                    for i, (w, t, x) in enumerate(OA.CHRONICLE))
    who = "".join(f'<p{ed(f"oa:WHO[{i}]")}>{p}</p>' for i, p in enumerate(OA.WHO))
    return (head("old-armis", "Old Armis: An Age of Azure and Gold",
                 "The player's primer for Old Armis: the Armisian Empire at its zenith, 4850 years after the Founding.", "oa_hero")
            + '<body class="w-old-armis c-armis" id="top">\n' + topbar("Old Armis", nav) + f"""
<main id="main">
<section class="oa-hero">
  <div class="oa-hero-img">{pic("oa_hero", "Armis-Caen seen from the sea: a ringed harbour city of white stone", "100vw", eager=True)}</div>
  <div class="wrap">
    <div class="stele" id="premise">
      {svg(SUN, "sun")}
      <p class="micro"{ed("oa:KICKER")}>{OA.KICKER}</p>
      <h1 class="display"{ed("oa:TITLE")}>{OA.TITLE}</h1>
      <p class="roman" aria-hidden="true"{ed("oa:ROMAN")}>{OA.ROMAN}</p>
      <p class="hero-sub"{ed("oa:TAGLINE")}>{OA.TAGLINE}</p>
      {systems("old-armis")}
      <div class="meander" aria-hidden="true"></div>
      <div class="stele-text">{premise}</div>
    </div>
  </div>
</section>
<div class="wrap">
  <section class="oa-who reveal">
    {medallion("oa_medal", "A circular city of canals seen from above")}
    <div class="oa-who-text"><p class="micro">This is where you come in</p><h2>Venturers of the West</h2>{who}</div>
    <figure class="oa-portrait framed"><div class="pic-in">{pic("oa_admiral", "An Armisian admiral holding a compass", "(min-width:960px) 260px, 50vw")}</div></figure>
  </section>
  {divider("world", "The Known World", "the chart of 4850 AF", LAUREL)}
  {atlas("world_map", OA.ATLAS_CAPTION, "Map of the known world", e_cap="oa:ATLAS_CAPTION")}
  {divider("peoples", "Peoples &amp; Cultures of the Age", "choose a people to explore their lands, customs, and gods", LAUREL)}
  <div class="grid g3 peoples">{peoples}</div>
  {divider("frontiers", "Beyond Any Crown", "contested waters and uncharted margins", LAUREL)}
  <div class="grid g3 places" data-gallery="Beyond Any Crown">{frontiers}</div>
</div>
<section class="band" id="weave">
  <div class="wrap">
    {divider("", "The Weave", "the engine of the golden age", SUN)}
    <div class="weave-grid">
      <figure class="weave-fig framed reveal"><div class="pic-in">{pic("oa_weave", "An aetherweaver channelling light before a temple", "(min-width:960px) 45vw, 100vw")}</div></figure>
      <div><p class="lead reveal"{ed("oa:WEAVE_INTRO")}>{OA.WEAVE_INTRO}</p><div class="weave-items">{weave}</div></div>
    </div>
  </div>
</section>
<div class="wrap">
  {divider("designs", "Designs in Motion", "the work waiting for those willing to sail", LAUREL)}
  <ol class="hooks g3" data-gallery="Designs in Motion">{hooks}</ol>
  {divider("chronicle", "What Every Citizen Knows", "the story the Empire tells about itself", LAUREL)}
  <ol class="frieze">{chron}</ol>
  <p class="closing reveal"{ed("oa:CLOSING")}>{OA.CLOSING}</p>
</div>
</main>
""" + footer("Old Armis"))


def page_culture(ci, c):
    base = f"oc:CULTURES[{ci}]"
    nav = [("overview", "Overview"), ("places", "Lands &amp; Places")]
    if c.get("extra"):
        nav.append((c["extra"]["id"], strip_tags(c["extra"]["title"])))
    nav.append(("faith", "Faith &amp; Gods"))
    hero_key = f"oa_cult_{c['id']}" if f"oa_cult_{c['id']}" in META else c["hero"]
    intro = ""
    for i, p in enumerate(c["intro"]):
        ref = f"{base}['intro'][{i}]"
        intro += f'<p{ed(ref)}>{p}</p>'
    pillars = ""
    for i, (t, x) in enumerate(c["pillars"]):
        rt, rx = f"{base}['pillars'][{i}][0]", f"{base}['pillars'][{i}][1]"
        pillars += f'<article class="pillar reveal"><h3{ed(rt)}>{t}</h3><p{ed(rx)}>{x}</p></article>'
    groups_html = ""
    for gi, (gname, gsub, gintro, items) in enumerate(c["groups"]):
        gbase = f"{base}['groups'][{gi}]"
        if gname:
            r0, r1, r2 = f"{gbase}[0]", f"{gbase}[1]", f"{gbase}[2]"
            groups_html += (f'<div class="realm-head reveal"><h4{ed(r0)}>{gname}</h4>'
                            f'<p class="micro"{ed(r1)}>{gsub}</p>'
                            f'<p class="realm-intro"{ed(r2)}>{gintro}</p></div>')
        cards_html = ""
        for ii, (k, n, s, t) in enumerate(items):
            ib = f"{gbase}[3][{ii}]"
            cards_html += card(k, n, s, t, "oa-card", e_title=f"{ib}[1]", e_sub=f"{ib}[2]", e_text=f"{ib}[3]")
        groups_html += f'<div class="grid g3 places">{cards_html}</div>'
    extra_html = ""
    if c.get("extra"):
        ex = c["extra"]
        eb = f"{base}['extra']"
        ep = "".join(f'<p{ed(f"{eb}[{chr(39)}paragraphs{chr(39)}][{i}]")}>{p}</p>' for i, p in enumerate(ex["paragraphs"]))
        ek, et = f"{eb}['kicker']", f"{eb}['title']"
        extra_html = f"""
  {divider(ex["id"], ex["title"], ex["kicker"], LAUREL)}
  <section class="cult-extra reveal">
    <figure class="framed"><div class="pic-in">{pic(ex["img"], ex["alt"], "(min-width:960px) 44vw, 100vw")}</div></figure>
    <div class="cult-extra-text"><p class="micro"{ed(ek)}>{ex["kicker"]}</p><h3{ed(et)}>{ex["title"]}</h3>{ep}</div>
  </section>"""
    fi_ref = f"{base}['faith_intro']"
    if c.get("faith_fig"):
        fk, fa = c["faith_fig"]
        faith_head = f'<div class="gods-intro reveal"><figure class="framed"><div class="pic-in">{pic(fk, fa, "(min-width:960px) 40vw, 100vw")}</div></figure><p class="lead"{ed(fi_ref)}>{c["faith_intro"]}</p></div>'
    else:
        faith_head = f'<p class="lead reveal cult-lead"{ed(fi_ref)}>{c["faith_intro"]}</p>'
    great_html = ""
    if c.get("gods_great"):
        gcards = ""
        for i, (n, d, seat) in enumerate(c["gods_great"]):
            gb = f"{base}['gods_great'][{i}]"
            gcards += f'<article class="god great reveal">{_oa_god_pic(n, cult_id=c["id"])}<p class="micro"{ed(f"{gb}[2]")}>{seat}</p><h3{ed(f"{gb}[0]")}>{n}</h3><p{ed(f"{gb}[1]")}>{d}</p></article>'
        gcls = "three" + (" solo" if len(c["gods_great"]) == 1 else " pair" if len(c["gods_great"]) == 2 else "")
        great_html = f'<div class="{gcls}">{gcards}</div>'
    lesser_html = ""
    if c.get("gods"):
        lcards = ""
        for i, (n, d, seat) in enumerate(c["gods"]):
            lb = f"{base}['gods'][{i}]"
            lcards += f'<article class="god reveal">{_oa_god_pic(n, "(min-width:980px) 240px, 46vw", cult_id=c["id"])}<h3{ed(f"{lb}[0]")}>{n}</h3><p{ed(f"{lb}[1]")}>{d}</p><p class="micro"{ed(f"{lb}[2]")}>{seat}</p></article>'
        lesser_html = f'<div class="ten">{lcards}</div>'
    rites_html = ""
    if c.get("rites"):
        rcards = ""
        for i, (t, x) in enumerate(c["rites"]):
            rb = f"{base}['rites'][{i}]"
            rcards += f'<article class="rite reveal"><h3{ed(f"{rb}[0]")}>{t}</h3><p{ed(f"{rb}[1]")}>{x}</p></article>'
        rt_ref = f"{base}['rites_title']"
        rites_html = f'<h3 class="subhead reveal"{ed(rt_ref)}>{c["rites_title"]}</h3><div class="rites">{rcards}</div>'
    rk, rn, rtag, rclose = f"{base}['kicker']", f"{base}['name']", f"{base}['tagline']", f"{base}['closing']"
    plain_name = strip_tags(c["name"])
    return (head("old-armis", f"{plain_name} · Old Armis",
                 f"{plain_name} in 4850 AF: {strip_tags(c['tagline'])}", hero_key)
            + f'<body class="w-old-armis {c["theme"]}" id="top">\n'
            + topbar(c["name"], nav, back_href="old-armis.html#peoples", back_label="Old Armis")
            + f"""
<main id="main">
<section class="oa-hero">
  <div class="oa-hero-img">{pic(hero_key, c["hero_alt"], "100vw", eager=True, slot=f"hero_{c['id']}")}</div>
  <div class="wrap">
    <div class="stele" id="overview">
      {svg(SUN, "sun")}
      <p class="micro"{ed(rk)}>{c["kicker"]}</p>
      <h1 class="display"{ed(rn)}>{c["name"]}</h1>
      <p class="hero-sub"{ed(rtag)}>{c["tagline"]}</p>
      <div class="meander" aria-hidden="true"></div>
      <div class="stele-text">{intro}</div>
    </div>
  </div>
</section>
<div class="wrap">
  {_culture_switcher(c["id"])}
  <div class="pillars">{pillars}</div>
  {divider("places", c["locations_title"], c["locations_cap"], LAUREL)}
  <div data-gallery="{esc(strip_tags(c['locations_title']))}">{groups_html}</div>
  {extra_html}
  {divider("faith", c["faith_title"], c["faith_cap"], LAUREL)}
  {faith_head}
  <div data-gallery="{esc(strip_tags(c['faith_title']))}">{great_html}{lesser_html}</div>
  {rites_html}
  <p class="closing reveal"{ed(rclose)}>{c["closing"]}</p>
  {_culture_switcher(c["id"])}
</div>
</main>
""" + footer(f"{plain_name} &middot; Old Armis", extra_link=("old-armis.html", "Old Armis")))


# ─── The Shattered Crown ──────────────────────────────────────────────────────
def page_shattered_crown():
    nav = [("premise", "Premise"), ("realm", "The Realm"), ("frontier", "Frontier"), ("legend", "The Legend"),
           ("history", "History"), ("faith", "Faith"), ("board", "Bounties")]
    premise = "".join(f'<p{ed(f"sc:PREMISE[{i}]")}>{p}</p>' for i, p in enumerate(SC.PREMISE))
    realm = "".join(card(k, n, s, t, "sc-card", e_title=f"sc:REALM[{i}][1]", e_sub=f"sc:REALM[{i}][2]", e_text=f"sc:REALM[{i}][3]")
                    for i, (k, n, s, t) in enumerate(SC.REALM))
    frontier = "".join(card(k, n, s, t, "sc-card", e_title=f"sc:FRONTIER[{i}][1]", e_sub=f"sc:FRONTIER[{i}][2]", e_text=f"sc:FRONTIER[{i}][3]")
                       for i, (k, n, s, t) in enumerate(SC.FRONTIER))
    legend = "".join(f'<p{ed(f"sc:LEGEND[{i}]")}>{p}</p>' for i, p in enumerate(SC.LEGEND))
    hist = "".join(f'<li class="reveal"><span class="num"{ed(f"sc:HISTORY[{i}][0]")}>{n}</span><div><h3{ed(f"sc:HISTORY[{i}][1]")}>{t}</h3><p{ed(f"sc:HISTORY[{i}][2]")}>{x}</p></div></li>'
                   for i, (n, t, x) in enumerate(SC.HISTORY))
    faith = "".join(f'<article class="faith reveal">{svg(TREE, "tree")}<h3{ed(f"sc:FAITH[{i}][0]")}>{t}</h3><p{ed(f"sc:FAITH[{i}][1]")}>{x}</p></article>'
                    for i, (t, x) in enumerate(SC.FAITH))
    rots = ["-1.6deg", "1.2deg", "-.6deg", "1.8deg"]
    notices = "".join(f"""<article class="notice reveal" style="--rot:{rots[i % 4]}"><span class="pin" aria-hidden="true"></span>
      <p class="micro">Bounty</p><h3{ed(f"sc:NOTICES[{i}][0]")}>{t}</h3><p class="by">Posted by <span{ed(f"sc:NOTICES[{i}][1]")}>{b}</span></p><p{ed(f"sc:NOTICES[{i}][2]")}>{x}</p></article>""" for i, (t, b, x) in enumerate(SC.NOTICES))
    shard = pic("sc_hero", "", "(min-width:1240px) 1240px, 100vw", eager=True)
    return (head("shattered-crown", "The Shattered Crown: The Aldari Realm",
                 "The player's primer for The Shattered Crown (5107 AF): the young Aldari Realm, the northern frontier, and the legend of Roderic's broken crown.", "sc_hero")
            + '<body class="w-shattered-crown" id="top">\n' + topbar("The Shattered Crown", nav) + f"""
<main id="main">
<section class="sc-hero wrap">
  <div class="shards" role="img" aria-label="A dark castle in a misty highland valley, split into three shards">
    <div class="shard s1">{shard}</div><div class="shard s2">{shard}</div><div class="shard s3">{shard}</div>
  </div>
  <div class="sc-cap">
    {svg(CROWN, "crown")}
    <p class="micro"{ed("sc:KICKER")}>{SC.KICKER}</p>
    <h1 class="display"{ed("sc:TITLE")}>{SC.TITLE}</h1>
    <p class="hero-sub"{ed("sc:TAGLINE")}>{SC.TAGLINE}</p>
    {systems("shattered-crown")}
  </div>
</section>
<div class="wrap">
  <section class="sc-premise" id="premise">
    <article class="parchment dropcap reveal">{premise}<p class="start"{ed("sc:START")}>{SC.START}</p></article>
    {medallion("sc_medal", "A ruined tower on a green hill", "reveal")}
  </section>
  {divider("realm", "The Realm", "Ezaro, and the cities everyone is watching", CROWN)}
  <div class="grid g3 realm" data-gallery="The Realm">{realm}</div>
  {divider("frontier", "The Northern Frontier", "where the story begins", CROWN)}
  <div class="grid g3 frontier" data-gallery="The Northern Frontier">{frontier}</div>
  {divider("legend", "The Legend of the Crown", "what every Aldari child is told", CROWN)}
  <section class="legend">
    <figure class="legend-fig framed reveal"><div class="pic-in">{pic("sc_roderic" if "sc_roderic" in META else "sc_legend", "Travellers resting around a campfire in the snow", "(min-width:960px) 45vw, 100vw")}</div></figure>
    <article class="parchment dropcap reveal">{legend}</article>
  </section>
</div>
<section class="annals-band" id="history">
  <div class="annals-bg">{pic("sc_castle", "", "100vw")}</div>
  <div class="wrap">
    {divider("", "As the Aldari Tell It", "from the grove to the realm", CROWN)}
    <ol class="annals">{hist}</ol>
  </div>
</section>
<div class="wrap">
  {divider("faith", "The Old Faith", f'<span{ed("sc:FAITH_INTRO")}>{SC.FAITH_INTRO}</span>', TREE)}
  <div class="faiths">{faith}</div>
  {divider("board", "The Thornfield Board", "bounties posted this season", CROWN)}
  <div class="board">{notices}</div>
  <p class="closing reveal"{ed("sc:CLOSING")}>{SC.CLOSING}</p>
</div>
</main>
""" + footer("The Shattered Crown"))


# ─── Brightvale ───────────────────────────────────────────────────────────────
MD_TRIMS = [(" — which, in a sense, is technically true.", ".")]


def md(text):
    for a, b in MD_TRIMS:
        text = text.replace(a, b)
    text = re.sub(r"\[\[([^\]|]+)\|([^\]]+)\]\]", r"\2", text)
    text = re.sub(r"\[\[([^\]]+)\]\]", r"\1", text)
    text = re.sub(r"^# .*\n", "", text, count=1)
    return markdown.markdown(text, extensions=["tables", "sane_lists"])


def md_sections(path):
    """Split a markdown file into {## heading: body}."""
    out, cur = {}, None
    for line in path.read_text(encoding="utf-8").splitlines():
        m = re.match(r"^## (.+)", line)
        if m:
            cur = m.group(1).strip()
            out[cur] = []
        elif cur:
            out[cur].append(line)
    return {k: "\n".join(v).strip().strip("-").strip() for k, v in out.items()}


RESOURCES = [
    ("The Umbra", "What lives in the dark, and what the dark does to living things.", "the-umbra.md"),
    ("A History of the Enduring", "The world's past and its key terms.", "history-and-legendarium.md"),
    ("The Order of Brightvale", "Who runs the Vale, and how.", "order-of-brightvale.md"),
    ("The Guilds", "The five institutions you'll work with.", "guilds.md"),
    ("The Noble Houses", "The aristocracy you'll navigate.", "noble-houses.md"),
    ("Ancestries &amp; Cultures", "Who the Enduring are.", "ancestries.md"),
    ("Rumours &amp; Whispers", "What you've heard before the first expedition.", "rumours.md"),
]
PLACE_IMG = {"medsen": "bv_medsen", "aetherweavers": "bv_aurore", "hvergi": "bv_hvergi", "ruin": "bv_aeldenbarrow",
             "emberfort": "bv_emberfort", "hearthlands": "bv_hearthlands", "other_villages": "bv_villages"}
GUILD_IMG = {"caretakers": "bv_caretakers", "emberguard": "bv_emberguard", "slayers": "bv_slayers",
             "explorers": "bv_explorers", "aetherweavers": "bv_academy"}
ERAS = [("founding", "The Founding", "0&ndash;250"), ("schism", "Age of Strife", "251&ndash;292"),
        ("war", "The Brightblood War", "293&ndash;308"), ("venturer", "The Venturer Age", "309&ndash;356"),
        ("council", "The Council Age", "357&ndash;400")]


def page_brightvale():
    nav = [("world", "The World"), ("vale", "The Vale"), ("umbra", "The Umbra"), ("venturer", "Your Venturer"),
           ("guilds", "Guilds"), ("houses", "Houses"), ("chronicle", "Chronicle"), ("library", "Library")]
    intro = (WWW_MD / "introduction.md").read_text(encoding="utf-8")
    opening = [re.sub(r"\.(?=[A-Z])", ". ", m.strip().strip("*")) for m in re.findall(r"^\*[^*\n].*\*$", intro, re.M)]
    sec = md_sections(WWW_MD / "introduction.md")
    rows = [("The World", "bv_w1", "The Wastes below the plateau"), ("Who You Are", "bv_w2", "Two venturers on a forest trail"),
            ("The Tone", "bv_w3", "Venturers looking down on a ruined city")]
    world_cols = "".join(
        f'<article class="wrow reveal"><figure class="wrow-pic">{pic(k, alt, "(min-width:860px) 40vw, 100vw")}</figure>'
        f'<div class="wrow-text"><p class="micro">{t}</p>{md(sec[t])}</div></article>' for t, k, alt in rows if t in sec)

    chapters = [("world", "The World", "Where you stand", "bv_valley"), ("vale", "The Vale", "Towns & villages", "bv_medsen"),
                ("umbra", "The Umbra", "What waits below", "bv_umbra"), ("venturer", "Your Venturer", "Five steps", "bv_trail"),
                ("guilds", "The Guilds", "Who signs your contract", "bv_slayers"), ("houses", "The Houses", "Old blood, new money", "bv_aurore"),
                ("chronicle", "The Chronicle", "Four centuries", "bv_chron2"), ("library", "The Library", "The long reads", "bv_academy")]
    chap = "".join(f"""<a class="chapter reveal" href="#{i}"><div class="arch">{pic(k, "", "(min-width:1100px) 150px, 45vw")}<span class="num">{n + 1:02d}</span></div>
      <div class="plaque"><span class="title">{t}</span><span class="sub">{s}</span></div></a>""" for n, (i, t, s, k) in enumerate(chapters))

    places = "".join(card(PLACE_IMG[k], n, "", d, "bv-card", e_title=f"bv:PLACES[{i}][1]", e_text=f"bv:PLACES[{i}][2]")
                     for i, (k, n, d) in enumerate(BV.PLACES))
    stages = "".join(f'<li class="reveal"><span class="stage-n">{i + 1}</span><h3{ed(f"bv:UMBRA_STAGES[{i}][0]")}>{n}</h3><p{ed(f"bv:UMBRA_STAGES[{i}][1]")}>{d}</p></li>'
                     for i, (n, d) in enumerate(BV.UMBRA_STAGES))
    beasts = "".join(f'<figure class="beast">{pic(f"bv_m{i}", "An Umbra-touched creature", "(min-width:700px) 240px, 60vw")}</figure>' for i in range(1, 11))
    beasts += f'<figure class="beast">{pic("bv_hdragon", "A hollowed dragon", "(min-width:700px) 240px, 60vw")}</figure>'

    def ancestry(i, key, name, sub, lead, magic, names):
        k = f"bv_anc_{key}" if f"bv_anc_{key}" in META else ("bv_orcs" if key == "orcenfolk" else None)
        art = f'<div class="anc-art pic"><div class="pic-in">{pic(k, name, SIZES_CARD)}</div></div>' if k else ""
        return f"""<article class="card anc reveal">{art}<div class="body"><div class="anc-head"><span class="ico">{ICONS[key]}</span><div><h3{ed(f"bv:ANCESTRIES[{i}][1]")}>{name}</h3><p class="sub"{ed(f"bv:ANCESTRIES[{i}][2]")}>{sub}</p></div></div>
      <p{ed(f"bv:ANCESTRIES[{i}][3]")}>{lead}</p><details><summary>Magic &amp; tradition</summary><p{ed(f"bv:ANCESTRIES[{i}][4]")}>{magic}</p><p class="names"><span class="micro">Names</span> <span{ed(f"bv:ANCESTRIES[{i}][5]")}>{names}</span></p></details></div></article>"""
    ancestries = "".join(ancestry(i, *a) for i, a in enumerate(BV.ANCESTRIES))
    communities = "".join(f'<div class="community reveal"><h4{ed(f"bv:COMMUNITIES[{i}][0]")}>{n}</h4><p{ed(f"bv:COMMUNITIES[{i}][1]")}>{d}</p></div>'
                          for i, (n, d) in enumerate(BV.COMMUNITIES))
    standings = "".join(f'<article class="standing reveal st-{k.lower()}"><h3{ed(f"bv:STANDINGS[{i}][1]")}>{n}</h3><p{ed(f"bv:STANDINGS[{i}][2]")}>{d}</p></article>'
                        for i, (k, n, d) in enumerate(BV.STANDINGS))
    guilds = "".join(f"""<article class="card guild reveal"><div class="pic"><div class="pic-in">{pic(GUILD_IMG[k], strip_tags(n), SIZES_CARD)}</div></div>
      <div class="body"><div class="anc-head"><span class="ico">{ICONS[k]}</span><div><h3{ed(f"bv:GUILDS[{i}][1]")}>{n}</h3><p class="sub"{ed(f"bv:GUILDS[{i}][2]")}>{s}</p></div></div><p{ed(f"bv:GUILDS[{i}][3]")}>{b}</p>
      <p class="leader"><span class="micro">Leadership</span> <span{ed(f"bv:GUILDS[{i}][4]")}>{l}</span></p></div></article>""" for i, (k, n, s, b, l) in enumerate(BV.GUILDS))
    gkeys = ["explorers", "slayers", "caretakers", "aetherweavers", "emberguard"]
    gnames = {"explorers": "Explorers", "slayers": "Slayers", "caretakers": "Caretakers", "aetherweavers": "Academy", "emberguard": "Emberguard"}
    rows = "".join(
        f'<tr><th scope="row"><strong{ed(f"bv:CLASSES[{i}][0]")}>{n}</strong><span{ed(f"bv:CLASSES[{i}][2]")}>{b}</span></th>'
        + "".join(f'<td class="{"on" if g in gs else "off"}" data-label="{gnames[g]}"><span aria-label="{"open to" if g in gs else "not open to"} {gnames[g]}">{"&#10022;" if g in gs else "&middot;"}</span></td>' for g in gkeys)
        + "</tr>" for i, (n, gs, b) in enumerate(BV.CLASSES))
    classes = f"""<div class="class-wrap reveal"><table class="classes"><thead><tr><th scope="col">Class</th>{"".join(f'<th scope="col">{gnames[g]}</th>' for g in gkeys)}</tr></thead><tbody>{rows}</tbody></table></div>"""

    def house(var, i, prefix, n, motto, body, hooks):
        mt = f'<p class="motto">&ldquo;<span{ed(f"bv:{var}[{i}][1]")}>{motto}</span>&rdquo;</p>' if motto != "(none recorded)" else f'<p class="motto none"><span{ed(f"bv:{var}[{i}][1]")}>No motto recorded</span></p>'
        return f'<article class="house reveal"><h4>{prefix} <span{ed(f"bv:{var}[{i}][0]")}>{n}</span></h4>{mt}<p{ed(f"bv:{var}[{i}][2]")}>{body}</p><p class="good"><span class="micro">Good for</span> <span{ed(f"bv:{var}[{i}][3]")}>{hooks}</span></p></article>'
    old = "".join(house("OLD_HOUSES", i, "House", *h) for i, h in enumerate(BV.OLD_HOUSES))
    recent = "".join(house("RECENT_HOUSES", i, "House", *h) for i, h in enumerate(BV.RECENT_HOUSES))
    clans = "".join(house("DWARVEN_CLANS", i, "Clan", *h) for i, h in enumerate(BV.DWARVEN_CLANS))

    era_btns = '<button type="button" data-era-filter="all" aria-pressed="true">All eras</button>' + "".join(
        f'<button type="button" data-era-filter="{k}" aria-pressed="false">{n} <span>{y}</span></button>' for k, n, y in ERAS)
    tl = "".join(f"""<li class="tl-item reveal" data-era="{e}"><span class="tl-year"{ed(f"bv:TIMELINE[{i}][4]")}>{esc(y)}</span><div class="tl-body"><h3{ed(f"bv:TIMELINE[{i}][1]")}>{esc(t)}</h3><p{ed(f"bv:TIMELINE[{i}][2]")}>{esc(d)}</p>{f'<span class="tl-sig"{ed(f"bv:TIMELINE[{i}][3]")}>{esc(s)}</span>' if s else ''}</div></li>"""
                 for i, (e, t, d, s, y) in enumerate(BV.TIMELINE))
    tomes = "".join(f"""<details class="tome reveal"><summary><span class="micro">{i + 1:02d}</span><span class="tome-t">{t}</span><span class="tome-s">{s}</span></summary>
      <div class="tome-body">{md((WWW_MD / f).read_text(encoding="utf-8"))}</div></details>""" for i, (t, s, f) in enumerate(RESOURCES))
    questions = [("Why did you become a Venturer?", "Duty? Desperation? Curiosity? Debt? Glory? A death wish that hasn't been granted yet?"),
                 ("What does your guild mean to you?", "A family? A paycheck? A cause? An obligation you're trying to escape?"),
                 ("What do you carry from your heritage?", "A name? A grudge? A tradition? A gap where a memory used to be?"),
                 ("What are you afraid of in the Wastes?", "Everyone is afraid of something. The ones who say otherwise haven't been out long enough."),
                 ("What is Brightvale to you?", "A prison? A haven? Home?")]
    qs = "".join(f'<li class="reveal"><h3>{q}</h3><p>{a}</p></li>' for q, a in questions)
    premise = md("\n\n".join(sec.get("The World", "").split("\n\n")[-2:]))

    return (head("brightvale", "Brightvale: A Venturer's Primer",
                 "The player's primer for Brightvale, a dark fantasy West Marches campaign: the Vale, the Umbra, and how to build a Venturer.", "bv_hero")
            + '<body class="w-brightvale" id="top">\n' + topbar("Brightvale", nav) + f"""
<main id="main">
<section class="hero wrap">
  <div class="hero-art">
    {pic("bv_hero", "Dark castles rising out of a sea of mist", "(min-width:960px) 62vw, 100vw", eager=True)}
    <div class="vtag" aria-hidden="true"><span>400 AA</span><span class="dot"></span><span>After the Apostasy</span></div>
    <div class="hero-cap">
      <p class="micro">A dark fantasy West Marches campaign</p>
      <h1 class="display">Brightvale</h1>
      <p class="hero-sub">{opening[0] if opening else ""}</p>
      <p class="hero-sub2">{opening[1] if len(opening) > 1 else ""}</p>
      {systems("brightvale")}
    </div>
  </div>
  <div class="hero-side">
    {medallion("bv_medal", "Medsen, the white city, with the Beacon's pillar of fire", "beacon")}
    <article class="panel paper"><p class="micro">The Premise</p>{premise}
      <div class="pills"><a class="pill solid" href="#venturer">Build a Venturer</a><a class="pill" href="#umbra">The Umbra</a><a class="pill" href="#library">The Library</a></div>
    </article>
  </div>
</section>
<div class="wrap">
  {divider("", "Chapters", "where to begin")}
  <nav class="chapters" aria-label="Chapters">{chap}</nav>
  {divider("world", "The World", "who you are, and what this is")}
  <div class="wrows" data-gallery="The World">{world_cols}</div>
  {divider("vale", "The Vale", "the last confirmed safe habitation in the known world")}
  {atlas("bv_map", "The Vale, its roads, and the edge of the Wastes", "Map of Brightvale")}
  <div class="grid g3 places" data-gallery="The Vale">{places}</div>
</div>
<section class="umbra-band" id="umbra">
  <div class="umbra-bg">{pic("bv_umbra", "", "100vw")}</div>
  <div class="wrap">
    {divider("", "The Umbra", "a darkness that thinks, that hungers, that remembers")}
    <div class="umbra-grid">
      <div class="umbra-text reveal">
        <p class="lead">It is not mere darkness. It is a hive-minded shroud that thinks, that hungers, that remembers.</p>
        <p>The Umbra settles like a clinging liquid dark into lowlands, ravines and the spaces beneath things. Only altitude and the Beacon's light push it back. Outside the plateau it is everywhere; in the Wastes, the air itself is its territory.</p>
        <p>It hungers for magic. The greater the arcane potency, the faster it comes. It hums with a constant low vibration, the <strong>Malignant Echo</strong>, felt more than heard. Extended exposure wears away focus, then memory, then thought. The full subversion of a mind is called <strong>Hollowing</strong>, and the shell that walks afterwards still fights like the soldier it was.</p>
      </div>
      <ol class="stages">{stages}</ol>
    </div>
    <p class="micro beasts-label reveal">What walks there &middot; scroll &rarr;</p>
    <div class="beasts" tabindex="0" data-gallery="What Walks There" aria-label="Gallery of Umbra-touched creatures">{beasts}</div>
    <blockquote class="quote reveal"><p>&ldquo;The Scholars talk of the Umbra as a darkness to be feared. We know it as a beast to be bled.&rdquo;</p><cite>First Slayer Makjar One-Eyed</cite></blockquote>
  </div>
</section>
<div class="wrap">
  {divider("venturer", "Building a Venturer", "five steps, take them in order, or don't")}
  <p class="lead reveal">Before you choose what your character can do, decide who they are.</p>
  <h3 class="step reveal"><span class="micro">Step 1</span> Heritage: your ancestry and your community</h3>
  <div class="grid g3 ancestries" data-gallery="Ancestries">{ancestries}</div>
  <div class="communities">{communities}</div>
  <h3 class="step reveal"><span class="micro">Step 2</span> Nobility &amp; standing</h3>
  <div class="standings">{standings}</div>
  <h3 class="step reveal" id="guilds"><span class="micro">Step 3</span> Your guild</h3>
  <div class="grid g3 guilds" data-gallery="The Guilds">{guilds}</div>
  <h3 class="step reveal"><span class="micro">Step 4</span> Your class, and the guilds that take it</h3>
  {classes}
  <h3 class="step reveal"><span class="micro">Step 5</span> Putting it together</h3>
  <ol class="questions">{qs}</ol>
  <p class="closing reveal">The Wastes will test every answer you give here. Pack accordingly.</p>
  {divider("houses", "The Noble Houses", "old blood, new money, and the clans of Hvergi")}
  <details class="house-group reveal" open><summary><span class="micro">Before the Apostasy</span> The Old Houses</summary><div class="houses">{old}</div></details>
  <details class="house-group reveal"><summary><span class="micro">Elevated since</span> The Recent Houses</summary><div class="houses">{recent}</div></details>
  <details class="house-group reveal"><summary><span class="micro">Hvergi</span> The Dwarven Clans</summary><div class="houses">{clans}</div></details>
  <blockquote class="quote reveal"><p>&ldquo;There is a stair in the Rift that descends for nine days. The maps end because the cartographers end. I am not finished walking it.&rdquo;</p><cite>Grand Explorer Mira Ravenna</cite></blockquote>
  {divider("chronicle", "The Chronicled Years", "four centuries measured in sacrifice, war and hard-won light &middot; all dates AA")}
  <div class="era-filter" role="group" aria-label="Filter by era">{era_btns}</div>
  <ol class="timeline">{tl}</ol>
  {divider("library", "The Library", "the long reads, for before your first expedition")}
  <div class="tomes">{tomes}</div>
</div>
</main>
""" + footer("Brightvale"))


# ─── Styles ───────────────────────────────────────────────────────────────────
GRAIN = ("url(\"data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='160' height='160'><filter id='n'>"
         "<feTurbulence type='fractalNoise' baseFrequency='.85' numOctaves='3' stitchTiles='stitch'/>"
         "<feColorMatrix values='0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 .10 0'/></filter><rect width='100%' height='100%' filter='url(%23n)'/></svg>\")")
MARBLE = ("url(\"data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='900' height='900'><filter id='m'>"
          "<feTurbulence type='fractalNoise' baseFrequency='.0035 .012' numOctaves='5' seed='7'/>"
          "<feColorMatrix values='0 0 0 0 .32  0 0 0 0 .42  0 0 0 0 .46  0 0 0 -2.4 1.25'/></filter><rect width='100%' height='100%' filter='url(%23m)' opacity='.16'/></svg>\")")
MEANDER = ("url(\"data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='28' height='14' viewBox='0 0 28 14'>"
           "<path d='M0 13h4V3h10v7H8V6h3' fill='none' stroke='%23b8862f' stroke-width='1.3'/>"
           "<path d='M14 13h4V3h10' fill='none' stroke='%23b8862f' stroke-width='1.3'/><path d='M0 .7h28M0 13.3h28' stroke='%23b8862f' stroke-width='.8'/></svg>\")")
STARS = ("radial-gradient(1px 1px at 12% 18%,rgba(255,240,210,.55),transparent 60%),radial-gradient(1px 1px at 72% 8%,rgba(255,240,210,.45),transparent 60%),"
         "radial-gradient(1.4px 1.4px at 38% 62%,rgba(255,240,210,.35),transparent 60%),radial-gradient(1px 1px at 88% 44%,rgba(255,240,210,.5),transparent 60%),"
         "radial-gradient(1px 1px at 55% 30%,rgba(255,240,210,.3),transparent 60%),radial-gradient(1.2px 1.2px at 22% 82%,rgba(255,240,210,.4),transparent 60%),"
         "radial-gradient(1px 1px at 93% 90%,rgba(255,240,210,.35),transparent 60%)")


def _svg_url(markup):
    return 'url("data:image/svg+xml;utf8,' + re.sub(r"\s+", " ", markup).strip().replace("#", "%23") + '")'


def _four_corners(size, inner):
    c = size / 2
    urls = []
    for deg in (0, 90, 180, 270):
        g = inner if deg == 0 else f"<g transform='rotate({deg} {c:g} {c:g})'>{inner}</g>"
        urls.append(_svg_url(f"<svg xmlns='http://www.w3.org/2000/svg' width='{size}' height='{size}' viewBox='0 0 {size} {size}'>{g}</svg>"))
    return f"{urls[0]} 0 0/{size}px {size}px no-repeat,{urls[1]} 100% 0/{size}px {size}px no-repeat,{urls[2]} 100% 100%/{size}px {size}px no-repeat,{urls[3]} 0 100%/{size}px {size}px no-repeat"


def _finial_pair(w, h, inner):
    u_top = _svg_url(f"<svg xmlns='http://www.w3.org/2000/svg' width='{w}' height='{h}' viewBox='0 0 {w} {h}'>{inner}</svg>")
    u_bot = _svg_url(f"<svg xmlns='http://www.w3.org/2000/svg' width='{w}' height='{h}' viewBox='0 0 {w} {h}'><g transform='rotate(180 {w/2:g} {h/2:g})'>{inner}</g></svg>")
    return f"{u_top} 50% 0/{w}px {h}px no-repeat,{u_bot} 50% 100%/{w}px {h}px no-repeat"


OA_CORNERS = _four_corners(36, (
    "<path d='M2 34V2h32' fill='none' stroke='#b8862f' stroke-width='2'/>"
    "<path d='M6 28V6h22' fill='none' stroke='#b8862f' stroke-width='1.1'/>"
    "<path d='M6 16h7v-6h-3.5v2.8h1.8' fill='none' stroke='#b8862f' stroke-width='1.1'/>"
    "<path d='M16 6v7h-6' fill='none' stroke='#b8862f' stroke-width='1.1'/>"
    "<path d='M2 2l6 6' stroke='#d8ae56' stroke-width='1'/>"
    "<polygon points='6,6 9.5,4 11,6.5 8.5,9.5 6,8' fill='#b8862f'/>"
    "<circle cx='33' cy='2' r='1.5' fill='#b8862f'/><circle cx='2' cy='33' r='1.5' fill='#b8862f'/>"
))
OA_CORNERS_DK = _four_corners(36, (
    "<path d='M2 34V2h32' fill='none' stroke='#e6ba62' stroke-width='2'/>"
    "<path d='M6 28V6h22' fill='none' stroke='#d4a24c' stroke-width='1.1'/>"
    "<path d='M6 16h7v-6h-3.5v2.8h1.8' fill='none' stroke='#e6ba62' stroke-width='1.1'/>"
    "<path d='M16 6v7h-6' fill='none' stroke='#e6ba62' stroke-width='1.1'/>"
    "<path d='M2 2l6 6' stroke='#f4d286' stroke-width='1'/>"
    "<polygon points='6,6 9.5,4 11,6.5 8.5,9.5 6,8' fill='#f0c46a'/>"
    "<circle cx='33' cy='2' r='1.5' fill='#f0c46a'/><circle cx='2' cy='33' r='1.5' fill='#f0c46a'/>"
))
OA_FINIALS = _finial_pair(64, 14, (
    "<path d='M2 7h20M42 7h20' stroke='#b8862f' stroke-width='1'/>"
    "<polygon points='32,1 38,7 32,13 26,7' fill='#fbf6ea' stroke='#b8862f' stroke-width='1.3'/>"
    "<polygon points='32,3.6 35.4,7 32,10.4 28.6,7' fill='#b8862f'/>"
    "<ellipse cx='20' cy='7' rx='4' ry='1.7' fill='none' stroke='#b8862f' stroke-width='1'/>"
    "<ellipse cx='44' cy='7' rx='4' ry='1.7' fill='none' stroke='#b8862f' stroke-width='1'/>"
    "<circle cx='12' cy='7' r='1.3' fill='#b8862f'/><circle cx='52' cy='7' r='1.3' fill='#b8862f'/>"
))
OA_FINIALS_DK = _finial_pair(64, 14, (
    "<path d='M2 7h20M42 7h20' stroke='#d4a24c' stroke-width='1'/>"
    "<polygon points='32,1 38,7 32,13 26,7' fill='#0f3e47' stroke='#f0c46a' stroke-width='1.3'/>"
    "<polygon points='32,3.6 35.4,7 32,10.4 28.6,7' fill='#f0c46a'/>"
    "<ellipse cx='20' cy='7' rx='4' ry='1.7' fill='none' stroke='#e6ba62' stroke-width='1'/>"
    "<ellipse cx='44' cy='7' rx='4' ry='1.7' fill='none' stroke='#e6ba62' stroke-width='1'/>"
    "<circle cx='12' cy='7' r='1.3' fill='#f0c46a'/><circle cx='52' cy='7' r='1.3' fill='#f0c46a'/>"
))
SC_CORNERS = _four_corners(40, (
    "<path d='M2 38V10C2 5 5 2 10 2H38' fill='none' stroke='#e0a85a' stroke-width='1.8'/>"
    "<path d='M6 32V12C6 8.5 8.5 6 12 6H32' fill='none' stroke='#bc8133' stroke-width='1.1'/>"
    "<path d='M6 19C12 19 16 14 14 9C12 13 9 14 6 14' fill='none' stroke='#e0a85a' stroke-width='1.15'/>"
    "<path d='M19 6C19 12 14 16 9 14C13 12 14 9 14 6' fill='none' stroke='#e0a85a' stroke-width='1.15'/>"
    "<polygon points='7,7 11,5 12,8 8,12 5,11' fill='#e0a85a'/>"
    "<polygon points='38,2 34,0.6 35.5,2 34,3.4' fill='#e0a85a'/>"
    "<polygon points='2,38 0.6,34 2,35.5 3.4,34' fill='#e0a85a'/>"
))
SC_FINIALS = _finial_pair(72, 16, (
    "<path d='M2 8h22M48 8h22' stroke='#bc8133' stroke-width='1'/>"
    "<path d='M26 11L29 4L36 9L43 4L46 11Z' fill='#122039' stroke='#e0a85a' stroke-width='1.2' stroke-linejoin='round'/>"
    "<polygon points='36,1.5 39,8 36,14.5 33,8' fill='#e0a85a'/>"
    "<circle cx='21' cy='8' r='1.5' fill='#e0a85a'/><circle cx='51' cy='8' r='1.5' fill='#e0a85a'/>"
))
BV_CORNERS = _four_corners(38, (
    "<path d='M2 36V8Q2 2 8 2H36' fill='none' stroke='#d4b47a' stroke-width='1.6'/>"
    "<path d='M6 30V11Q6 6 11 6H30' fill='none' stroke='#a68b5b' stroke-width='1'/>"
    "<path d='M2 20Q12 18 18 12Q20 6 20 2' fill='none' stroke='#d4b47a' stroke-width='1.1'/>"
    "<path d='M9 3.5C9.5 7 11 8.5 14.5 9C11 9.5 9.5 11 9 14.5C8.5 11 7 9.5 3.5 9C7 8.5 8.5 7 9 3.5Z' fill='#d4b47a'/>"
    "<circle cx='35' cy='2' r='1.3' fill='#d4b47a'/><circle cx='2' cy='35' r='1.3' fill='#d4b47a'/>"
))
BV_FINIALS = _finial_pair(64, 14, (
    "<path d='M2 7h22M40 7h22' stroke='#a68b5b' stroke-width='1'/>"
    "<path d='M32 0.5C33 5 35 6 39.5 7C35 8 33 9 32 13.5C31 9 29 8 24.5 7C29 6 31 5 32 0.5Z' fill='#d4b47a'/>"
    "<circle cx='18' cy='7' r='1.4' fill='#a68b5b'/><circle cx='46' cy='7' r='1.4' fill='#a68b5b'/>"
))

CSS = r"""/* Emberdawn player site. Generated by website/build.py: edit there, not here. */
:root{--maxw:1240px;--r:22px;--gap:clamp(14px,2vw,22px);--display:"Cinzel",Georgia,serif;--serif:"Cormorant Garamond",Georgia,serif;--sans:"Josefin Sans",system-ui,sans-serif;
 --bg:#0b0b0d;--bg-2:#121217;--panel:#17171d;--text:#e6e0d2;--text-2:#cbc4b5;--dim:#9d978a;--gold:#a68b5b;--gold-hi:#d9b56e;--line:rgba(166,139,91,.42);--link:#d9b56e;
 --paper:#d7d2c6;--paper-ink:#1b1716;--accent:#5b0f1a;--chip-ink:#140f0a}
*,*::before,*::after{box-sizing:border-box}
html{scroll-behavior:smooth;scroll-padding-top:120px;-webkit-text-size-adjust:100%}
body{margin:0;background:var(--bg);color:var(--text);font-family:var(--serif);font-weight:500;font-size:clamp(1.08rem,.98rem + .32vw,1.24rem);line-height:1.6;-webkit-font-smoothing:antialiased;text-rendering:optimizeLegibility;overflow-x:clip}
img{display:block;max-width:100%;height:auto}
a{color:var(--link);text-decoration-thickness:1px;text-underline-offset:.18em}
h1,h2,h3,h4{margin:0;font-weight:500;line-height:1.15;text-wrap:balance}
p{margin:0 0 .85em}p:last-child{margin-bottom:0}
figure{margin:0}
.wrap{width:min(var(--maxw),100% - 2*clamp(16px,4vw,44px));margin-inline:auto}
.micro{font-family:var(--sans);font-size:.7rem;font-weight:600;letter-spacing:.22em;text-transform:uppercase;color:var(--dim);margin:0 0 .5em}
.svg{display:inline-flex;line-height:0}.svg svg{width:100%;height:100%}
.skip{position:absolute;left:-9999px;top:8px;z-index:100;background:var(--panel);color:var(--text);padding:10px 14px;border-radius:8px}.skip:focus{left:12px}
:focus-visible{outline:2px solid var(--gold-hi);outline-offset:3px}
.display{font-family:var(--display);font-size:clamp(2.7rem,1.3rem + 6vw,6.2rem);line-height:.95;letter-spacing:.01em;font-weight:500}
.hero-sub{font-size:clamp(1.15rem,1rem + .6vw,1.55rem);font-style:italic;max-width:36ch;margin-top:.6em}
.lead{font-size:clamp(1.2rem,1.05rem + .5vw,1.5rem);line-height:1.45;max-width:60ch}
.closing{text-align:center;font-size:clamp(1.25rem,1.05rem + .8vw,1.7rem);font-style:italic;margin:clamp(40px,7vw,80px) auto 0;max-width:34ch}
.js .reveal{opacity:0;transform:translateY(14px);transition:opacity .8s ease,transform .8s ease}
.js .reveal.in{opacity:1;transform:none}
@media (prefers-reduced-motion:reduce){html{scroll-behavior:auto}.js .reveal{opacity:1;transform:none;transition:none}*{animation:none!important}}

/* top bar */
.top{position:sticky;top:0;z-index:40;background:color-mix(in srgb,var(--bg) 84%,transparent);-webkit-backdrop-filter:blur(12px);backdrop-filter:blur(12px);border-bottom:1px solid var(--line)}
.top-in{display:flex;align-items:center;gap:16px;min-height:60px}
.brand{font-family:var(--sans);font-size:.72rem;font-weight:600;letter-spacing:.2em;text-transform:uppercase;color:var(--dim);text-decoration:none;white-space:nowrap;padding:8px 0}
.brand:hover{color:var(--text)}
.top-name{font-family:var(--display);font-size:1.05rem;letter-spacing:.06em;white-space:nowrap}
.chips{display:flex;gap:6px;overflow-x:auto;scrollbar-width:none;margin-left:auto;padding:10px 12px;-webkit-mask-image:linear-gradient(90deg,transparent,#000 12px,#000 calc(100% - 12px),transparent);mask-image:linear-gradient(90deg,transparent,#000 12px,#000 calc(100% - 12px),transparent)}
.chips::-webkit-scrollbar{display:none}
.chip{flex:none;font-family:var(--sans);font-size:.68rem;font-weight:600;letter-spacing:.15em;text-transform:uppercase;padding:8px 13px 7px;border:1px solid var(--line);border-radius:999px;color:var(--dim);text-decoration:none;transition:background .2s,color .2s,border-color .2s}
.chip:hover,.chip.on{color:var(--chip-ink);background:var(--gold-hi);border-color:var(--gold-hi)}
@media (max-width:860px){.top-in{flex-wrap:wrap;gap:4px 14px;min-height:0;padding-top:6px}.top-name{margin-left:auto}.chips{flex-basis:100%;margin:0 calc(-1*clamp(16px,4vw,44px));padding:4px clamp(16px,4vw,44px) 10px}}

/* dividers */
.divider{display:flex;align-items:center;gap:12px 16px;flex-wrap:wrap;margin:clamp(56px,9vw,110px) 0 clamp(20px,3vw,30px)}
.divider h2{font-family:var(--display);font-size:clamp(1.75rem,1.2rem + 2.2vw,2.9rem)}
.divider .cap{font-style:italic;color:var(--dim);margin:0;font-size:1.05em}
.divider .line{flex:1 1 80px;height:1px;background:var(--line)}
.divider .orn{width:18px;height:18px;color:var(--gold-hi)}

/* grids & cards */
.grid{display:grid;gap:var(--gap);grid-template-columns:repeat(auto-fill,minmax(min(100%,var(--min,270px)),1fr))}
.card{background:var(--panel);border-radius:var(--r);overflow:hidden;display:flex;flex-direction:column;position:relative}
.card .pic{aspect-ratio:4/3;position:relative;background:var(--bg-2)}
.pic-in{position:relative;width:100%;height:100%;overflow:hidden}
.pic-in::after{content:"";position:absolute;inset:0;pointer-events:none;z-index:1}
.card .pic img,.pic-in img{width:100%;height:100%;object-fit:cover;transition:transform 1.2s cubic-bezier(.2,.7,.2,1)}
img[data-crop]{object-position:var(--fp,50% 50%);transform-origin:var(--fp,50% 50%)}
img[data-crop][style*="--fz"]{transform:scale(var(--fz,1))}
.card:hover .pic img,.card:hover .pic-in img,.framed:hover .pic-in img{transform:scale(calc(var(--fz,1) * 1.045))}
body.editing .card:hover .pic img,body.editing .card:hover .pic-in img,body.editing .framed:hover .pic-in img,body.editing .age:hover .age-img img,body.editing .chapter:hover .arch img{transform:scale(var(--fz,1))}
.card .pic.blank .pic-in{display:grid;place-items:center;color:var(--gold);background:var(--bg-2)}
.card .pic.blank .rose{position:absolute;inset:12%;opacity:.45}
.card .pic.blank .initial{font-family:var(--display);font-size:3.2rem;color:var(--gold-hi);position:relative}
.card .body{padding:clamp(16px,2vw,22px) clamp(18px,2vw,24px) clamp(20px,2.2vw,26px);flex:1}
.card h3{font-family:var(--display);font-size:1.22rem;margin-bottom:.2em}
.card .sub{font-family:var(--sans);font-size:.68rem;font-weight:600;letter-spacing:.18em;text-transform:uppercase;color:var(--gold-hi);margin-bottom:.8em}
.card p{color:var(--text-2);font-size:.97em}
.panel{background:var(--panel);border-radius:var(--r);padding:clamp(20px,3vw,32px);position:relative}
.paper{background-color:var(--paper);background-image:__GRAIN__;color:var(--paper-ink)}
.paper .micro{color:color-mix(in srgb,var(--paper-ink) 60%,transparent)}
.medallion{position:relative;aspect-ratio:1;border-radius:50%;width:84%;max-width:360px;margin-inline:auto}
.medallion img{width:100%;height:100%;object-fit:cover;border-radius:50%}
.medallion .rings{position:absolute;inset:-7%;color:var(--gold-hi);opacity:.6;pointer-events:none}
.pills{display:flex;flex-wrap:wrap;gap:8px;margin-top:18px}
.pill,.btn{display:inline-flex;align-items:center;gap:.5em;font-family:var(--sans);font-size:.7rem;font-weight:600;letter-spacing:.16em;text-transform:uppercase;padding:10px 16px 9px;border-radius:999px;border:1px solid currentColor;text-decoration:none;color:inherit}
.pill.solid,.btn{background:var(--accent);border-color:var(--accent);color:#f3e8d6}
.pill:hover,.btn:hover{filter:brightness(1.15)}

/* atlas */
.atlas{position:relative;border-radius:var(--r);overflow:hidden;margin-bottom:var(--gap);background:var(--bg-2)}
.atlas a{display:block}
.atlas img{width:100%;max-height:78vh;object-fit:cover}
.atlas-rings{position:absolute;width:min(42vw,420px);aspect-ratio:1;right:-6%;top:-12%;color:var(--gold-hi);opacity:.5;pointer-events:none}
.atlas figcaption{position:absolute;left:0;right:0;bottom:0;padding:clamp(16px,3vw,28px);background:linear-gradient(transparent,rgba(0,0,0,.78));color:#efe6d4;display:flex;flex-wrap:wrap;align-items:baseline;gap:6px 14px;pointer-events:none}
.atlas figcaption .micro{color:#d9c79e;margin:0}
.atlas-cap{font-family:var(--display);font-size:clamp(1.05rem,.9rem + .6vw,1.45rem)}
.atlas-hint{margin-left:auto;font-family:var(--sans);font-size:.66rem;letter-spacing:.16em;text-transform:uppercase;opacity:.75}
dialog#lightbox{border:0;padding:10px 14px;background:transparent;width:min(1320px,98vw);max-width:98vw;max-height:98vh;color:#f0e9db;overflow:visible}
dialog#lightbox::backdrop{background:rgba(5,5,8,.92)}
.lb-shell{position:relative;display:flex;flex-direction:column;align-items:center;gap:8px;max-height:calc(98vh - 20px)}
.lb-close{position:fixed;top:14px;right:18px;z-index:6;width:36px;height:36px;border-radius:50%;border:1px solid rgba(255,255,255,.22);background:rgba(10,10,14,.55);color:#ddd;font-size:1.45rem;line-height:1;display:grid;place-items:center;cursor:pointer;transition:background .18s,color .18s,border-color .18s}
.lb-close:hover{background:rgba(255,255,255,.16);border-color:rgba(255,255,255,.5);color:#fff}
.lb-stage{position:relative;width:100%;display:grid;grid-template-columns:auto minmax(0,1fr) auto;align-items:center;gap:clamp(8px,1.6vw,20px)}
.lb-frame{display:grid;place-items:center;min-width:0}
.lb-frame img{max-width:100%;max-height:78vh;width:auto;height:auto;object-fit:contain;border-radius:6px}
dialog#lightbox.lb-compact .lb-frame img{max-height:84vh}
.lb-frame.is-tall{display:block;width:min(860px,82vw);height:min(76vh,760px);margin-inline:auto;overflow-y:auto;overflow-x:hidden;border-radius:6px;overscroll-behavior:contain;scrollbar-width:thin;scrollbar-color:rgba(255,255,255,.32) transparent}
dialog#lightbox.lb-compact .lb-frame.is-tall{height:min(82vh,820px)}
.lb-frame.is-tall img{width:100%;height:auto;max-height:none;border-radius:0}
.lb-nav{flex:none;width:44px;height:44px;border-radius:50%;border:1px solid rgba(255,255,255,.22);background:rgba(10,10,14,.5);color:#e6dfd0;font-size:1.9rem;line-height:1;display:grid;place-items:center;cursor:pointer;padding:0 0 3px;transition:background .18s,border-color .18s,color .18s}
.lb-nav:hover{background:rgba(255,255,255,.16);border-color:rgba(255,255,255,.55);color:#fff}
.lb-nav[hidden]{visibility:hidden;pointer-events:none;display:grid}
.lb-info{width:min(1080px,94vw);max-height:20vh;overflow-y:auto;text-align:center;padding:2px 8px 0;background:transparent;border:0;scrollbar-width:thin;scrollbar-color:rgba(255,255,255,.28) transparent}
.lb-meta{color:#bfb8aa;margin:0 0 2px;font-size:.62rem;letter-spacing:.2em}
.lb-cap{font-family:var(--serif);font-style:italic;font-weight:500;font-size:clamp(1.1rem,1rem + .45vw,1.35rem);color:#f4eee0;margin:0;text-transform:none;letter-spacing:.01em}
.lb-sub{font-family:var(--sans);font-size:.64rem;font-weight:600;letter-spacing:.18em;text-transform:uppercase;color:#c9b892;margin:2px 0 0}
.lb-body{margin:5px auto 0;max-width:100ch;text-align:center;color:#d6d0c4;font-size:clamp(.95rem,.92rem + .16vw,1.03rem);line-height:1.45}
.lb-body p{margin:0 0 .45em}.lb-body p:last-child{margin-bottom:0}
.lb-body strong{color:#f5efe0}.lb-body .micro{color:#c9b892;margin-right:6px}
.lb-hint{text-align:center;color:#8e8980;margin:6px 0 0;font-size:.6rem;letter-spacing:.16em}
@media (max-width:680px){
 .lb-stage{grid-template-columns:1fr}
 .lb-nav{position:absolute;top:50%;translate:0 -50%;z-index:4;width:38px;height:38px;font-size:1.6rem;background:rgba(10,10,14,.68)}
 .lb-prev{left:6px}.lb-next{right:6px}
 .lb-frame img{max-height:66vh}
 .lb-frame.is-tall{width:100%;height:62vh}
 .lb-info{max-height:26vh}
}
.zoomable{cursor:zoom-in}

/* footer */
.foot{margin-top:clamp(70px,10vw,130px);border-top:1px solid var(--line);padding:36px 0 calc(40px + env(safe-area-inset-bottom))}
.foot-in{display:flex;flex-wrap:wrap;align-items:center;gap:14px 22px;color:var(--dim);font-size:.95rem}
.foot-in p{margin:0;flex:1 1 320px}
.foot .orn{width:16px;height:16px;color:var(--gold-hi)}
.foot-links{display:flex;gap:18px;font-family:var(--sans);font-size:.7rem;letter-spacing:.16em;text-transform:uppercase}

/* ══════════════ FRONT DOOR (the vault's Home) ══════════════ */
.w-home{--ages-gap:clamp(18px,2.4vw,28px)}
.w-home .divider h1,.w-home .divider h2{font-family:var(--display);font-size:clamp(1.75rem,1.2rem + 2.2vw,2.9rem);color:var(--gold-hi)}
.w-home .home-head{margin:clamp(18px,2.6vw,34px) 0 clamp(16px,2.2vw,24px)}
.w-home .home-head .line{flex:1 1 24px;min-width:16px}
.w-home .foot{margin-top:clamp(38px,5vw,64px)}
.ages{display:grid;gap:var(--ages-gap);grid-template-columns:1fr}
@media (min-width:760px){.ages{grid-template-columns:repeat(3,minmax(0,1fr))}}
.age{display:flex;flex-direction:column;text-decoration:none;color:var(--text);--tint:#2c2f3a}
.age[data-world="old-armis"]{--tint:#0f2a2e}.age[data-world="shattered-crown"]{--tint:#18294a}.age[data-world="brightvale"]{--tint:#2c2f3a}
.age-arch{position:relative;aspect-ratio:4/5;border:1px solid var(--gold);border-bottom:0;border-radius:999px 999px 0 0;padding:9px 9px 0;background:var(--tint);box-shadow:0 0 0 4px var(--bg),0 0 0 5px rgba(166,139,91,.5)}
@media (min-width:760px){.age-arch{aspect-ratio:10/11}}
.age-img{position:relative;height:100%;border-radius:999px 999px 0 0;overflow:hidden;border:1px solid var(--gold);border-bottom:0}
.age-img img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;transition:transform 1.4s cubic-bezier(.2,.7,.2,1)}
.age-img::after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,transparent 70%,color-mix(in srgb,var(--tint) 80%,transparent))}
.age:hover .age-img img,.age:focus-visible .age-img img{transform:scale(calc(var(--fz,1) * 1.05))}
.age-num{position:absolute;left:50%;top:22px;translate:-50% 0;width:54px;height:54px;border-radius:50%;display:grid;place-items:center;font-family:var(--display);font-size:1.1rem;color:#e9cf93;background:rgba(40,38,40,.62);border:1px solid var(--gold-hi);box-shadow:0 0 0 4px rgba(40,38,40,.35);-webkit-backdrop-filter:blur(3px);backdrop-filter:blur(3px)}
.age-plaque{background:var(--tint);border:1px solid var(--gold);border-radius:0 0 18px 18px;padding:20px 20px 18px;text-align:center;box-shadow:0 0 0 4px var(--bg),0 0 0 5px rgba(166,139,91,.5);display:flex;flex-direction:column;align-items:center;flex:1}
.age-plaque .micro{color:var(--gold-hi);margin-bottom:6px}
.age-plaque h2{font-family:var(--display);font-size:clamp(1.4rem,1.08rem + .95vw,1.9rem);color:#e3c27a;margin-bottom:.35em}
.age-text{font-style:italic;color:var(--text-2);max-width:30ch;margin-bottom:14px}
.age-foot{display:flex;flex-wrap:wrap;justify-content:center;align-items:center;gap:10px;margin-top:auto}
.sys{font-family:var(--sans);font-size:.64rem;font-weight:600;letter-spacing:.16em;text-transform:uppercase;border:1px solid rgba(217,181,110,.45);color:var(--text-2);border-radius:999px;padding:8px 13px 7px}
.age .enter{font-family:var(--sans);font-size:.7rem;font-weight:600;letter-spacing:.2em;text-transform:uppercase;color:var(--gold-hi);margin-left:6px}
.home-tl{position:relative;margin-top:clamp(26px,4vw,42px)}
.htl-stops{list-style:none;margin:0;padding:0;position:relative}
.htl-stop[data-world="old-armis"]{--node-c:#4ac0ba}
.htl-stop[data-world="shattered-crown"]{--node-c:#e0a85a}
.htl-stop[data-world="brightvale"]{--node-c:#c8986b}
.htl-link{text-decoration:none;color:inherit;display:flex;align-items:center}
.htl-dot{width:15px;height:15px;border-radius:50%;flex:none;background:var(--bg);border:1.5px solid var(--node-c,var(--gold-hi));box-shadow:inset 0 0 0 3px var(--bg),inset 0 0 0 8px var(--node-c,var(--gold-hi)),0 0 14px color-mix(in srgb,var(--node-c,var(--gold-hi)) 40%,transparent);transition:transform .25s ease,box-shadow .25s ease}
.htl-link:hover .htl-dot,.htl-link:focus-visible .htl-dot{transform:scale(1.18);box-shadow:inset 0 0 0 3px var(--bg),inset 0 0 0 8px var(--node-c,var(--gold-hi)),0 0 20px color-mix(in srgb,var(--node-c,var(--gold-hi)) 75%,transparent)}
.htl-info{display:flex;flex-direction:column}
.htl-year{font-family:var(--display);font-size:clamp(1.08rem,.94rem + .45vw,1.34rem);letter-spacing:.06em;color:#e9d29d;line-height:1.15;transition:color .2s}
.htl-link:hover .htl-year{color:#fff0c4}
.htl-world{font-family:var(--display);font-size:.9rem;color:var(--text-2);margin-top:2px}
.htl-era{font-family:var(--sans);font-size:.6rem;font-weight:600;letter-spacing:.2em;text-transform:uppercase;color:var(--dim);margin-top:4px}
.htl-break-mark{width:24px;height:24px;border-radius:50%;display:grid;place-items:center;background:var(--bg);border:1px solid rgba(196,69,84,.72);box-shadow:0 0 0 3px var(--bg),0 0 18px rgba(184,42,58,.55);color:#d95b68}
.htl-spark{width:13px;height:13px}
.htl-break-label{display:flex;flex-direction:column;line-height:1.2}
.htl-break-name{font-family:var(--sans);font-size:.62rem;font-weight:600;letter-spacing:.2em;text-transform:uppercase;color:#df7d87}
.htl-break-cal{font-family:var(--display);font-size:.82rem;letter-spacing:.08em;color:var(--dim);margin-top:2px}
@media (max-width:759px){
 .home-tl{margin-top:clamp(28px,6vw,40px);padding:4px 0 4px 36px}
 .htl-track{position:absolute;left:11px;top:14px;bottom:14px;width:1px;background:linear-gradient(180deg,#4ac0ba,#e0a85a 48%,#b83242 70%,#8c1e2d 86%,#c8986b)}
 .htl-stops{display:grid;gap:18px}
 .htl-stem{display:none}
 .htl-stop,.htl-break{position:relative}
 .htl-stop .htl-dot{position:absolute;left:-24.5px;top:5px;translate:-50% 0}
 .htl-break{display:flex;align-items:center;padding:4px 0}
 .htl-break-mark{position:absolute;left:-24.5px;top:50%;translate:-50% -50%}
 .htl-break-label{flex-direction:row;align-items:baseline;gap:10px}
}
@media (min-width:760px){
 .home-tl{--tl-y:54px;margin-top:10px}
 .htl-track{position:absolute;left:0;right:0;top:var(--tl-y);height:1px;background:linear-gradient(90deg,transparent 0%,rgba(74,192,186,.65) 10%,#4ac0ba 17%,#e0a85a 50%,#c43c4c 66.7%,rgba(140,30,45,.85) 70%,#c8986b 84%,rgba(200,152,107,.45) 94%,transparent 100%)}
 .htl-stops{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:var(--ages-gap)}
 .htl-stop[data-world="old-armis"]{grid-column:1}
 .htl-stop[data-world="shattered-crown"]{grid-column:2}
 .htl-stop[data-world="brightvale"]{grid-column:3}
 .htl-stop{position:relative;padding-top:calc(var(--tl-y) + 20px);display:flex;flex-direction:column;align-items:center;text-align:center}
 .htl-stem{position:absolute;left:50%;top:4px;width:1px;height:calc(var(--tl-y) - 16px);translate:-50% 0;background:linear-gradient(180deg,transparent,color-mix(in srgb,var(--node-c,var(--gold)) 70%,transparent));pointer-events:none}
 .htl-link{flex-direction:column;align-items:center}
 .htl-dot{position:absolute;left:50%;top:var(--tl-y);translate:-50% -50%}
 .htl-info{align-items:center}
 .htl-world{position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%);white-space:nowrap}
 .htl-break{position:absolute;left:calc(66.6667% + var(--ages-gap) / 6);top:var(--tl-y);translate:-50% 0;pointer-events:none}
 .htl-break-mark{position:absolute;left:50%;top:0;translate:-50% -50%}
 .htl-break-label{position:absolute;left:50%;bottom:18px;translate:-50% 0;align-items:center;text-align:center;white-space:nowrap}
}
.systems{font-family:var(--sans);font-size:.68rem;font-weight:600;letter-spacing:.18em;text-transform:uppercase;margin:1.1em 0 0;display:flex;flex-wrap:wrap;gap:8px;align-items:center}
.systems b{font-weight:600;border:1px solid currentColor;border-radius:999px;padding:6px 12px 5px}
.systems span{opacity:.75}
.stele .systems,.sc-cap .systems{justify-content:center}
.stele .systems{color:var(--accent)}.sc-cap .systems{color:#6e2531}.hero-cap .systems{color:#e0c48a}

/* ══════════════ BRIGHTVALE: obsidian, shadow plum, blood wine ══════════════ */
.w-brightvale{--bg:#0b0b0d;--bg-2:#141219;--panel:#1a1820;--text:#e3ded3;--text-2:#cdc6b9;--dim:#9a958b;--gold:#a68b5b;--gold-hi:#d4b47a;--line:rgba(166,139,91,.4);--link:#d4b47a;--paper:#d7d2c6;--paper-ink:#2a1b2e;--accent:#5b0f1a}
body.w-brightvale{background:radial-gradient(1200px 700px at 10% -5%,rgba(42,27,46,.85),transparent 60%),radial-gradient(900px 600px at 100% 40%,rgba(91,15,26,.3),transparent 60%),#0b0b0d}
.w-brightvale .hero{display:grid;gap:var(--gap);padding-top:clamp(14px,2.5vw,28px)}
@media (min-width:960px){.w-brightvale .hero{grid-template-columns:minmax(0,1.65fr) minmax(0,1fr)}}
.hero-art{position:relative;border-radius:var(--r);overflow:hidden;min-height:clamp(460px,76svh,780px);display:flex;align-items:flex-end;isolation:isolate}
.hero-art>img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;z-index:-2}
.hero-art::after{content:"";position:absolute;inset:0;z-index:-1;background:linear-gradient(180deg,rgba(11,11,13,.1) 25%,rgba(11,11,13,.92) 88%),radial-gradient(80% 60% at 0% 100%,rgba(91,15,26,.45),transparent)}
.hero-cap{padding:clamp(22px,4vw,50px)}
.hero-cap .micro{color:#d6c39c}
.hero-sub2{font-style:italic;color:var(--gold-hi);font-size:clamp(1.05rem,.95rem + .4vw,1.3rem)}
.vtag{position:absolute;right:18px;top:22px;writing-mode:vertical-rl;display:flex;gap:10px;align-items:center;font-family:var(--sans);font-size:.66rem;font-weight:600;letter-spacing:.24em;text-transform:uppercase;color:#d6c39c}
.vtag .dot{width:5px;height:5px;border-radius:50%;background:currentColor}
.hero-side{display:grid;gap:var(--gap);align-content:start}
@media (min-width:640px) and (max-width:959px){.hero-side{grid-template-columns:minmax(0,.8fr) minmax(0,1.2fr);align-items:center}}
.medallion.beacon img{box-shadow:0 0 0 1px rgba(212,180,122,.35),0 0 60px 6px rgba(232,161,74,.22);animation:beacon 7s ease-in-out infinite}
@keyframes beacon{50%{box-shadow:0 0 0 1px rgba(212,180,122,.5),0 0 90px 16px rgba(232,161,74,.34)}}
.chapters{display:grid;gap:var(--gap);grid-template-columns:repeat(2,minmax(0,1fr))}
@media (min-width:640px){.chapters{grid-template-columns:repeat(4,minmax(0,1fr))}}
@media (min-width:1100px){.chapters{grid-template-columns:repeat(8,minmax(0,1fr))}}
.chapter{text-decoration:none;color:var(--text);display:block}
.arch{position:relative;aspect-ratio:3/4;border-radius:999px 999px 18px 18px;overflow:hidden;border:1px solid var(--line)}
.arch img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;transition:transform 1.2s cubic-bezier(.2,.7,.2,1)}
.chapter:hover .arch img{transform:scale(calc(var(--fz,1) * 1.06))}
.arch .num{position:absolute;left:50%;top:16%;translate:-50% 0;font-family:var(--display);font-size:1.1rem;color:#f0e2c2;text-shadow:0 2px 10px #000}
.chapter .plaque{display:block;margin:-26px 8px 0;position:relative;text-align:center;background-color:var(--paper);background-image:__GRAIN__;color:var(--paper-ink);border-radius:12px;padding:11px 10px 10px}
.chapter .title{display:block;font-family:var(--display);font-size:.98rem}
.chapter .sub{display:block;font-size:.85rem;font-style:italic;opacity:.75}
.wrows{display:grid;gap:var(--gap)}
.wrow{display:grid;background:var(--panel);border-radius:var(--r);overflow:hidden;border:1px solid rgba(166,139,91,.18)}
.wrow-pic{min-height:240px;position:relative}
.wrow-pic img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.wrow-text{padding:clamp(22px,3.5vw,44px)}
.wrow-text p{color:var(--text-2);max-width:72ch}
.wrow-text .micro{color:var(--gold-hi)}
@media (min-width:860px){.wrow{grid-template-columns:minmax(0,2fr) minmax(0,3fr)}.wrow:nth-child(even) .wrow-pic{order:2}}
.w-brightvale .card .pic,.w-brightvale .anc-art{aspect-ratio:4/5;margin:10px 10px 0;padding:9px;border-radius:10px;background:linear-gradient(155deg,#221d2d,#110f17 52%,#1c1726);border:1px solid rgba(212,180,122,.56);box-shadow:inset 0 0 0 1px rgba(255,232,186,.14),inset 0 0 0 4px #0e0c13,inset 0 0 0 5px rgba(166,139,91,.45),0 14px 28px -16px rgba(0,0,0,.85);transition:border-color .35s,box-shadow .35s}
.w-brightvale .card:hover .pic,.w-brightvale .card:hover .anc-art{border-color:rgba(212,180,122,.88);box-shadow:inset 0 0 0 1px rgba(255,232,186,.22),inset 0 0 0 4px #0e0c13,inset 0 0 0 5px rgba(212,180,122,.68),0 16px 32px -14px rgba(0,0,0,.92)}
.w-brightvale .card .pic::before,.w-brightvale .anc-art::before{content:"";position:absolute;inset:3px;background:__BV_CORNERS__;pointer-events:none;z-index:2;opacity:.92}
.w-brightvale .card .pic::after,.w-brightvale .anc-art::after{content:"";position:absolute;inset:-4px 0;background:__BV_FINIALS__;pointer-events:none;z-index:3}
.w-brightvale .card .pic .pic-in,.w-brightvale .anc-art .pic-in{border-radius:4px;box-shadow:inset 0 0 0 1px rgba(212,180,122,.35)}
.w-brightvale .card .pic .pic-in::after,.w-brightvale .anc-art .pic-in::after{inset:5px;border-radius:2px;border:1px solid rgba(212,180,122,.3);box-shadow:inset 0 0 24px rgba(6,4,10,.45)}
.w-brightvale .places{--min:250px}
.umbra-band{position:relative;isolation:isolate;margin-top:clamp(56px,9vw,110px);padding:1px 0 clamp(60px,9vw,110px);background:#09070c}
.umbra-bg{position:absolute;inset:0;z-index:-1;overflow:hidden}
.umbra-bg img{width:100%;height:100%;object-fit:cover;opacity:.32;filter:saturate(.6) hue-rotate(-10deg)}
.umbra-bg::after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,#0b0b0d,rgba(20,10,28,.55) 30%,rgba(20,10,28,.6) 70%,#0b0b0d),radial-gradient(70% 50% at 50% 50%,rgba(107,88,166,.18),transparent)}
.umbra-band .divider .orn{color:#b9a7e0}
.umbra-grid{display:grid;gap:clamp(24px,4vw,48px)}
@media (min-width:960px){.umbra-grid{grid-template-columns:1.15fr 1fr}}
.umbra-text p{color:var(--text-2)}.umbra-text .lead{color:var(--text)}
.stages{list-style:none;margin:0;padding:0;display:grid;gap:12px}
.stages li{position:relative;padding:16px 18px 16px 62px;border:1px solid rgba(185,167,224,.25);border-radius:16px;background:rgba(20,14,28,.6)}
.stage-n{position:absolute;left:16px;top:14px;width:32px;height:32px;border-radius:50%;display:grid;place-items:center;font-family:var(--display);color:#b9a7e0;border:1px solid rgba(185,167,224,.5)}
.stages h3{font-family:var(--display);font-size:1.1rem;margin-bottom:.25em}
.stages p{color:var(--text-2);font-size:.96em}
.beasts-label{margin-top:clamp(36px,5vw,56px)}
.beasts{display:flex;gap:14px;overflow-x:auto;scroll-snap-type:x mandatory;padding:4px 2px 16px;scrollbar-color:var(--gold) transparent;scrollbar-width:thin}
.beast{flex:0 0 clamp(170px,22vw,240px);aspect-ratio:2/3;border-radius:999px 999px 14px 14px;overflow:hidden;scroll-snap-align:start;border:1px solid rgba(185,167,224,.25)}
.beast img{width:100%;height:100%;object-fit:cover;filter:saturate(.75)}
.quote{margin:clamp(40px,6vw,70px) auto 0;max-width:46ch;text-align:center}
.quote p{font-size:clamp(1.3rem,1.1rem + .9vw,1.9rem);font-style:italic;line-height:1.35}
.quote cite{display:block;margin-top:12px;font-family:var(--sans);font-style:normal;font-size:.7rem;letter-spacing:.2em;text-transform:uppercase;color:var(--gold-hi)}
.step{font-family:var(--display);font-size:clamp(1.25rem,1.05rem + .8vw,1.65rem);margin:clamp(40px,6vw,64px) 0 18px;display:flex;flex-direction:column;gap:4px}
.step .micro{margin:0;color:var(--gold-hi)}
.anc-head{display:flex;gap:14px;align-items:center;margin-bottom:12px}
.anc-head h3{margin:0}.anc-head .sub{margin:2px 0 0}
.ico{flex:none;width:46px;height:46px;border-radius:50%;border:1px solid var(--line);display:grid;place-items:center;color:var(--gold-hi)}
.ico svg{width:24px;height:24px}
.w-brightvale .anc-art{aspect-ratio:16/9;position:relative}.anc-art img{width:100%;height:100%;object-fit:cover}
details>summary{cursor:pointer}
.anc details{margin-top:12px;border-top:1px solid var(--line);padding-top:10px}
.anc summary{font-family:var(--sans);font-size:.7rem;font-weight:600;letter-spacing:.16em;text-transform:uppercase;color:var(--gold-hi)}
.anc details p{margin-top:10px}
.names .micro{display:inline;margin-right:6px}
.communities{display:grid;gap:10px;grid-template-columns:repeat(auto-fill,minmax(min(100%,250px),1fr));margin-top:var(--gap)}
.community{border:1px solid var(--line);border-radius:14px;padding:14px 16px}
.community h4{font-family:var(--display);font-size:1rem;color:var(--gold-hi);margin-bottom:.3em}
.community p{font-size:.93em;color:var(--text-2)}
.standings{display:grid;gap:var(--gap);grid-template-columns:repeat(auto-fit,minmax(min(100%,240px),1fr))}
.standing{border-radius:var(--r);padding:22px;background:var(--panel);border-top:3px solid var(--gold)}
.standing h3{font-family:var(--display);font-size:1.12rem;margin-bottom:.5em}
.standing p{color:var(--text-2);font-size:.96em}
.st-old{border-color:#0062ff}.st-recent{border-color:#2bb3ee}.st-minor{border-color:#9a958b}.st-none{border-color:#5b0f1a}
.w-brightvale .guilds{--min:300px}
.w-brightvale .guild .pic{aspect-ratio:16/10;border-radius:10px}
.leader{margin-top:12px;font-size:.92em}.leader .micro{display:block;color:var(--gold-hi)}
.class-wrap{overflow-x:auto;border:1px solid var(--line);border-radius:var(--r);-webkit-overflow-scrolling:touch}
.classes{border-collapse:collapse;width:100%;min-width:720px}
.classes th,.classes td{padding:14px 12px;border-bottom:1px solid rgba(166,139,91,.18);text-align:center;vertical-align:middle}
.classes thead th{font-family:var(--sans);font-size:.66rem;letter-spacing:.14em;text-transform:uppercase;color:var(--dim);font-weight:600}
.classes tbody th{text-align:left;font-weight:400;width:46%}
.classes tbody th strong{display:block;font-family:var(--display);font-weight:500;font-size:1.05rem}
.classes tbody th span{display:block;font-size:.88em;color:var(--text-2)}
.classes td.on{color:var(--gold-hi);font-size:1.15rem}.classes td.off{color:#4a4650}
.classes tbody tr:last-child>*{border-bottom:0}
.classes thead th:first-child,.classes tbody th{position:sticky;left:0;background:#15131a}
.questions{list-style:none;padding:0;margin:0;display:grid;gap:var(--gap);grid-template-columns:repeat(auto-fit,minmax(min(100%,280px),1fr));counter-reset:q}
.questions li{border-left:2px solid var(--accent);padding:6px 0 6px 18px}
.questions h3{font-family:var(--display);font-size:1.08rem;margin-bottom:.35em}
.questions p{color:var(--text-2);font-style:italic}
.house-group{border-top:1px solid var(--line);padding:6px 0}
.house-group>summary{list-style:none;display:flex;flex-direction:column;gap:2px;padding:18px 0;font-family:var(--display);font-size:clamp(1.25rem,1.05rem + .8vw,1.6rem)}
.house-group>summary::-webkit-details-marker{display:none}
.house-group>summary::after{content:"+";position:absolute;right:4px;font-family:var(--sans);color:var(--gold-hi)}
.house-group{position:relative}.house-group[open]>summary::after{content:"\2013"}
.house-group>summary .micro{margin:0;color:var(--gold-hi)}
.houses{display:grid;gap:var(--gap);grid-template-columns:repeat(auto-fill,minmax(min(100%,300px),1fr));padding-bottom:24px}
.house{background-color:var(--paper);background-image:__GRAIN__;color:var(--paper-ink);border-radius:18px;padding:22px}
.house h4{font-family:var(--display);font-size:1.15rem}
.house .motto{font-style:italic;color:#5b0f1a;margin:.3em 0 .8em}.house .motto.none{opacity:.6}
.house p{font-size:.95em}
.house .good{margin-top:12px;font-size:.88em}.house .good .micro{display:block;color:#5b0f1a}
.era-filter{display:flex;gap:8px;overflow-x:auto;padding-bottom:10px;margin-bottom:18px;scrollbar-width:none}
.era-filter::-webkit-scrollbar{display:none}
.era-filter button{flex:none;font-family:var(--sans);font-size:.68rem;font-weight:600;letter-spacing:.14em;text-transform:uppercase;padding:9px 14px 8px;border-radius:999px;border:1px solid var(--line);background:transparent;color:var(--dim);cursor:pointer}
.era-filter button span{opacity:.7;letter-spacing:.05em}
.era-filter button[aria-pressed="true"]{background:var(--gold-hi);color:#140f0a;border-color:var(--gold-hi)}
.timeline{list-style:none;margin:0;padding:0;position:relative}
.timeline::before{content:"";position:absolute;left:clamp(84px,14vw,130px);top:8px;bottom:8px;width:1px;background:var(--line)}
.tl-item{display:grid;grid-template-columns:clamp(84px,14vw,130px) 1fr;gap:0 clamp(18px,3vw,34px);padding:12px 0}
.tl-item[hidden]{display:none}
.tl-year{font-family:var(--display);color:var(--gold-hi);text-align:right;font-size:.95rem;padding-top:3px}
.tl-body{position:relative}
.tl-body::before{content:"";position:absolute;left:calc(-1*clamp(18px,3vw,34px) - 4px);top:10px;width:9px;height:9px;border-radius:50%;background:var(--bg);border:1px solid var(--gold-hi)}
.tl-body h3{font-family:var(--display);font-size:1.08rem;margin-bottom:.25em}
.tl-body p{color:var(--text-2);font-size:.96em;max-width:68ch}
.tl-sig{display:inline-block;margin-top:6px;font-family:var(--sans);font-size:.64rem;letter-spacing:.16em;text-transform:uppercase;color:#e6b3b3;border:1px solid rgba(140,30,45,.7);background:rgba(91,15,26,.35);border-radius:999px;padding:4px 10px 3px}
.tomes{display:grid;gap:12px}
.tome{border:1px solid var(--line);border-radius:18px;background:var(--panel)}
.tome>summary{list-style:none;display:grid;grid-template-columns:auto 1fr;gap:2px 16px;align-items:baseline;padding:18px 22px}
.tome>summary::-webkit-details-marker{display:none}
.tome>summary .micro{grid-row:span 2;margin:0;color:var(--gold-hi)}
.tome-t{font-family:var(--display);font-size:1.2rem}
.tome-s{font-style:italic;color:var(--dim);font-size:.95em}
.tome[open]>summary{border-bottom:1px solid var(--line)}
.tome-body{padding:clamp(18px,3vw,32px) clamp(18px,4vw,44px);max-width:78ch;color:var(--text-2)}
.tome-body h2,.tome-body h3,.tome-body h4{font-family:var(--display);color:var(--text);margin:1.4em 0 .5em}
.tome-body h2{font-size:1.45rem}.tome-body h3{font-size:1.2rem}.tome-body h4{font-size:1.05rem}
.tome-body hr{border:0;border-top:1px solid var(--line);margin:1.6em 0}
.tome-body ul,.tome-body ol{padding-left:1.2em}.tome-body li{margin:.3em 0}
.tome-body strong{color:var(--text)}
.tome-body blockquote{margin:1em 0;padding:.2em 0 .2em 1em;border-left:2px solid var(--accent);font-style:italic}
.tome-body table{border-collapse:collapse;width:100%;font-size:.92em;display:block;overflow-x:auto}
.tome-body th,.tome-body td{border-bottom:1px solid rgba(166,139,91,.2);padding:8px 10px;text-align:left;vertical-align:top}

/* ══════════════ OLD ARMIS: azure, ivory marble and gold (+ culture accent themes) ══════════════ */
.w-old-armis{--bg:#f2e9d6;--bg-2:#e6d9bd;--panel:#fbf6ea;--text:#1a2333;--text-2:#2f3846;--dim:#6b6a66;--gold:#b8862f;--gold-hi:#9a6a12;--line:rgba(160,112,32,.42);--link:#1e6e74;--paper:#0f3e47;--paper-ink:#f6ecd6;--accent:#1e6e74;--great-bg:#0f3e47;--glow:rgba(30,110,116,.12);--chip-ink:#fff;--r:3px}
.w-old-armis.c-aldari{--bg:#efeade;--panel:#f9f5eb;--accent:#2a5a3b;--link:#2a5a3b;--gold:#a3782c;--gold-hi:#825c19;--great-bg:#1c3b28;--glow:rgba(42,90,59,.13)}
.w-old-armis.c-elves{--bg:#edf1ec;--panel:#f8faf6;--accent:#2d5c52;--link:#2d5c52;--gold:#9c8444;--gold-hi:#7a652e;--great-bg:#1b3834;--glow:rgba(45,92,82,.13)}
.w-old-armis.c-anhiseret{--bg:#f3e7cf;--panel:#fcf5e6;--accent:#1d4872;--link:#1d4872;--gold:#bc8724;--gold-hi:#966712;--great-bg:#15314f;--glow:rgba(29,72,114,.14)}
.w-old-armis.c-athregal{--bg:#ebeef0;--panel:#f7f9fa;--accent:#294f69;--link:#294f69;--gold:#9c7036;--gold-hi:#7a5422;--great-bg:#193142;--glow:rgba(41,79,105,.14)}
.w-old-armis.c-steppes{--bg:#f2ebd9;--panel:#fbf7ec;--accent:#245c7a;--link:#245c7a;--gold:#b27626;--gold-hi:#8c5915;--great-bg:#183b4e;--glow:rgba(36,92,122,.13)}
.w-old-armis.c-ziramat{--bg:#f3e5db;--panel:#fcf4ee;--accent:#8c2d23;--link:#8c2d23;--gold:#b5742c;--gold-hi:#8f561a;--great-bg:#4d1b18;--glow:rgba(140,45,35,.14)}
body.w-old-armis{background-color:var(--bg);background-image:__MARBLE__,radial-gradient(1100px 600px at 85% -10%,var(--glow),transparent 60%);background-attachment:fixed}
.w-old-armis .top{background:color-mix(in srgb,var(--panel) 86%,transparent)}
.w-old-armis .chip.on,.w-old-armis .chip:hover{background:var(--accent);border-color:var(--accent);color:#fff}
.w-old-armis .top-name,.w-old-armis .divider h2,.w-old-armis .card h3,.w-old-armis .display{text-transform:uppercase;letter-spacing:.06em}
.w-old-armis .divider{flex-direction:column;align-items:center;text-align:center;gap:8px}
.w-old-armis .divider .line{display:none}
.w-old-armis .divider .orn{order:-1;width:120px;height:40px;color:var(--gold)}
.w-old-armis .divider::after{content:"";width:min(420px,70%);height:14px;background:__MEANDER__ repeat-x center;opacity:.8;margin-top:6px}
.meander{height:14px;background:__MEANDER__ repeat-x center;opacity:.85;margin:22px auto}
.oa-hero-img{height:clamp(320px,64svh,680px);position:relative;overflow:hidden}
.oa-hero-img img{width:100%;height:100%;object-fit:cover;--fp:50% 40%}
.oa-hero-img::after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,transparent 55%,var(--bg))}
.stele{position:relative;margin:calc(-1*clamp(110px,16vw,190px)) auto 0;max-width:1160px;text-align:center;background:var(--panel);padding:clamp(34px,5vw,64px) clamp(20px,5vw,64px) clamp(30px,4vw,50px);box-shadow:0 30px 60px -36px rgba(26,35,51,.55),inset 0 0 0 1px rgba(184,134,47,.55),inset 0 0 0 7px var(--panel),inset 0 0 0 8px rgba(184,134,47,.45)}
.stele .sun{position:absolute;width:86px;height:86px;left:50%;top:-43px;translate:-50% 0;color:var(--gold);background:var(--panel);border-radius:50%;padding:6px;box-shadow:inset 0 0 0 1px rgba(184,134,47,.5)}
.stele .micro{color:var(--accent);margin-top:12px}
.stele .display{font-size:clamp(2.1rem,1.1rem + 4.6vw,4.9rem);line-height:1.02;color:#14202f}
.roman{font-family:var(--display);letter-spacing:.42em;color:var(--gold);font-size:.85rem;margin:.9em 0 0}
.stele .hero-sub{margin:.5em auto 0;color:#2f3846}
.stele-text{text-align:left;color:var(--text-2)}
@media (min-width:860px){.stele-text{columns:2;column-gap:56px}.stele-text p{break-inside:avoid}}
.stele-text p:first-child{font-size:1.18em;color:var(--text)}
.oa-who{display:grid;gap:clamp(20px,4vw,48px);align-items:center;margin-top:clamp(50px,8vw,90px)}
@media (min-width:900px){.oa-who{grid-template-columns:300px 1fr 220px}}
.oa-who .medallion{max-width:300px}
.oa-who .medallion img{border:6px solid #fbf6ea;box-shadow:0 0 0 1px rgba(184,134,47,.6)}
.oa-who .medallion .rings{color:var(--gold)}
.oa-who h2{font-family:var(--display);font-size:clamp(1.5rem,1.2rem + 1.2vw,2.2rem);text-transform:uppercase;letter-spacing:.05em;margin-bottom:.5em}
.oa-who .micro{color:var(--accent)}
.oa-portrait{max-width:240px;margin-inline:auto;rotate:2deg}
@media (max-width:899px){.oa-portrait{display:none}}
.w-old-armis .card{background:var(--panel);box-shadow:inset 0 0 0 1px rgba(184,134,47,.45),0 22px 44px -34px rgba(26,35,51,.55)}
a.oa-link{text-decoration:none;color:inherit;transition:transform .25s ease,box-shadow .25s ease}
a.oa-link:hover{transform:translateY(-3px);box-shadow:inset 0 0 0 1px var(--accent),0 26px 48px -30px rgba(26,35,51,.62)}
a.oa-link .body{display:flex;flex-direction:column}
.card-cta{margin-top:auto;padding-top:14px;font-family:var(--sans);font-size:.68rem;font-weight:600;letter-spacing:.18em;text-transform:uppercase;color:var(--accent);display:inline-flex;align-items:center;gap:6px}
a.oa-link:hover .card-cta{text-decoration:underline;text-underline-offset:4px}
.w-old-armis .card .pic,.w-old-armis .god-pic,.w-old-armis .framed{position:relative;margin:12px 12px 0;padding:10px;background:linear-gradient(155deg,#efe3c6,#fbf6ea 48%,#e6d5b0);border:1px solid rgba(184,134,47,.78);box-shadow:inset 0 0 0 1px rgba(255,251,240,.9),inset 0 0 0 4px #fbf6ea,inset 0 0 0 5px rgba(184,134,47,.62),0 10px 22px -14px rgba(26,35,51,.45);transition:border-color .35s,box-shadow .35s}
.w-old-armis .card:hover .pic,.w-old-armis .god:hover .god-pic,.w-old-armis .framed:hover{border-color:#9a6a12;box-shadow:inset 0 0 0 1px rgba(255,251,240,.95),inset 0 0 0 4px #fbf6ea,inset 0 0 0 5px rgba(184,134,47,.88),0 14px 26px -14px rgba(26,35,51,.55)}
.w-old-armis .card .pic::before,.w-old-armis .god-pic::before,.w-old-armis .framed::before{content:"";position:absolute;inset:3px;background:__OA_CORNERS__;pointer-events:none;z-index:2}
.w-old-armis .card .pic::after,.w-old-armis .god-pic::after,.w-old-armis .framed::after{content:"";position:absolute;inset:-4px 0;background:__OA_FINIALS__;pointer-events:none;z-index:3}
.w-old-armis .card .pic .pic-in,.w-old-armis .god-pic .pic-in,.w-old-armis .framed .pic-in{box-shadow:inset 0 0 0 1px rgba(138,94,20,.5)}
.w-old-armis .card .pic .pic-in::after,.w-old-armis .god-pic .pic-in::after,.w-old-armis .framed .pic-in::after{inset:5px;border:1px solid rgba(244,210,136,.42);box-shadow:inset 0 0 20px rgba(20,28,42,.26)}
.w-old-armis .framed{margin:0}
.w-old-armis .oa-portrait.framed{margin-inline:auto}
.w-old-armis .card .sub{color:var(--accent)}
.w-old-armis .card h3{font-size:1.1rem}
.w-old-armis .oa-person .pic{aspect-ratio:1}
.w-old-armis .oa-person .pic img{--fp:50% 25%}
.w-old-armis .atlas{box-shadow:inset 0 0 0 1px rgba(184,134,47,.5),0 30px 60px -40px rgba(26,35,51,.6);padding:10px;background:#fbf6ea}
.w-old-armis .atlas img{border-radius:2px}
.w-old-armis .atlas figcaption{left:10px;right:10px;bottom:10px}
.band{background:#0f3e47 linear-gradient(180deg,rgba(0,0,0,.12),transparent 30%,transparent 70%,rgba(0,0,0,.18));color:#f3ead2;margin-top:clamp(60px,9vw,110px);--text:#f3ead2;--text-2:#d8d6c4;--dim:#a9c1bd;--gold:#d4a24c;--gold-hi:#f0c46a;--line:rgba(212,162,76,.45)}
.band::before,.band::after{content:"";display:block;height:14px;background:__MEANDER__ repeat-x center;filter:brightness(1.6)}
.band>.wrap{padding:1px 0 clamp(60px,8vw,96px)}
.band .divider::after{filter:brightness(1.4)}
.band .divider .orn{color:var(--gold-hi)}
.weave-grid{display:grid;gap:clamp(24px,4vw,52px);align-items:start}
@media (min-width:960px){.weave-grid{grid-template-columns:.95fr 1.05fr}}
.w-old-armis .band .weave-fig,.w-old-armis .god.great .god-pic{background:linear-gradient(155deg,#175560,#0b3139 52%,#113f49);border-color:rgba(240,196,106,.75);box-shadow:inset 0 0 0 1px rgba(255,232,180,.2),inset 0 0 0 4px #0c353d,inset 0 0 0 5px rgba(212,162,76,.58),0 14px 28px -16px rgba(0,0,0,.6)}
.w-old-armis .band .weave-fig::before,.w-old-armis .god.great .god-pic::before{background:__OA_CORNERS_DK__}
.w-old-armis .band .weave-fig::after,.w-old-armis .god.great .god-pic::after{background:__OA_FINIALS_DK__}
.weave-fig img{width:100%;aspect-ratio:4/3;object-fit:cover}
.weave-items{display:grid;gap:18px 28px;grid-template-columns:repeat(auto-fit,minmax(min(100%,240px),1fr));margin-top:26px}
.weave-item h3{font-family:var(--display);text-transform:uppercase;letter-spacing:.06em;font-size:1rem;color:var(--gold-hi);margin-bottom:.4em}
.weave-item p{color:var(--text-2);font-size:.97em}
.gods-intro{display:grid;gap:clamp(20px,3vw,40px);align-items:center;margin-bottom:var(--gap)}
@media (min-width:860px){.gods-intro{grid-template-columns:1fr 1.2fr}}
.gods-intro img{aspect-ratio:16/10;object-fit:cover;width:100%}
.three{display:grid;gap:var(--gap);grid-template-columns:repeat(auto-fit,minmax(min(100%,250px),1fr))}
.three.solo{max-width:440px;margin-inline:auto}
.three.pair{max-width:860px;margin-inline:auto}
.god{position:relative;background:var(--panel);padding:16px 16px 20px;box-shadow:inset 0 0 0 1px rgba(184,134,47,.45)}
.god h3{font-family:var(--display);text-transform:uppercase;letter-spacing:.08em;font-size:1.05rem;margin-bottom:.35em}
.god p{font-size:.95em;color:var(--text-2)}
.god .micro{margin:.6em 0 0;color:var(--accent)}
.god.great{text-align:center;padding:22px 20px 28px;background:var(--great-bg);color:#f3ead2;box-shadow:inset 0 0 0 1px rgba(212,162,76,.65),inset 0 0 0 6px var(--great-bg),inset 0 0 0 7px rgba(212,162,76,.35)}
.god.great h3{font-size:1.6rem;color:#f0c46a}
.god.great p{color:#d8d6c4}
.god.great .micro{color:#d0c4a8;margin:12px 0 6px}
.cult-nav{display:flex;flex-wrap:wrap;justify-content:center;gap:8px;margin:clamp(28px,4vw,44px) 0 0}
.cult-nav a{font-family:var(--sans);font-size:.68rem;font-weight:600;letter-spacing:.15em;text-transform:uppercase;text-decoration:none;color:var(--accent);border:1px solid var(--line);padding:9px 14px 8px;background:var(--panel);transition:background .18s,color .18s,border-color .18s}
.cult-nav a:hover,.cult-nav a.on{background:var(--accent);border-color:var(--accent);color:#fff}
.pillars{display:grid;gap:var(--gap);grid-template-columns:repeat(auto-fit,minmax(min(100%,240px),1fr));margin-top:clamp(28px,4vw,42px)}
.pillar{background:var(--panel);padding:20px 22px;border-top:2px solid var(--accent);box-shadow:inset 0 0 0 1px rgba(184,134,47,.38)}
.pillar h3{font-family:var(--display);text-transform:uppercase;letter-spacing:.06em;font-size:1rem;color:var(--accent);margin-bottom:.45em}
.pillar p{font-size:.96em;color:var(--text-2)}
.cult-lead{margin:0 auto clamp(20px,3vw,30px);text-align:center;max-width:68ch}
.cult-extra{display:grid;gap:clamp(22px,4vw,48px);align-items:center}
@media (min-width:860px){.cult-extra{grid-template-columns:1fr 1.15fr}}
.cult-extra-text h3{font-family:var(--display);text-transform:uppercase;letter-spacing:.06em;font-size:clamp(1.35rem,1.1rem + .9vw,1.9rem);margin-bottom:.5em;color:var(--accent)}
.cult-extra-text p{color:var(--text-2)}
.ten{display:grid;gap:12px;grid-template-columns:repeat(auto-fill,minmax(min(100%,210px),1fr));margin-top:var(--gap)}
.subhead{font-family:var(--display);text-transform:uppercase;letter-spacing:.06em;font-size:clamp(1.15rem,1rem + .5vw,1.4rem);text-align:center;margin:clamp(40px,6vw,64px) 0 18px}
.rites{display:grid;gap:var(--gap);grid-template-columns:repeat(auto-fit,minmax(min(100%,240px),1fr))}
.rite{border-top:2px solid var(--gold);padding-top:14px}
.rite h3{font-family:var(--display);font-size:1rem;text-transform:uppercase;letter-spacing:.06em;margin-bottom:.4em;color:var(--accent)}
.rite p{font-size:.95em;color:var(--text-2)}
.hooks{list-style:none;margin:0;padding:0;display:grid;gap:var(--gap);grid-template-columns:repeat(auto-fill,minmax(min(100%,330px),1fr))}
.hook{display:grid;grid-template-columns:118px 1fr;background:#fbf6ea;box-shadow:inset 0 0 0 1px rgba(184,134,47,.45);overflow:hidden}
.hook .pic{position:relative}.hook .pic img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.hook .body{padding:16px 18px 18px}
.hook-n{font-family:var(--display);color:var(--gold);font-size:.85rem;letter-spacing:.2em}
.hook h3{font-family:var(--display);text-transform:uppercase;letter-spacing:.05em;font-size:1rem;margin:.2em 0 .4em}
.hook p{font-size:.95em;color:var(--text-2)}
.frieze{list-style:none;margin:0;padding:0;position:relative}
.frieze::before{content:"";position:absolute;left:calc(clamp(96px,16vw,150px) + 14px);top:6px;bottom:6px;width:2px;background:linear-gradient(var(--gold),rgba(184,134,47,.2))}
.frieze li{display:grid;grid-template-columns:clamp(96px,16vw,150px) 1fr;gap:0 36px;padding:10px 0}
.frieze .when{font-family:var(--display);text-align:right;color:var(--accent);font-size:.92rem;letter-spacing:.04em;padding-top:2px}
.frieze h3{font-family:var(--display);text-transform:uppercase;letter-spacing:.05em;font-size:1rem;margin-bottom:.25em;position:relative}
.frieze h3::before{content:"";position:absolute;left:-27px;top:5px;width:9px;height:9px;rotate:45deg;background:var(--gold)}
.frieze p{font-size:.96em;color:var(--text-2);max-width:66ch}
.frieze li:last-child h3::before{background:var(--accent);box-shadow:0 0 0 4px rgba(30,110,116,.2)}
.w-old-armis .closing{color:var(--accent)}
.w-old-armis .foot{border-top:0;background:__MEANDER__ repeat-x top;padding-top:46px}
.w-old-armis .btn,.w-old-armis .pill.solid{background:var(--accent);border-color:var(--accent)}

/* ══════════════ THE SHATTERED CROWN: night sky, candle paper, burgundy ══════════════ */
.w-shattered-crown{--display:"IM Fell English SC","Cinzel",Georgia,serif;--serif:"EB Garamond",Georgia,serif;--bg:#0a1120;--bg-2:#101b31;--panel:#122039;--text:#ece0c2;--text-2:#d4c9ad;--dim:#a9a58f;--gold:#bc8133;--gold-hi:#e0a85a;--line:rgba(188,129,51,.42);--link:#e0a85a;--paper:#dcc99d;--paper-ink:#2a1d14;--accent:#6e2531;--r:4px}
body.w-shattered-crown{background-color:#0a1120;background-image:__STARS__,radial-gradient(1200px 700px at 10% -5%,rgba(24,41,74,.9),transparent 60%),radial-gradient(900px 600px at 100% 40%,rgba(110,37,49,.28),transparent 60%);background-size:420px 420px,auto,auto;background-attachment:fixed}
body.w-shattered-crown{font-weight:400}
.w-shattered-crown .display,.w-shattered-crown h2,.w-shattered-crown h3,.w-shattered-crown h4{font-weight:400}
.sc-hero{position:relative;padding-top:clamp(18px,3vw,34px)}
.shards{position:relative;aspect-ratio:16/8;min-height:340px;max-height:72svh;width:100%}
.shard{position:absolute;inset:0;overflow:hidden;filter:drop-shadow(0 0 1px rgba(224,168,90,.75)) drop-shadow(0 18px 30px rgba(0,0,0,.55))}
.shard img{width:100%;height:100%;object-fit:cover}
.shard.s1{clip-path:polygon(0 0,47% 0,39% 52%,0 66%);translate:-8px -6px;rotate:-.5deg}
.shard.s2{clip-path:polygon(47.6% 0,100% 0,100% 46%,61% 60%,39.6% 52.6%);translate:9px -9px;rotate:.45deg}
.shard.s3{clip-path:polygon(0 67%,39.2% 53.4%,61.2% 60.8%,100% 46.8%,100% 100%,0 100%);translate:0 7px}
@media (max-width:640px){.shards{aspect-ratio:4/5;min-height:0}.shard.s1{translate:-4px -3px}.shard.s2{translate:4px -5px}.shard.s3{translate:0 3px}}
.sc-cap{position:relative;max-width:760px;margin:calc(-1*clamp(70px,12vw,150px)) auto 0;text-align:center;background:#dcc99d;background-image:__GRAIN__;color:#2a1d14;padding:clamp(28px,4vw,48px) clamp(20px,4vw,48px) clamp(24px,3vw,36px);box-shadow:inset 0 0 0 1px rgba(90,60,20,.35),inset 0 0 70px rgba(110,70,25,.5),0 30px 60px -30px #000}
.sc-cap .crown{width:110px;height:64px;color:#6e2531;margin-bottom:6px}
.sc-cap .micro{color:#6e2531}
.sc-cap .display{color:#3b1219;font-size:clamp(2.5rem,1.3rem + 5vw,5.4rem)}
.sc-cap .hero-sub{margin:.5em auto 0;color:#3a2a1c}
.parchment{background:#dcc99d;background-image:__GRAIN__;color:#2a1d14;padding:clamp(24px,4vw,46px);box-shadow:inset 0 0 0 1px rgba(90,60,20,.35),inset 0 0 70px rgba(110,70,25,.45),0 24px 50px -30px #000;border-radius:3px}
.parchment strong{color:#5a1a24}
.dropcap>p:first-child::first-letter{float:left;font-family:"IM Fell English SC",serif;font-size:4.1em;line-height:.82;color:#6e2531;padding:.06em .1em 0 0}
.sc-premise{display:grid;gap:clamp(24px,4vw,48px);align-items:center;margin-top:clamp(50px,8vw,90px)}
@media (min-width:900px){.sc-premise{grid-template-columns:1.5fr 1fr}}
.sc-premise .parchment{font-size:1.06em}
.start{font-style:italic;font-size:1.15em;border-top:1px solid rgba(90,60,20,.35);padding-top:14px;margin-top:18px}
.w-shattered-crown .medallion img{border:5px solid #dcc99d;box-shadow:0 0 0 1px rgba(224,168,90,.6),0 20px 50px -20px #000}
.w-shattered-crown .divider{flex-direction:column;align-items:center;text-align:center;gap:6px}
.w-shattered-crown .divider .orn{order:-1;width:96px;height:54px;color:var(--gold-hi)}
.w-shattered-crown .divider .line{order:3;flex:none;width:min(320px,60%);height:1px;background:linear-gradient(90deg,transparent,var(--gold),transparent);margin-top:8px}
.w-shattered-crown .divider h2{font-size:clamp(1.9rem,1.3rem + 2.4vw,3.2rem)}
.w-shattered-crown .card{background:transparent;border-radius:0;overflow:visible}
.w-shattered-crown .card .pic,.w-shattered-crown .framed{position:relative;aspect-ratio:1/1;padding:11px;background:linear-gradient(145deg,#1c3056,#0d172b 52%,#172848);border:1px solid rgba(224,168,90,.72);box-shadow:inset 0 0 0 1px rgba(255,224,160,.2),inset 0 0 0 4px #0b1324,inset 0 0 0 5px rgba(188,129,51,.58),0 20px 36px -18px rgba(0,0,0,.85);transition:border-color .35s,box-shadow .35s}
.w-shattered-crown .card:hover .pic,.w-shattered-crown .framed:hover{border-color:#f0be74;box-shadow:inset 0 0 0 1px rgba(255,224,160,.32),inset 0 0 0 4px #0b1324,inset 0 0 0 5px rgba(224,168,90,.82),0 24px 40px -16px rgba(0,0,0,.92)}
.w-shattered-crown .card .pic::before,.w-shattered-crown .framed::before{content:"";position:absolute;inset:3px;background:__SC_CORNERS__;pointer-events:none;z-index:2}
.w-shattered-crown .card .pic::after,.w-shattered-crown .framed::after{content:"";position:absolute;inset:-5px 0;background:__SC_FINIALS__;pointer-events:none;z-index:3}
.w-shattered-crown .card .pic .pic-in,.w-shattered-crown .framed .pic-in{box-shadow:inset 0 0 0 1px rgba(224,168,90,.42)}
.w-shattered-crown .card .pic .pic-in img,.w-shattered-crown .framed .pic-in img{filter:sepia(.12)}
.w-shattered-crown .card .pic .pic-in::after,.w-shattered-crown .framed .pic-in::after{inset:5px;border:1px solid rgba(224,168,90,.36);box-shadow:inset 0 0 24px rgba(6,10,20,.42)}
.w-shattered-crown .card .body{padding:18px 6px 0;text-align:center}
.w-shattered-crown .card h3{font-size:1.45rem}
.w-shattered-crown .card .sub{font-family:"IM Fell English",serif;font-style:italic;letter-spacing:0;text-transform:none;font-size:1rem;color:var(--gold-hi)}
.w-shattered-crown .card p{text-align:left}
.w-shattered-crown .realm,.w-shattered-crown .frontier{--min:250px;gap:clamp(26px,4vw,44px) var(--gap)}
.legend{display:grid;gap:clamp(24px,4vw,48px);align-items:center}
@media (min-width:900px){.legend{grid-template-columns:1fr 1.25fr}}
.w-shattered-crown .legend-fig{aspect-ratio:auto;rotate:-1.1deg}
.legend .parchment{font-size:1.08em}
.annals-band{position:relative;isolation:isolate;margin-top:clamp(56px,9vw,110px);padding:1px 0 clamp(60px,8vw,100px)}
.annals-bg{position:absolute;inset:0;z-index:-1;overflow:hidden}
.annals-bg img{width:100%;height:100%;object-fit:cover;opacity:.22;filter:grayscale(.4) sepia(.3)}
.annals-bg::after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,#0a1120,rgba(10,17,32,.6) 25%,rgba(10,17,32,.7) 75%,#0a1120)}
.annals{list-style:none;margin:0 auto;padding:0;max-width:980px;display:grid;gap:16px}
@media (min-width:900px){.annals{grid-template-columns:1fr 1fr;gap:18px 40px}}
.annals li{display:grid;grid-template-columns:56px 1fr;gap:16px;align-items:start;padding:18px 0;border-top:1px solid var(--line)}
.annals .num{font-family:"IM Fell English SC",serif;font-size:1.5rem;color:var(--gold-hi);text-align:center;line-height:1;padding-top:4px}
.annals h3{font-size:1.4rem;margin-bottom:.25em;color:#f1e3c3}
.annals p{color:var(--text-2);font-size:.98em}
.annals strong{color:var(--text)}
.faiths{display:grid;gap:var(--gap);grid-template-columns:repeat(auto-fit,minmax(min(100%,240px),1fr))}
.faith{text-align:center;padding:26px 22px;border:1px solid var(--line);background:rgba(18,32,57,.6)}
.faith .tree{width:46px;height:46px;color:var(--gold-hi);margin-bottom:10px}
.faith h3{font-size:1.4rem;margin-bottom:.35em}
.faith p{color:var(--text-2);font-size:.97em}
.board{display:grid;gap:clamp(22px,3vw,34px);grid-template-columns:repeat(auto-fill,minmax(min(100%,250px),1fr));padding:clamp(26px,4vw,44px);background:#2a1d14 linear-gradient(90deg,rgba(0,0,0,.22) 1px,transparent 1px) 0 0/90px 100%,linear-gradient(#3a2818,#2a1d14);border:8px solid #1c130c;box-shadow:inset 0 0 50px rgba(0,0,0,.6)}
.notice{position:relative;background:#e8dcbf;background-image:__GRAIN__;color:#2a1d14;padding:26px 20px 20px;rotate:var(--rot,0deg);box-shadow:0 14px 24px -12px rgba(0,0,0,.7)}
.js .notice.reveal.in{transform:none}
.notice .pin{position:absolute;top:9px;left:50%;width:12px;height:12px;border-radius:50%;translate:-50% 0;background:radial-gradient(circle at 35% 35%,#c96b6b,#6e2531);box-shadow:0 2px 3px rgba(0,0,0,.5)}
.notice .micro{color:#6e2531;text-align:center;margin-top:6px}
.notice h3{font-size:1.45rem;text-align:center;margin-bottom:.2em}
.notice .by{font-style:italic;text-align:center;font-size:.9em;opacity:.8;border-bottom:1px solid rgba(90,60,20,.3);padding-bottom:10px}
.w-shattered-crown .closing{color:var(--gold-hi)}
.w-shattered-crown .btn,.w-shattered-crown .pill.solid{background:var(--accent);border-color:var(--accent)}
.w-shattered-crown .foot{border-top-color:rgba(188,129,51,.3)}
.w-old-armis .god-pic{margin:0 0 16px;aspect-ratio:4/5}.w-old-armis .god.great .god-pic{margin:0 0 18px}.god-pic img{width:100%;height:100%;object-fit:cover}
.w-old-armis .ten .god-pic{margin:0 0 14px;aspect-ratio:1}
.w-old-armis.c-athregal .god-pic,.w-old-armis.c-athregal .ten .god-pic{aspect-ratio:3/4}
.faction-nav{display:flex;flex-wrap:wrap;justify-content:center;gap:8px;margin:clamp(26px,4vw,40px) 0 0}
.faction-nav a{font-family:var(--sans);font-size:.68rem;font-weight:600;letter-spacing:.15em;text-transform:uppercase;text-decoration:none;color:var(--accent);border:1px solid var(--line);padding:9px 14px 8px;background:#fbf6ea}
.faction-nav a:hover{background:var(--accent);color:#fff}
.faction{margin-top:clamp(50px,8vw,90px);scroll-margin-top:110px}
.faction-head{text-align:center;max-width:780px;margin:0 auto clamp(22px,3vw,34px)}
.faction-head .micro{color:var(--accent)}
.faction-head h3{font-family:var(--display);text-transform:uppercase;letter-spacing:.07em;font-size:clamp(1.5rem,1.15rem + 1.5vw,2.3rem);margin-bottom:.4em}
.faction-head h3::after{content:"";display:block;width:min(260px,60%);height:14px;margin:12px auto 0;background:__MEANDER__ repeat-x center;opacity:.75}
.faction-head p:last-child{color:var(--text-2)}
.realm-head{display:grid;gap:2px 18px;margin:clamp(34px,5vw,54px) 0 18px;padding-top:18px;border-top:1px solid var(--line)}
@media (min-width:860px){.realm-head{grid-template-columns:240px 1fr;align-items:baseline}.realm-head .micro{grid-column:1;grid-row:2}.realm-head .realm-intro{grid-column:2;grid-row:1/3}}
.realm-head h4{font-family:var(--display);text-transform:uppercase;letter-spacing:.08em;font-size:1.45rem;color:var(--accent)}
.realm-head .micro{color:var(--gold-hi);margin:0}
.realm-intro{color:var(--text-2);margin:0}

/* galleries: three across on wide screens */
.g3{grid-template-columns:1fr}
@media (min-width:620px){.g3{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media (min-width:980px){.g3{grid-template-columns:repeat(3,minmax(0,1fr))}}
"""


def write_css():
    css = (CSS.replace("__GRAIN__", GRAIN).replace("__MARBLE__", MARBLE)
           .replace("__MEANDER__", MEANDER).replace("__STARS__", STARS)
           .replace("__OA_CORNERS__", OA_CORNERS).replace("__OA_CORNERS_DK__", OA_CORNERS_DK)
           .replace("__OA_FINIALS__", OA_FINIALS).replace("__OA_FINIALS_DK__", OA_FINIALS_DK)
           .replace("__SC_CORNERS__", SC_CORNERS).replace("__SC_FINIALS__", SC_FINIALS)
           .replace("__BV_CORNERS__", BV_CORNERS).replace("__BV_FINIALS__", BV_FINIALS))
    (HERE / "site.css").write_text(css, encoding="utf-8")


def main():
    load_focus()
    importlib.reload(BV)
    importlib.reload(OA)
    importlib.reload(OC)
    importlib.reload(SC)
    print("Resizing art...")
    build_images()
    write_css()
    pages = {
        "index.html": page_home(),
        "old-armis.html": page_old_armis(),
        "shattered-crown.html": page_shattered_crown(),
        "brightvale.html": page_brightvale(),
    }
    for ci, c in enumerate(OC.CULTURES):
        pages[c["slug"]] = page_culture(ci, c)
    for name, content in pages.items():
        (ROOT / name).write_text(content, encoding="utf-8")
        print(f"  wrote {name} ({len(content.encode()) // 1024} KB)")
    print("Done.")


if __name__ == "__main__":
    main()
