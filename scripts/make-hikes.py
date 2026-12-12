#!/usr/bin/env python3
"""Build the trail pages and the two hike hubs (Québec, Canada) in English, French and Spanish.

The places, routes and photo credits live in scripts/hikes/common.py, the text in
scripts/hikes/{en,fr,es}.py. This script writes the hubs and every new trail page, refreshes the
"Other outings" cards of the trail pages written by hand before it (Mont Albert, Acropole des Draveurs,
Sentier de la Statue), and keeps sitemap.xml and llms.txt up to date. The maps, profiles and photos
come from scripts/make-hike-assets.py. Run from anywhere:

    python3 scripts/make-hikes.py
"""
import html
import importlib
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent / "hikes"))
from common import AREAS, HIKES, REGIONS, TODAY  # noqa: E402
import footer as site_footer  # noqa: E402
import modified  # noqa: E402

SITE = "https://arpente.app"
# The official page behind each trail's figures (park operator), with a label per language.
SOURCES = json.loads((Path(__file__).parent / "hikes" / "sources.json").read_text())
LANGS = ["en", "fr", "es"]
LOCALE = {"en": "en_CA", "fr": "fr_CA", "es": "es_ES"}
LANG_NAME = {"en": "English", "fr": "Français", "es": "Español"}

ORGANIZATION = {
    "@type": "Organization", "@id": f"{SITE}/#organization", "name": "Wibeset", "url": "https://wibeset.ca",
    "logo": {"@type": "ImageObject", "url": f"{SITE}/assets/icon.png", "width": 512, "height": 512},
    "email": "hello@wibeset.ca", "address": {"@type": "PostalAddress", "addressCountry": "CA"},
    "contactPoint": {"@type": "ContactPoint", "contactType": "customer support", "email": "hello@wibeset.ca", "availableLanguage": ["en", "fr"]},
}
WEBSITE = {"@type": "WebSite", "@id": f"{SITE}/#website", "url": f"{SITE}/", "name": "Arpente",
           "inLanguage": ["en", "fr", "es"], "publisher": {"@id": f"{SITE}/#organization"}}

e = html.escape


def hub_path(lang, region):
    slug = REGIONS[region]["slugs"][lang]
    return slug + "/" if lang == "en" else f"{lang}/{slug}/"


def hike_path(lang, hid):
    h = HIKES[hid]
    return hub_path(lang, h["region"]) + h["slug"] + "/"


def ld_json(graph):
    return json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False).replace("</", "<\\/")


def head(lang, here, title, description, image, ld, alternates):
    up = "../" * here.count("/")
    rel = lambda p: up + p
    url = f"{SITE}/{here}"
    alt = "\n".join(f'  <link rel="alternate" hreflang="{l}" href="{SITE}/{alternates[l]}">' for l in LANGS)
    alt += f'\n  <link rel="alternate" hreflang="x-default" href="{SITE}/{alternates["en"]}">'
    og_alt = "\n".join(f'  <meta property="og:locale:alternate" content="{LOCALE[l]}">' for l in LANGS if l != lang)
    return f"""<!doctype html>
<html lang="{lang}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{e(title)}</title>
  <meta name="description" content="{e(description)}">
  <link rel="canonical" href="{url}">
{alt}
  <meta name="color-scheme" content="dark">
  <meta name="theme-color" content="#0a0a0b">
  <meta name="apple-itunes-app" content="app-id=6831821909">
  <link rel="icon" href="{rel('favicon.ico')}" sizes="any">
  <link rel="icon" type="image/png" sizes="32x32" href="{rel('assets/favicon-32x32.png')}">
  <link rel="icon" type="image/png" sizes="16x16" href="{rel('assets/favicon-16x16.png')}">
  <link rel="apple-touch-icon" sizes="180x180" href="{rel('assets/apple-touch-icon.png')}">
  <link rel="manifest" href="{rel('site.webmanifest')}">
  <link rel="preload" href="{rel('assets/fonts/headland-one-latin.woff2')}" as="font" type="font/woff2" crossorigin>
  <link rel="stylesheet" href="{rel('assets/style.min.css')}">
  <script type="application/ld+json">{ld_json(ld)}</script>
  <meta property="og:type" content="article">
  <meta property="og:site_name" content="Arpente">
  <meta property="og:title" content="{e(title)}">
  <meta property="og:description" content="{e(description)}">
  <meta property="og:url" content="{url}">
  <meta property="og:locale" content="{LOCALE[lang]}">
{og_alt}
  <meta property="og:image" content="{image}">
  <meta property="og:image:alt" content="{e(title)}">
  <meta name="twitter:card" content="summary_large_image">
</head>
"""


