"""The site footer, the same on every page: the brand with its App Store button, three columns of
links (outings, comparisons, the app), then "Made with ♥ by Wibeset" and the language switcher.

Used by make-alternatives.py and make-hikes.py; the hand-written pages carry the same markup.
"""

from html import escape as e

STORE = "https://apps.apple.com/app/id6831821909"
APPLE = ('<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M16.4 12.6c0-2.6 2.1-3.8 2.2-3.9-1.2-1.8-3.1-2-3.7-2-1.6-.2-3.1.9-3.9.9-.8 0-2-.9-3.4-.9-1.7 0-3.3 1-4.2 2.6-1.8 3.1-.5 7.7 1.3 10.2.9 1.2 1.9 2.6 3.2 2.6 1.3-.1 1.8-.8 3.3-.8 1.6 0 2 .8 3.4.8 1.4 0 2.3-1.3 3.1-2.5 1-1.4 1.4-2.8 1.4-2.9-.1 0-2.7-1-2.7-4.1ZM13.9 4.9c.7-.9 1.2-2.1 1.1-3.3-1 0-2.3.7-3 1.6-.7.8-1.3 2-1.1 3.2 1.1.1 2.3-.6 3-1.5Z"/></svg>')
HEART = ('<svg class="heart" viewBox="0 0 24 22" role="img" aria-label="{love}"><path d="M12 21.6 10.3 20C4.2 14.5 0 10.8 0 6.3 0 2.7 2.8 0 6.3 0c2 0 4 .9 5.7 2.5C13.7.9 15.7 0 17.7 0 21.2 0 24 2.7 24 6.3c0 4.5-4.2 8.2-10.3 13.7Z"/></svg>')

LANGS = ["en", "fr", "es"]
LANG_NAME = {"en": "English", "fr": "Français", "es": "Español"}

TEXT = {
    "en": {
        "home": "",
        "label": "Footer",
        "tagline": "A journal of your walks and hikes for iPhone. Free, with no account, no ads and no subscription.",
        "store": "Download on the App Store",
        "made": "Made with {heart} by <a href=\"https://wibeset.ca\">Wibeset</a>. Developed in Canada.",
        "love": "love",
        "langs": "Language",
        "columns": [
            ("Outings", [("quebec-hikes/", "Hikes in Québec"), ("canada-hikes/", "Hikes in Canada"),
                         ("montreal-walks/", "Walks in Montréal")]),
            ("Compare", [("strava-alternative/", "Strava alternative"), ("alltrails-alternative/", "AllTrails alternative"),
                         ("komoot-alternative/", "Komoot alternative")]),
            ("The app", [("walking-journal/", "Walking journal"), ("gpx-export/", "GPX export"),
                         ("support/", "Support"), ("privacy/", "Privacy")]),
        ],
    },
    "fr": {
        "home": "fr/",
        "label": "Pied de page",
        "tagline": "Le journal de tes marches et randonnées pour iPhone. Gratuite, sans compte, sans pub et sans abonnement.",
        "store": "Télécharger sur l’App Store",
        "made": "Fait avec {heart} par <a href=\"https://wibeset.ca\">Wibeset</a>. Développé au Canada.",
        "love": "amour",
        "langs": "Langue",
        "columns": [
            ("Sorties", [("fr/randonnees-quebec/", "Randonnées au Québec"), ("fr/randonnees-canada/", "Randonnées au Canada"),
                         ("fr/marches-montreal/", "Marches à Montréal")]),
            ("Comparer", [("fr/alternative-strava/", "Alternative à Strava"), ("fr/alternative-alltrails/", "Alternative à AllTrails"),
                          ("fr/alternative-komoot/", "Alternative à Komoot")]),
            ("L’app", [("fr/journal-de-marche/", "Journal de marche"), ("fr/export-gpx/", "Export GPX"),
                       ("fr/assistance/", "Assistance"), ("fr/confidentialite/", "Confidentialité")]),
        ],
    },
    "es": {
        "home": "es/",
        "label": "Pie de página",
        "tagline": "El diario de tus caminatas y excursiones para iPhone. Gratis, sin cuenta, sin anuncios y sin suscripción.",
        "store": "Descárgala en el App Store",
        "made": "Hecho con {heart} por <a href=\"https://wibeset.ca\">Wibeset</a>. Desarrollado en Canadá.",
        "love": "amor",
        "langs": "Idioma",
        "columns": [
            ("Salidas", [("es/rutas-quebec/", "Rutas en Quebec"), ("es/rutas-canada/", "Rutas en Canadá"),
                         ("es/paseos-montreal/", "Paseos en Montreal")]),
            ("Comparar", [("es/alternativa-strava/", "Alternativa a Strava"), ("es/alternativa-alltrails/", "Alternativa a AllTrails"),
                          ("es/alternativa-komoot/", "Alternativa a Komoot")]),
            ("La app", [("es/diario-de-caminatas/", "Diario de caminatas"), ("es/exportar-gpx/", "Exportar en GPX"),
                        ("es/soporte/", "Soporte"), ("es/privacidad/", "Privacidad")]),
        ],
    },
}


