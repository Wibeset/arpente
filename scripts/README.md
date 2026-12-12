# Travailler sur le site d’Arpente

Du HTML statique, une feuille de style et un petit script, publiés par GitHub Pages. Le design est celui de
Reliure (`../reliure`) : fond encre `#0a0a0b`, titres en Headland One (`assets/fonts/`), texte en Helvetica. Le vert
forêt d’Arpente, éclairci (`#8cc4a0`), sert d’accent sur les pages intérieures.

L’accueil reprend le langage de l’app iOS (`../arpente-ios`, `Encre.swift` et `ArpenteHalo.swift`) : tracés vert
feuille lumineux, filets pointillés, une couleur par fonction (les teintes du mode sombre de l’app, `--walk`,
`--journal`, `--gold`…) et icônes en deux tons, bouton pilule blanc. Une barre collante en haut, puis le hero et les
cinq écrans à gauche, un grand iPhone collant à droite sur le halo de l’app ; ensuite le journal (deux sorties en
cartes), les fonctionnalités, quatre randonnées, la FAQ ouverte en deux colonnes, les autres apps et un dernier appel
centré. Pas de surtitres ni de numérotation. Les trois accueils s’éditent à la main.

## Pages

Trois langues : anglais (par défaut, `x-default`), français (`/fr/`) et espagnol (`/es/`). L’app, elle, n’existe
qu’en anglais et en français : les pages espagnoles le disent, et le JSON-LD de l’app sur `/es/` déclare `["en", "fr"]`.

| English | Français | Español |
| --- | --- | --- |
| `/` | `/fr/` | `/es/` |
| `/support/` | `/fr/assistance/` | `/es/soporte/` |
| `/privacy/` | `/fr/confidentialite/` | `/es/privacidad/` |
| `/strava-alternative/` | `/fr/alternative-strava/` | `/es/alternativa-strava/` |
| `/alltrails-alternative/` | `/fr/alternative-alltrails/` | `/es/alternativa-alltrails/` |
| `/komoot-alternative/` | `/fr/alternative-komoot/` | `/es/alternativa-komoot/` |
| `/gaia-gps-alternative/` | `/fr/alternative-gaia-gps/` | `/es/alternativa-gaia-gps/` |
| `/wikiloc-alternative/` | `/fr/alternative-wikiloc/` | `/es/alternativa-wikiloc/` |
| `/outdooractive-alternative/` | `/fr/alternative-outdooractive/` | `/es/alternativa-outdooractive/` |
| `/map-my-walk-alternative/` | `/fr/alternative-map-my-walk/` | `/es/alternativa-map-my-walk/` |
| `/relive-alternative/` | `/fr/alternative-relive/` | `/es/alternativa-relive/` |
| `/polarsteps-alternative/` | `/fr/alternative-polarsteps/` | `/es/alternativa-polarsteps/` |
| `/pacer-alternative/` | `/fr/alternative-pacer/` | `/es/alternativa-pacer/` |
| `/walking-journal/` | `/fr/journal-de-marche/` | `/es/diario-de-caminatas/` |
| `/private-hiking-tracker/` | `/fr/suivi-randonnee-sans-compte/` | `/es/seguimiento-senderismo-sin-cuenta/` |
| `/gpx-export/` | `/fr/export-gpx/` | `/es/exportar-gpx/` |
| `/free-walking-app/` | `/fr/application-marche-gratuite/` | `/es/app-caminar-gratis/` |
| `/quebec-hikes/` (+ `mont-albert/`, `acropole-des-draveurs/`, `sentier-de-la-statue/`, `mont-jacques-cartier/`, `mont-du-lac-des-cygnes/`, `les-loups/`, `la-roche/`, `pic-champlain/`) | `/fr/randonnees-quebec/` (mêmes fiches) | `/es/rutas-quebec/` (mêmes fiches) |
| `/canada-hikes/` (+ `lake-agnes/`, `wilcox-pass/`, `garibaldi-lake/`, `the-grotto/`, `skyline-trail/`, `gros-morne-mountain/`) | `/fr/randonnees-canada/` (mêmes fiches) | `/es/rutas-canada/` (mêmes fiches) |
| `/montreal-walks/` (+ `lachine-canal/`, `mount-royal/`) | `/fr/marches-montreal/` (+ `canal-de-lachine/`, `mont-royal/`) | `/es/paseos-montreal/` (+ `canal-de-lachine/`, `mont-royal/`) |