APPLE = ('<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M16.4 12.6c0-2.6 2.1-3.8 2.2-3.9-1.2-1.8-3.1-2-3.7-2-1.6-.2-3.1.9-3.9.9-.8 0-2-.9-3.4-.9-1.7 0-3.3 1-4.2 2.6-1.8 3.1-.5 7.7 1.3 10.2.9 1.2 1.9 2.6 3.2 2.6 1.3-.1 1.8-.8 3.3-.8 1.6 0 2 .8 3.4.8 1.4 0 2.3-1.3 3.1-2.5 1-1.4 1.4-2.8 1.4-2.9-.1 0-2.7-1-2.7-4.1ZM13.9 4.9c.7-.9 1.2-2.1 1.1-3.3-1 0-2.3.7-3 1.6-.7.8-1.3 2-1.1 3.2 1.1.1 2.3-.6 3-1.5Z"/></svg>')


def store_button(ui):
    return f'<a class="store" href="https://apps.apple.com/app/id6831821909">{APPLE}{e(ui["store"])}</a>'


def promo(ui, up, c):
    """The app's own "ad": beside the article on wide screens, after it on narrow ones."""
    return f'''    <aside class="promo" aria-labelledby="promo-title">
      <p class="promo-tag">{e(ui['promo_tag'])}</p>
      <h2 id="promo-title">{e(ui['keep_heading'])}</h2>
      <p>{e(ui['promo'])}</p>
      <p class="promo-free">{e(ui['promo_free'])}</p>
      <div class="promo-actions">{store_button(ui)}<a class="store promo-more" href="{up}{c.HOME}">{e(ui['discover'])}</a></div>
      <figure class="promo-shot"><div class="device"><img src="{up}assets/screens/{ui['promo_shot']}/home.webp" width="750" height="1630" alt="{e(ui['promo_alt'])}" loading="lazy" decoding="async"></div></figure>
    </aside>'''


def footer(lang, here, c, alternates, current=None):
    up = "../" * here.count("/")
    return site_footer.render(lang, up, alternates, current) + f"""
  <script src="{up}assets/main.js" defer></script>
</body>
</html>
"""


def photo_size(hid, i):
    ph = HIKES[hid]["photos"][i - 1]
    if "size" not in ph:
        import subprocess
        out = subprocess.run(["sips", "-g", "pixelWidth", "-g", "pixelHeight", str(ROOT / f"assets/hikes/{hid}/photo-{i}.webp")],
                             capture_output=True, text=True, check=True).stdout.split()
        ph["size"] = (int(out[out.index("pixelWidth:") + 1]), int(out[out.index("pixelHeight:") + 1]))
    return ph["size"]


# Where each photo shows, for the browser to pick the narrowest copy that is sharp enough.
SIZES = {"card": "(max-width: 600px) calc(100vw - 48px), 260px",
         "hero": "(min-width: 900px) 794px, calc(100vw - 48px)",
         "gallery": "(max-width: 600px) calc(100vw - 48px), 390px"}


def srcset(up, hid, i, where):
    base = f"{up}assets/hikes/{hid}/photo-{i}"
    return (f'src="{base}.webp" srcset="{base}-480.webp 480w, {base}-800.webp 800w, {base}.webp 1200w" '
            f'sizes="{SIZES[where]}"')


def source_url(lang, hid):
    s = SOURCES[hid]
    return s.get(f"url_{lang}") or s["url"]


def source_line(lang, hid, ui):
    """The park's own page for the figures in the table, so a reader (or an answer engine) can check them."""
    s = SOURCES[hid]
    return (f'      <p class="source">{e(ui["source"])} <a href="{source_url(lang, hid)}" rel="noopener">'
            f'{e(s["label_" + lang])}</a></p>\n')