def render(lang, up, alternates, current=None, indent="  "):
    """The footer of a page in `lang`.

    up: the relative path back to the site root ("", "../", ...).
    alternates: the page in each other language, as a path from the root.
    current: the page's own path from the root, marked in the links when it is one of them.
    """
    t = TEXT[lang]
    columns = []
    for title, links in t["columns"]:
        items = "\n".join(
            f'          <li><a href="{up}{p}"{" aria-current=\"page\"" if p == current else ""}>{e(label)}</a></li>'
            for p, label in links)
        columns.append(f'      <div>\n        <p class="foot-title">{e(title)}</p>\n        <ul>\n{items}\n        </ul>\n      </div>')
    langs = []
    for l in LANGS:
        if l == lang:
            langs.append(f'<span aria-current="true">{LANG_NAME[l]}</span>')
        else:
            langs.append(f'<a href="{up}{alternates[l]}" hreflang="{l}" lang="{l}">{LANG_NAME[l]}</a>')
    made = t["made"].format(heart=HEART.format(love=t["love"]))
    html = f'''<footer class="site-footer">
  <div class="foot-top">
    <div class="foot-brand">
      <a class="foot-logo" href="{up}{t["home"]}"><img src="{up}assets/icon.svg" width="36" height="36" alt="" loading="lazy" decoding="async">Arpente</a>
      <p>{e(t["tagline"])}</p>
      <a class="store" href="{STORE}">{APPLE}{e(t["store"])}</a>
    </div>
    <nav aria-label="{e(t["label"])}">
{chr(10).join(columns)}
    </nav>
  </div>
  <div class="foot-bottom">
    <p>{made}</p>
    <nav class="foot-lang" aria-label="{e(t["langs"])}">{"".join(langs)}</nav>
  </div>
</footer>'''
    return "\n".join(indent + line if line else line for line in html.split("\n"))


def branded(title):
    """Add the brand to a page title only when the result stays within 60 characters."""
    return title if len(title) + 10 > 60 else f"{title} — Arpente"


APP_STORE = "https://apps.apple.com/app/id6831821909"


def app_id(lang):
    """The JSON-LD @id of the app, one per language, defined in full on that language's home page."""
    return f"https://arpente.app/{'' if lang == 'en' else lang + '/'}#app"


def app_stub(lang):
    """A short MobileApplication node, so a page that is about the app defines what it points to."""
    return {"@type": "MobileApplication", "@id": app_id(lang), "name": "Arpente", "operatingSystem": "iOS",
            "applicationCategory": "LifestyleApplication", "installUrl": APP_STORE,
            "offers": {"@type": "Offer", "price": "0", "priceCurrency": "CAD"},
            "publisher": {"@id": "https://arpente.app/#organization"}}


def get_app(lang, indent="      "):
    """A compact App Store button just after a page's lede, so the app is one tap away on a phone."""
    return f'{indent}<p class="get-app"><a class="store" href="{STORE}">{APPLE}{e(TEXT[lang]["store"])}</a></p>\n'