Chaque page déclare ses trois équivalents (`hreflang`) et le pied de page mène aux deux autres langues. Les liens
sont relatifs ; seule `404.html` garde des liens depuis la racine. Le français est tutoyé (espaces insécables avant
`? ! : ;`), l’espagnol aussi (« tú »). Arpente est « une app » : on l’accorde au féminin.

Les guides (SEO) suivent le gabarit `.legal` de Reliure. Les fiches de randonnée ont une photo, les faits clés
(chiffres des parcs : Sépaq, Parcs Canada, BC Parks, Ville de Montréal), une carte et un profil d’altitude
(`assets/hikes/<id>/map.svg` et `profile.svg`) et une galerie. Le tracé des cartes est indicatif : calculé avec
BRouter sur les données OpenStreetMap (© contributeurs OpenStreetMap, ODbL), altitudes SRTM. Les photos viennent de
Wikimedia Commons, sous licence libre, avec le crédit sous chacune : garder ces crédits. Les comparatifs datent de
novembre 2026 : à revoir.

Quelques règles posées par l’audit SEO de décembre 2026 :

- **Titres** : 60 caractères au plus. `footer.branded()` n’ajoute « — Arpente » que s’il tient dans la limite.
- **Dates** : `scripts/modified.py` garde une empreinte du contenu de chaque page générée dans `modified.json`. La date
  « Mis à jour », le `dateModified` et le `lastmod` du sitemap ne bougent que si le contenu de la page change, pas
  pour un changement de gabarit ou de pied de page. Committer `modified.json` avec les pages.
- **Sources** : `scripts/hikes/sources.json` donne la page officielle (parc) derrière les chiffres de chaque fiche,
  affichée sous le tableau et déclarée en `isBasedOn`. Une nouvelle fiche doit y avoir son entrée.
- **App en JSON-LD** : une entité par langue (`/#app`, `/fr/#app`, `/es/#app`), définie en entier sur l’accueil ; les
  pages qui en parlent incluent `footer.app_stub()`.
- **Images** : chaque photo a des copies `photo-N-480.webp` et `photo-N-800.webp` servies par `srcset` ; les cartes
  sont simplifiées (Douglas-Peucker, coordonnées relatives, une seule `path` par type de trait).
- **Bouton App Store** sous l’intro (`footer.get_app()`), masqué sur grand écran quand la carte promo est à côté.

## Au quotidien

- **Styles** : modifier `assets/style.css`, puis `scripts/build-css.sh` pour produire `style.min.css`,
  que les pages chargent.
- **Alternatives** : les dix pages « meilleures alternatives à … » (Arpente en tête du classement, puis un tableau
  comparatif) ne s’éditent pas à la main. Le texte est dans `scripts/alternatives/{en,fr,es}.py` ; lancer
  `python3 scripts/make-alternatives.py` pour réécrire les 30 pages et leurs entrées dans `sitemap.xml` et `llms.txt`.
  Pas de prix précis pour les autres apps (ils changent selon le pays) : seulement le modèle (gratuite, abonnement…).