def card(lang, hid, up, c):
    h, t = HIKES[hid], c.HIKES[hid]
    w, hh = photo_size(hid, 1)
    return (f'        <li class="hike-card"><a href="{up}{hike_path(lang, hid)}"><img {srcset(up, hid, 1, "card")} '
            f'width="{w}" height="{hh}" alt="" loading="lazy" decoding="async"><span class="hike-name">{e(t["name"])}</span>'
            f'<span class="hike-facts">{e(t["card"])}</span></a></li>')


def others(hid):
    """Three more outings, from the same area first, then the same region; then one from the other region."""
    h = HIKES[hid]
    area = [k for k, o in HIKES.items() if o.get("area") == h.get("area") and k != hid]
    region = [k for k, o in HIKES.items() if o["region"] == h["region"] and k != hid and k not in area]
    other = [k for k, o in HIKES.items() if o["region"] != h["region"]]
    same = area + region
    i = list(HIKES).index(hid)
    picks = (same[i % len(same):] + same[:i % len(same)])[:3] if len(area) < 3 else area[:3]
    return picks + [other[i % len(other)]]


def other_cards(lang, hid, up, c):
    return "\n".join(card(lang, o, up, c) for o in others(hid))


def credit(ph, c):
    from urllib.parse import quote
    page = "https://commons.wikimedia.org/wiki/File:" + quote(ph["file"].replace(" ", "_"))
    lic = (f'<a href="{ph["license_url"]}" rel="license noopener">{e(ph["license"])}</a>' if ph.get("license_url")
           else e(ph["license"]))
    return f'{c.UI["photo"]}<a href="{page}" rel="noopener">{e(ph["author"])}</a>, {lic}'


LENGTHS = json.loads((Path(__file__).resolve().parent / "hikes" / "lengths.json").read_text())


def km(lang, hid):
    v = f"{LENGTHS[hid]:.1f}"
    return v if lang == "en" else v.replace(".", ",")


def hike_page(lang, hid, c):
    h, t, ui = HIKES[hid], c.HIKES[hid], c.UI
    t = dict(t, map=t["map"].format(km=km(lang, hid)))
    here = hike_path(lang, hid)
    up = "../" * here.count("/")
    url = f"{SITE}/{here}"
    alternates = {l: hike_path(l, hid) for l in LANGS}
    hub = hub_path(lang, h["region"])
    region_t = c.REGIONS[h["region"]]
    changed = modified.date(here, {"hike": h, "text": c.HIKES[hid], "km": km(lang, hid), "source": SOURCES[hid]})
    updated = ui["updated"].format(date=modified.label(lang, changed))
    title = site_footer.branded(t['title'])
    n = len(h["photos"])
    images = [f"{SITE}/assets/hikes/{hid}/photo-{i}.webp" for i in range(1, n + 1)]
    place = {"@type": "TouristAttraction", "@id": f"{url}#place", "name": t["name"], "description": t["description"],
             "image": images, "geo": {"@type": "GeoCoordinates", "latitude": h["geo"][0], "longitude": h["geo"][1]},
             "containedInPlace": {"@type": "Place", "name": h["park"]}, "isAccessibleForFree": h["free"],
             "publicAccess": True, "address": {"@type": "PostalAddress", "addressRegion": h["province"], "addressCountry": "CA"}}
    ld = [
        {"@type": "WebPage", "@id": url, "url": url, "name": title, "description": t["description"], "inLanguage": lang,
         "dateModified": changed, "isPartOf": {"@id": f"{SITE}/#website"}, "primaryImageOfPage": images[0],
         "about": {"@id": f"{url}#place"}, "datePublished": h["published"],
         "isBasedOn": source_url(lang, hid)},
        place,
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Arpente", "item": f"{SITE}/{c.HOME}"},
            {"@type": "ListItem", "position": 2, "name": region_t["crumb"], "item": f"{SITE}/{hub}"},
            {"@type": "ListItem", "position": 3, "name": t["name"], "item": url}]},
        WEBSITE, ORGANIZATION,
    ]
    for i in range(1, n + 1):
        photo_size(hid, i)
    p1 = h["photos"][0]
    kinds = {l["kind"] for l in h.get("labels", [])}
    legend = f'<span class="lg-start">{ui["lg_start"]}</span>'
    legend += f'<span class="lg-peak">{ui["lg_peak"]}</span>' if "peak" in kinds else ""
    legend += f'<span class="lg-view">{ui["lg_view"]}</span>' if "view" in kinds else ""
    facts = "\n".join(f"        <div><dt>{e(dt)}</dt><dd>{e(dd)}</dd></div>"
                      for dt, dd in zip(ui["facts"], t["facts"]))
    trail = "\n".join(f"      <p>{e(p)}</p>" for p in t["trail"])
    tips = "\n".join(f"        <li><strong>{e(s)}</strong> {e(x)}</li>" for s, x in t["tips"])
    gallery = "\n".join(
        f'        <figure><img {srcset(up, hid, i, "gallery")} width="{ph["size"][0]}" height="{ph["size"][1]}" '
        f'alt="{e(alt)}" loading="lazy" decoding="async"><figcaption>{credit(ph, c)}</figcaption></figure>'
        for i, ph, alt in zip(range(2, n + 1), h["photos"][1:], t["alts"][1:]))
    photos_section = (f"      <h2>{e(ui['photos'])}</h2>\n      <div class=\"gallery\">\n{gallery}\n      </div>\n\n"
                      if n > 1 else "")
    return head(lang, here, title, t["description"], images[0], ld, alternates) + f"""<body>
  <a class="skip" href="#main">{e(ui['skip'])}</a>
  <main id="main" class="with-promo">
    <article class="legal hike">
      <nav class="breadcrumb" aria-label="{e(ui['breadcrumb'])}">
        <ol>
          <li><a href="{up}{c.HOME}"><img src="{up}assets/icon.svg" width="20" height="20" alt="">Arpente</a></li>
          <li><a href="{up}{hub}">{e(region_t['crumb'])}</a></li>
          <li aria-current="page">{e(t['name'])}</li>
        </ol>
      </nav>
      <h1>{e(t['h1'])}</h1>
      <p class="updated">{e(updated)}</p>

      <p class="lede">{e(t['lede'])}</p>
{site_footer.get_app(lang)}
      <figure class="hero-photo"><img {srcset(up, hid, 1, "hero")} width="{p1['size'][0]}" height="{p1['size'][1]}" alt="{e(t['alts'][0])}" fetchpriority="high" decoding="async"><figcaption>{credit(p1, c)}</figcaption></figure>

      <dl class="facts">
{facts}
      </dl>
{source_line(lang, hid, ui)}
      <h2>{e(ui['map'])}</h2>
      <figure class="map"><img src="{up}assets/hikes/{hid}/map.svg" width="1200" height="800" alt="{e(t['map'])}" loading="lazy" decoding="async"><figcaption><span class="legend">{legend}</span> {e(t['map'])}</figcaption></figure>

      <h2>{e(ui['profile'])}</h2>
      <figure class="map"><img src="{up}assets/hikes/{hid}/profile.svg" width="1200" height="300" alt="{e(ui['profile'])}" loading="lazy" decoding="async"><figcaption>{e(ui['profile_caption'])}</figcaption></figure>

      <h2>{e(ui['trail'])}</h2>
{trail}

      <h2>{e(ui['tips'])}</h2>
      <ul>
{tips}
      </ul>

{photos_section}      <h2>{e(ui['others'])}</h2>
      <ul class="hike-cards">
{other_cards(lang, hid, up, c)}
      </ul>
      <p><a href="{up}{hub}">{e(region_t['all'])}</a></p>

      <p class="note">{e(ui['note'])}</p>
    </article>
{promo(ui, up, c)}
  </main>

""" + footer(lang, here, c, alternates)