- **Randonnées** : les deux répertoires (Québec, Canada) et les fiches ajoutées après les trois premières ne
  s’éditent pas à la main. Les lieux, tracés et crédits photo sont dans `scripts/hikes/common.py`, le texte dans
  `scripts/hikes/{en,fr,es}.py` (l’interface dans `ui_{en,fr,es}.py`) ; lancer `python3 scripts/make-hikes.py` pour
  réécrire les pages, les cartes « D’autres sorties » des trois fiches écrites à la main, et leurs entrées dans
  `sitemap.xml` et `llms.txt`. Le français reçoit ses espaces insécables au moment d’écrire. Pour une nouvelle
  fiche, `python3 scripts/make-hike-assets.py <id>` calcule le tracé (BRouter), dessine `map.svg` et `profile.svg`
  (Overpass, souvent saturé : le script réessaie) et télécharge les photos de Commons ; les téléchargements sont
  gardés dans `scripts/.cache/`, et la longueur du tracé dans `scripts/hikes/lengths.json`, reprise dans la légende.
  Plusieurs chiffres de la Sépaq viennent d’extraits de recherche (sepaq.com refuse les robots) : à vérifier.
  Chaque fiche a une `area` (voir `AREAS` dans `common.py`) : les répertoires regroupent leurs fiches par région,
  dans cet ordre, avec les noms de `AREA_NAMES` (`ui_{en,fr,es}.py`). Une fiche peut avoir 1 à 3 photos ;
  `crop` (un rapport largeur/hauteur) recadre un panorama au centre. Le nombre de fiches est écrit dans les
  titres des répertoires (`REGIONS` de `{en,fr,es}.py`) : à mettre à jour à chaque ajout.
- **Pied de page** : le même sur toutes les pages, écrit par `scripts/footer.py` (utilisé par les deux
  générateurs) ; les pages écrites à la main portent le même HTML.
- **Script** : `assets/main.js` affiche dans le téléphone l’écran de l’étape en cours de lecture (`.step[data-screen]`)
  ou de celle dont on a touché le titre, allume l’étape dans sa couleur, colore le halo (`data-halo`) et ajoute les
  points sous le téléphone ; sans JavaScript, le premier écran reste affiché. Sous 960 px, le téléphone collant
  disparaît et chaque écran s’affiche sous son texte (`.shot`).
- **Images** : `python3 scripts/make-images.py` dessine l’icône et les favicons, les images Open Graph et les deux
  cartes de la section « 2 km ou 18 km » (`icons`, `og` ou `walks` pour n’en refaire qu’une partie). Il lui faut
  Google Chrome et `cwebp`.
- **Captures** : `scripts/capture-screens.sh` (ou `… fr`, `… en`) construit `../arpente-ios`, le lance dans le
  simulateur iPhone 18 Pro Max avec les marches d’exemple, en mode sombre, et capture les cinq écrans de la rangée
  dans `assets/screens/{en,fr}/` ; les pages espagnoles montrent les écrans anglais. L’écran d’enregistrement suit
  un trajet simulé sur le mont Royal (environ 3 min). Le script construit l’état courant de `../arpente-ios` :
  le faire depuis la version publiée. `make-images.py screens` redessine les anciennes maquettes par-dessus.
- **Prévisualiser** : ouvrir `index.html`, ou `python3 -m http.server` à la racine puis http://localhost:8000.
- **Publier** : un push sur `main` déploie avec `.github/workflows/pages.yml`.

## Avant le lancement

- **Icône** : `assets/icon.svg` et les favicons sont dessinés par `make-images.py` ; vérifier qu’ils
  correspondent à l’icône de l’app publiée.
- **Fonctionnalités** : le texte suppose l’enregistrement GPS, Apple Plans pour les cartes, les notes et photos,
  la synchro iCloud et l’export GPX. Ajuster les pages, le JSON-LD, `llms.txt` et la politique de confidentialité
  si l’app diffère.
- **Domaine** : `CNAME` pointe vers `arpente.app`. À confirmer, et à remplacer partout si c’est un autre domaine.
- **App Store** : l’app est sortie (id `6831821909`, https://apps.apple.com/app/id6831821909). Chaque page a
  `apple-itunes-app` et un lien « App Store ↗ » en tête du pied de page ; le JSON-LD de l’accueil a `installUrl`.
  `assets/qr.svg` (inutilisé) mène encore à arpente.app.