def hub_page(lang, region, c):
    ui, rt = c.UI, c.REGIONS[region]
    here = hub_path(lang, region)
    up = "../" * here.count("/")
    url = f"{SITE}/{here}"
    alternates = {l: hub_path(l, region) for l in LANGS}
    title = site_footer.branded(rt['title'])
    listed = [k for a in AREAS[region] for k, h in HIKES.items() if h["region"] == region and h["area"] == a]
    changed = modified.date(here, {"region": rt, "hikes": [[k, c.HIKES[k]["name"], c.HIKES[k]["hub_h2"],
                                                           c.HIKES[k]["hub_p"]] for k in listed]})
    updated = ui["updated"].format(date=modified.label(lang, changed))
    ld = [
        {"@type": "WebPage", "@id": url, "url": url, "name": title, "description": rt["description"], "inLanguage": lang,
         "dateModified": changed, "isPartOf": {"@id": f"{SITE}/#website"}, "about": {"@id": site_footer.app_id(lang)},
         "datePublished": REGIONS[region]["published"], "mainEntity": {"@id": f"{url}#list"}},
        {"@type": "ItemList", "@id": f"{url}#list", "name": rt["title"],
         "itemListOrder": "https://schema.org/ItemListUnordered",
         "numberOfItems": len(listed),
         "itemListElement": [
             {"@type": "ListItem", "position": i + 1, "name": c.HIKES[k]["name"], "url": f"{SITE}/{hike_path(lang, k)}"}
             for i, k in enumerate(listed)]},
        site_footer.app_stub(lang),
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Arpente", "item": f"{SITE}/{c.HOME}"},
            {"@type": "ListItem", "position": 2, "name": rt["crumb"], "item": url}]},
        WEBSITE, ORGANIZATION,
    ]
    groups = []
    for area in AREAS[region]:
        ids = [k for k, h in HIKES.items() if h["region"] == region and h["area"] == area]
        if not ids:
            continue
        cards = "\n".join(card(lang, k, up, c) for k in ids)
        texts = "\n".join(f"      <h3>{e(c.HIKES[k]['hub_h2'])}</h3>\n      <p>{e(c.HIKES[k]['hub_p'])}</p>" for k in ids)
        groups.append(f'      <h2 id="{area}">{e(c.AREA_NAMES[area])}</h2>\n      <ul class="hike-cards">\n{cards}\n      </ul>\n{texts}')
    sections = "\n\n".join(groups)
    toc = " · ".join(f'<a href="#{a}">{e(c.AREA_NAMES[a])}</a>' for a in AREAS[region]
                     if any(h["region"] == region and h["area"] == a for h in HIKES.values()))
    paras = "\n".join(f"      <p>{p.format(up=up)}</p>" for p in rt["keep"])
    guides = "\n".join(f'        <li><span class="name"><a href="{up}{p}">{e(name)}</a></span><p>{e(blurb)}</p></li>'
                       for p, name, blurb in c.GUIDES if p != here)
    return head(lang, here, title, rt["description"], f"{SITE}/assets/og-{lang}.png", ld, alternates) + f"""<body>
  <a class="skip" href="#main">{e(ui['skip'])}</a>
  <main id="main">
    <article class="legal">
      <nav class="breadcrumb" aria-label="{e(ui['breadcrumb'])}">
        <ol>
          <li><a href="{up}{c.HOME}"><img src="{up}assets/icon.svg" width="20" height="20" alt="">Arpente</a></li>
          <li aria-current="page">{e(rt['crumb'])}</li>
        </ol>
      </nav>
      <h1>{e(rt['h1'])}</h1>
      <p class="updated">{e(updated)}</p>

      <p class="lede">{rt['lede'].format(up=up)}</p>
{site_footer.get_app(lang)}
      <p class="areas">{toc}</p>

{sections}

      <p class="note">{e(rt['note'])}</p>

      <h2>{e(ui['keep_hub'])}</h2>
{paras}

      <h2>{e(ui['download_heading'])}</h2>
      <p>{ui['download'].format(up=up)}</p>

      <h2>{e(ui['more'])}</h2>
      <ul class="rows guides">
{guides}
      </ul>
    </article>
  </main>

""" + footer(lang, here, c, alternates, current=here)


def refresh_cards(lang, hid, c):
    """The hand-written pages keep their text; only their "Other outings" cards follow the list."""
    file = ROOT / hike_path(lang, hid) / "index.html"
    text = file.read_text()
    up = "../" * hike_path(lang, hid).count("/")
    new, n = re.subn(r'(<ul class="hike-cards">\n).*?(\n      </ul>)', lambda m: m.group(1) + other_cards(lang, hid, up, c) + m.group(2),
                     text, count=1, flags=re.S)
    assert n == 1, file
    file.write_text(typo(lang, new))


def update_sitemap():
    file = ROOT / "sitemap.xml"
    text = file.read_text()
    pages = [({l: hub_path(l, r) for l in LANGS}) for r in REGIONS] + [({l: hike_path(l, k) for l in LANGS}) for k in HIKES]
    ours = {f"{SITE}/{p[l]}" for p in pages for l in LANGS}
    blocks = re.findall(r"  <url>\n.*?  </url>\n", text, flags=re.S)
    first = None
    lastmods = {}
    for b in blocks:
        loc = re.search(r"<loc>(.*?)</loc>", b).group(1)
        if loc in ours:
            lastmods[loc] = re.search(r"<lastmod>(.*?)</lastmod>", b).group(1)
            first = text.index(b) if first is None else first
            text = text.replace(b, "", 1)
    new = ""
    for p in pages:
        links = "".join(f'    <xhtml:link rel="alternate" hreflang="{l}" href="{SITE}/{p[l]}"/>\n' for l in LANGS)
        links += f'    <xhtml:link rel="alternate" hreflang="x-default" href="{SITE}/{p["en"]}"/>\n'
        for l in LANGS:
            new += f"  <url>\n    <loc>{SITE}/{p[l]}</loc>\n    <lastmod>{modified.page_date(ROOT / p[l] / "index.html")}</lastmod>\n{links}  </url>\n"
    at = first if first is not None else text.index("</urlset>")
    file.write_text(text[:at] + new + text[at:])


def update_llms(contents):
    """In each language: the hubs just before the Montréal hub, the trails just after it."""
    file = ROOT / "llms.txt"
    lines = file.read_text().split("\n")
    for lang in LANGS:
        c = contents[lang]
        ours = {f"{SITE}/{hub_path(lang, r)}" for r in REGIONS} | {f"{SITE}/{hike_path(lang, k)}" for k in HIKES}
        lines = [ln for ln in lines if not any(f"]({u})" in ln for u in ours)]
        anchor = f"]({SITE}/{c.MONTREAL_HUB})"
        at = next(i for i, ln in enumerate(lines) if anchor in ln)
        lines[at:at] = [typo(lang, f"- [{c.REGIONS[r]['crumb']}]({SITE}/{hub_path(lang, r)}): {c.REGIONS[r]['description']}") for r in REGIONS]
        at = next(i for i, ln in enumerate(lines) if anchor in ln) + 1
        lines[at:at] = [typo(lang, f"- [{c.HIKES[k]['name']}]({SITE}/{hike_path(lang, k)}): {c.HIKES[k]['description']}") for k in HIKES]
    file.write_text("\n".join(lines))


def typo(lang, text):
    """French: a non-breaking space before : ; ? ! (the text is written with plain spaces)."""
    if lang != "fr":
        return text
    text = re.sub(r"(?<=\d) (?=\d{3}\b)", "\u00a0", text)  # 1 268 m
    return re.sub(r" ([:;?!])(?=[\s<\"])", "\u00a0\\1", text)


def main():
    contents = {l: importlib.import_module(l) for l in LANGS}
    for lang, c in contents.items():
        for region in REGIONS:
            out = ROOT / hub_path(lang, region) / "index.html"
            out.parent.mkdir(parents=True, exist_ok=True)
            out.write_text(typo(lang, hub_page(lang, region, c)))
            print("wrote", out.relative_to(ROOT))
        for hid, h in HIKES.items():
            if h.get("existing"):
                refresh_cards(lang, hid, c)
                print("cards", hike_path(lang, hid))
                continue
            out = ROOT / hike_path(lang, hid) / "index.html"
            out.parent.mkdir(parents=True, exist_ok=True)
            out.write_text(typo(lang, hike_page(lang, hid, c)))
            print("wrote", out.relative_to(ROOT))
    modified.save()
    update_sitemap()
    update_llms(contents)
    print("updated sitemap.xml and llms.txt")


if __name__ == "__main__":
    main()
