"""Places, routes and photo credits of the trail pages, shared by the three languages.

Order matters: it is the order of the cards on the hubs. "route" holds the waypoints BRouter goes through
(lat, lon), from the start; "loop" means the route comes back to its start. Labels with lat/lon are drawn
there; labels with only a name are looked up in OpenStreetMap near the route. Photos are Wikimedia Commons
files; keep their credits. Sources of the figures are in the comments.
"""
TODAY = "2026-12-11"

REGIONS = {
    "quebec": {"slugs": {"en": "quebec-hikes", "fr": "randonnees-quebec", "es": "rutas-quebec"}, "published": "2026-11-21"},
    "canada": {"slugs": {"en": "canada-hikes", "fr": "randonnees-canada", "es": "rutas-canada"}, "published": TODAY},
}

# The hubs group their hikes by area, in this order; a hike's "area" is one of these keys.
AREAS = {
    "quebec": ["gaspesie", "charlevoix", "saguenay", "quebec-city", "south"],
    "canada": ["rockies", "bc", "prairies", "ontario", "atlantic"],
}

BY_SA_4 = ("CC BY-SA 4.0", "https://creativecommons.org/licenses/by-sa/4.0")
BY_SA_3 = ("CC BY-SA 3.0", "https://creativecommons.org/licenses/by-sa/3.0")
BY_SA_2 = ("CC BY-SA 2.0", "https://creativecommons.org/licenses/by-sa/2.0")
BY_SA_25 = ("CC BY-SA 2.5", "https://creativecommons.org/licenses/by-sa/2.5")
BY_2 = ("CC BY 2.0", "https://creativecommons.org/licenses/by/2.0")
CC0 = ("CC0", "https://creativecommons.org/publicdomain/zero/1.0/")


def photo(file, author, lic):
    return {"file": file, "author": author, "license": lic[0], "license_url": lic[1]}


HIKES = {
    # Québec: the first three pages were written by hand; only their cards come from here.
    "albert": {"region": "quebec", "area": "gaspesie", "slug": "mont-albert", "existing": True, "photos": [{"size": (1200, 919)}]},
    "acropole": {"region": "quebec", "area": "charlevoix", "slug": "acropole-des-draveurs", "existing": True, "photos": [{"size": (1200, 800)}]},
    "statue": {"region": "quebec", "area": "saguenay", "slug": "sentier-de-la-statue", "existing": True, "photos": [{"size": (1200, 900)}]},

    # Québec, added later. Figures from the Sépaq trail pages and visitor guides (sepaq.com, 2026).
    "jacquescartier": {
        # Sépaq: 8.2 km return, 465 m, 4 h, difficult; July 1 – September 30, 10 a.m. to 4 p.m., by shuttle only.
        "region": "quebec", "area": "gaspesie", "slug": "mont-jacques-cartier", "published": TODAY,
        "park": "Parc national de la Gaspésie", "province": "QC", "free": False, "geo": (48.98872, -65.94824),
        "route": [(49.00849, -65.92280), (49.00587, -65.94023), (49.00270, -65.94571), (48.99227, -65.94430),
                  (48.98728, -65.94871)],
        "labels": [
            {"kind": "peak", "name": "Mont Jacques-Cartier", "ele": 1268, "lat": 48.98872, "lon": -65.94824},
            {"kind": "peak", "name": "Mont de la Passe", "ele": 1231, "lat": 49.00938, "lon": -65.94804},
            {"kind": "peak", "name": "Mont Comte", "ele": 1229, "lat": 48.97740, "lon": -65.96389, "fit": False},
            {"kind": "peak", "name": "Pic des Os Perdus", "ele": 1040, "lat": 48.98754, "lon": -65.90726, "fit": False},
            {"kind": "view", "name": "Point de vue", "lat": 49.00061, "lon": -65.94575, "label": False},
        ],
        "photos": [
            photo("Mont Jacques Cartier (8479313879).jpg", "Jacques@Barabao", BY_SA_2),
            photo("Sommet du Mont Jacques-Cartier.jpg", "Tpoirier05", BY_SA_4),
            photo("Abri au sommet du Mont Jacques-Cartier, Parc de la Gaspésie, Québec, Canada.jpg", "Thekidpossum", BY_SA_4),
        ],
    },
    "cygnes": {
        # Sépaq: 8.6 km return, 480 m, 4 h, difficult; year-round; no dogs. Summit 980 m.
        "region": "quebec", "area": "charlevoix", "slug": "mont-du-lac-des-cygnes", "published": TODAY,
        "park": "Parc national des Grands-Jardins", "province": "QC", "free": False, "geo": (47.66641, -70.60343),
        "route": [(47.66695, -70.62796), (47.66203, -70.62060), (47.66922, -70.61727), (47.66973, -70.61060),
                  (47.66591, -70.60394)],
        "labels": [
            {"kind": "peak", "name": "Mont du Lac des Cygnes", "ele": 980, "lat": 47.66641, "lon": -70.60343},
            {"kind": "view", "name": "Point de vue", "lat": 47.66806, "lon": -70.61759, "label": False},
            {"kind": "view", "name": "Point de vue", "lat": 47.66649, "lon": -70.61974, "label": False},
            {"kind": "water", "name": "Lac des Cygnes", "osm": "Lac des Cygnes"},
        ],
        "photos": [
            photo("Mont du Lac des Cygnes 2018.jpg", "dconvertini", BY_SA_2),
            photo("MassifLaurentien GrandsJardins.jpg", "Lacombelle", BY_SA_4),
            photo("Mont du Lac des Cygnes PGJ 01.jpg", "Cephas", BY_SA_4),
        ],
    },
    "loups": {
        # Sépaq: 11 km return to the second lookout (5 km to the first), 447 m, 3 h 30, difficult; km 16 of the
        # Chemin de la Vallée; no dogs.
        "region": "quebec", "area": "quebec-city", "slug": "les-loups", "published": TODAY,
        "park": "Parc national de la Jacques-Cartier", "province": "QC", "free": False, "geo": (47.20308, -71.38211),
        "route": [(47.21184, -71.39675), (47.21092, -71.39324), (47.21391, -71.38665), (47.20700, -71.38148),
                  (47.20308, -71.38211)],
        "labels": [
            {"kind": "view", "name": "Belvédère 1", "lat": 47.21984, "lon": -71.39492},
            {"kind": "view", "name": "Belvédère 2", "lat": 47.20308, "lon": -71.38211, "side": "end"},
            {"kind": "peak", "name": "Montagne de la Sautauriski", "lat": 47.20782, "lon": -71.38257},
            {"kind": "water", "name": "Rivière Jacques-Cartier", "osm": "Rivière Jacques-Cartier"},
        ],
        "photos": [
            photo("Panoramic view of Jacques-Cartier National Park from the Wolves peak (Les Loups), Quebec, Canada.jpg", "Wilfredo Rodríguez", CC0),
            photo("Parc Jacques-Cartier 1.jpg", "Cephas", BY_SA_3),
            photo("Montagne de la Sautauriski seen from a bridge over the Jacques-Cartier River.jpg", "Wilfredo Rodríguez", CC0),
        ],
    },
    "laroche": {
        # Sépaq: 5.4 km return, 2 h, intermediate, from the Centre de découverte (Lac-Monroe); dogs allowed.
        # No summer gain published: 250 m on the Sépaq winter sheet.
        "region": "quebec", "area": "south", "slug": "la-roche", "published": TODAY,
        "park": "Parc national du Mont-Tremblant", "province": "QC", "free": False, "geo": (46.33719, -74.49396),
        "route": [(46.32915, -74.49927), (46.33314, -74.49825), (46.33423, -74.49498), (46.33498, -74.48692),
                  (46.33737, -74.49007), (46.33719, -74.49396)],
        "labels": [
            {"kind": "view", "name": "La Roche", "lat": 46.33719, "lon": -74.49396, "side": "end"},
            {"kind": "view", "name": "La Corniche", "lat": 46.34199, "lon": -74.50334, "fit": False},
            {"kind": "water", "name": "Lac Monroe", "osm": "Lac Monroe"},
        ],
        "photos": [
            photo("Lac Monroe - octobre 2016.jpg", "Ngasbr", BY_SA_4),
            photo("Amont du lac Monroe - Parc du Mont Tremblant.jpg", "Ngasbr", BY_SA_4),
            photo("Lac Monroe from La Corniche summit.jpg", "Kevstan", BY_SA_4),
        ],
    },
    "champlain": {
        # Sépaq: 6 km return, 229 m, 2 h, intermediate, from the Pic-Champlain parking; dogs allowed May–Oct.
        # Summit 346 m (highest point of the park).
        "region": "quebec", "area": "gaspesie", "slug": "pic-champlain", "published": TODAY,
        "park": "Parc national du Bic", "province": "QC", "free": False, "geo": (48.32731, -68.83596),
        "route": [(48.33846, -68.80485), (48.33711, -68.81340), (48.33476, -68.81869), (48.33074, -68.82998),
                  (48.32962, -68.83485)],
        "labels": [
            {"kind": "peak", "name": "Pic Champlain", "ele": 346, "lat": 48.32731, "lon": -68.83596, "dy": 18},
            {"kind": "view", "name": "Belvédère", "lat": 48.32962, "lon": -68.83485, "label": False},
            {"kind": "peak", "name": "La Citadelle", "ele": 225, "lat": 48.33516, "lon": -68.79812, "fit": False},
            {"kind": "water", "name": "Fleuve Saint-Laurent", "lat": 48.3480, "lon": -68.8350, "fit": False},
        ],
        "photos": [
            photo("Parc du Bic 4.jpg", "Urs Neumeier", BY_SA_25),
            photo("Pic Champlain 2.JPG", "Urs Neumeier", BY_SA_25),
            photo("Pic champlain saint fabien.jpg", "Ginochen3", ("CC BY 3.0", "https://creativecommons.org/licenses/by/3.0")),
        ],
    },

    "paindesucre": {
        # gault.mcgill.ca/fr/randonnee-et-plein-air (Réserve naturelle Gault, McGill, fetched December 2026):
        # Pain de Sucre (yellow), 5.4 km, 281 m, 1 h 45 (return); no difficulty rating published. Day access
        # $8.96 + tax for adults, free for 17 and under, booked online (mandatory); no pets. Trails 8 a.m. to
        # 4 p.m. in winter, to 6 p.m. March–November, to 7:30 p.m. April 16 – August 31.
        # Summit 413 m on the reserve's 2022 winter map (Wikipedia 414 m, OSM 408 m).
        "region": "quebec", "area": "south", "slug": "pain-de-sucre", "published": TODAY,
        "park": "Réserve naturelle Gault (McGill University)", "province": "QC", "free": False,
        "geo": (45.55056, -73.17235),
        "route": [(45.5362, -73.1578), (45.5391, -73.1571), (45.54079, -73.15616), (45.54307, -73.15857),
                  (45.54478, -73.16274), (45.54862, -73.16797), (45.55056, -73.17235)],
        "labels": [
            {"kind": "peak", "name": "Pain de Sucre", "ele": 413, "lat": 45.55056, "lon": -73.17235, "side": "end"},
            {"kind": "peak", "name": "Burned Hill", "ele": 300, "lat": 45.54396, "lon": -73.16877},
            {"kind": "peak", "name": "Rocky", "ele": 400, "lat": 45.56133, "lon": -73.17002, "fit": False},
            {"kind": "water", "name": "Lac Hertel", "osm": "Lac Hertel"},
        ],
        "photos": [
            photo("Photo panoramique sur le Sommet Pain de Sucre - panoramio (1).jpg", "Jiaqian AirplaneFan",
                  ("CC BY 3.0", "https://creativecommons.org/licenses/by/3.0")),
            photo("Fall colours on Lake Hertel - panoramio.jpg", "Jiaqian AirplaneFan",
                  ("CC BY 3.0", "https://creativecommons.org/licenses/by/3.0")),
            photo("Lac Hertel, Réserve naturelle Gault du mont Saint-Hilaire, Québec, Canada.jpg", "Maxime Laterreur",
                  ("CC BY 4.0", "https://creativecommons.org/licenses/by/4.0")),
        ],
    },
    "chauve": {
        # sepaq.com Mont-Orford hiking page (403 to fetch; read from search excerpts, December 2026): Le Mont-Chauve,
        # loop, 10.6 km, 4 h, 310 m, intermediate (moderate on the English page), from the Le Bonnallie service
        # centre; dogs allowed. Tourisme Cantons-de-l'Est repeats it: 10.6 km loop, 4 h, 310 m, summit near 600 m,
        # dogs on a leash. Conflict: the Balise Québec "Prêt-à-partir" sheet (Sépaq photo, Sépaq contact) gives a
        # 9.6 km loop, 470 m, about 4 h 30, from the Lac Stukely beach (Le Bonnallie), mid-May to end of October,
        # closed during the spring thaw, parking about 350 places, parking fee when the beach is supervised
        # (mid-June to Labour Day), parking not reachable in winter. Sépaq figures used.
        "region": "quebec", "area": "south", "slug": "mont-chauve", "published": TODAY, "loop": True,
        "park": "Parc national du Mont-Orford", "province": "QC", "free": False, "geo": (45.36992, -72.21134),
        "route": [(45.3615, -72.2327), (45.36081, -72.22541), (45.36075, -72.21539), (45.36508, -72.21268),
                  (45.37418, -72.21139), (45.36999, -72.21104), (45.37002, -72.2093), (45.36806, -72.20326),
                  (45.36621, -72.19822), (45.36171, -72.20561), (45.36105, -72.21096), (45.36081, -72.22541),
                  (45.3615, -72.2327)],
        "labels": [
            {"kind": "peak", "name": "Mont Chauve", "ele": 600, "lat": 45.36992, "lon": -72.21134},
            {"kind": "view", "name": "Belvédère", "lat": 45.36921, "lon": -72.20885, "label": False},
            {"kind": "water", "name": "Lac Stukely", "osm": "Lac Stukely"},
            {"kind": "poi", "name": "Le Bonnallie", "lat": 45.3615, "lon": -72.2327, "dy": 24},
        ],
        "photos": [
            photo("2007-07 Parc du Mont-Orford - Lac Stukeley et Mont Chauve.jpg", "Boréal", BY_SA_3),
            photo("Lac a la truite et mont chauve - panoramio.jpg", "Mario Hains", BY_SA_3),
            photo("2010-08 Parc du Mont-Orford - Lac Stukely.JPG", "Boréal", BY_SA_3),
        ],
    },
    "calvaire": {
        # sepaq.com Oka hiking page (403 to fetch; read from search excerpts, December 2026): Le Calvaire d'Oka,
        # 4.4 km return, 1 h 20, easy, from the Calvaire d'Oka parking; dogs allowed under conditions; three
        # chapels at a lookout, in place since 1742. Winter (snowshoe/walking) sheet: 1 h 30, intermediate.
        # No official elevation gain: about 100 m from BRouter/SRTM (parking about 50 m, summit 150 m on CanVec).
        "region": "quebec", "area": "south", "slug": "calvaire-oka", "published": TODAY,
        "park": "Parc national d'Oka", "province": "QC", "free": False, "geo": (45.48211, -74.06500),
        "route": [(45.4788, -74.0637), (45.4815, -74.07095), (45.48296, -74.06865),
                  (45.48211, -74.06500)],
        "labels": [
            {"kind": "poi", "name": "Calvaire d'Oka", "lat": 45.48211, "lon": -74.06500, "side": "end"},
            {"kind": "peak", "name": "Montagne du Radar", "ele": 190, "lat": 45.49694, "lon": -74.06112, "fit": False},
            {"kind": "water", "name": "Lac des Deux Montagnes", "lat": 45.4600, "lon": -74.0600, "fit": False},
        ],
        "photos": [
            photo("CalvaireOka-01.JPG", "Vincent Poirier", BY_SA_3),
            photo("Parc national d'Oka.jpg", "Stef-wiki", BY_SA_4),
            photo("CalvaireOka-00.JPG", "Vincent Poirier", BY_SA_3),
        ],
    },

    # Saguenay–Lac-Saint-Jean. Figures from the Sépaq visitor guides (sepaq.com PDFs, fetched December 2026);
    # the sepaq.com trail pages answer 403, so a few details (dogs, season) come from search excerpts of them.
    "geant": {
        # Sépaq, Fjord-du-Saguenay visitor guide (sag_guide_visiteur.pdf), Baie-Éternité sector: Sentier Les Caps
        # to the Point de vue du Géant, 10.2 km return, 340 m, 4–5 h, intermediate to difficult, from parking P3;
        # on to Cap Éternité 18 km return, 360 m, 9 h, difficult. sepaq.com hiking page (search excerpt): no dogs
        # on either option; season given as mid-May to mid-October. BRouter: 5.0 km one way (official 5.1 km).
        "region": "quebec", "area": "saguenay", "slug": "les-caps-geant", "published": TODAY,
        "park": "Parc national du Fjord-du-Saguenay", "province": "QC", "free": False, "geo": (48.30050, -70.30983),
        "route": [(48.29493, -70.34146), (48.29269, -70.33625), (48.29570, -70.32973), (48.30050, -70.31720),
                  (48.29656, -70.30825), (48.30050, -70.30983)],
        "labels": [
            {"kind": "view", "name": "Point de vue du Géant", "lat": 48.30050, "lon": -70.30983, "side": "end"},
            {"kind": "poi", "name": "Cap Éternité", "lat": 48.30778, "lon": -70.28611},
            {"kind": "water", "name": "Baie Éternité", "lat": 48.30659, "lon": -70.31950},
            {"kind": "water", "name": "Rivière Éternité", "osm": "Rivière Éternité"},
        ],
        "photos": [
            photo("Baie Éternité vue du cap Éternité.jpg", "Dude1945", BY_SA_3),
            photo("Cap Éternité.jpg", "Laurent Bélanger", BY_SA_3),
            photo("Cap Éternité et cap Trinité.jpg", "Laurent Bélanger", BY_SA_3),
        ],
    },
    "beluga": {
        # Sépaq, Fjord-du-Saguenay visitor guide, Baie-Sainte-Marguerite sector: Sentier Le Fjord from the Centre de
        # découverte et de services Le Béluga to La Halte du Béluga, 6 km return, 30 m, 2–3 h, easy; on to the
        # Île Saint-Louis lookout 10 km return, 170 m, 4–5 h. Same guide: belugas (females with calves) use the bay
        # mostly in July and August; boats and kayaks must keep out of the bay. BRouter: 3.15 km one way (official 3 km).
        # Note: the sector is in Sacré-Cœur (Côte-Nord), on route 172, but belongs to the Fjord-du-Saguenay park.
        "region": "quebec", "area": "saguenay", "slug": "halte-du-beluga", "published": TODAY,
        "park": "Parc national du Fjord-du-Saguenay", "province": "QC", "free": False, "geo": (48.24930, -69.96295),
        "route": [(48.26502, -69.94438), (48.26481, -69.93968), (48.25968, -69.94788), (48.25547, -69.95839),
                  (48.25099, -69.96129), (48.24930, -69.96295)],
        "labels": [
            {"kind": "view", "name": "La Halte du Béluga", "lat": 48.24930, "lon": -69.96295, "side": "end"},
            {"kind": "view", "name": "Point de vue de l’île Saint-Louis", "lat": 48.24114, "lon": -69.95151, "fit": False},
            {"kind": "water", "name": "Baie Sainte-Marguerite", "lat": 48.25893, "lon": -69.96330},
            {"kind": "water", "name": "Rivière Saguenay", "osm": "Rivière Saguenay"},
        ],
        "photos": [
            photo("Belvédère observation du Béluga.jpg", "J.boulian", BY_SA_3),
            photo("Baie-Sainte-Marguerite Saguenay Fjord seen from the observation platform to the west.jpg", "Ymblanter", BY_SA_4),
            photo("Baie-Sainte-Marguerite (2).jpg", "Ymblanter", BY_SA_4),
        ],
    },
    "blanche": {
        # Sépaq, Fjord-du-Saguenay visitor guide, L'Anse-Saint-Jean sector: Sentier des Chutes to the Montagne
        # Blanche, 13.8 km return, 550 m, 6–7 h, difficult, from chemin Saint-Thomas Nord; to the first falls 5 km
        # return, 210 m, 2–3 h. Closed during the hunting season. The Montagne Blanche is "the highest accessible
        # summit of the park", bare, 360° view, arctic-alpine plants. BRouter: 6.4 km one way (official 6.9 km),
        # 551 m of gain. Summit about 571 m (OSM viewpoint; no official altitude).
        "region": "quebec", "area": "saguenay", "slug": "montagne-blanche", "published": TODAY,
        "park": "Parc national du Fjord-du-Saguenay", "province": "QC", "free": False, "geo": (48.24555, -70.25905),
        "route": [(48.23665, -70.21714), (48.24237, -70.22172), (48.24599, -70.23933), (48.24280, -70.24969),
                  (48.24823, -70.25565), (48.24555, -70.25905)],
        "labels": [
            {"kind": "view", "name": "Montagne Blanche", "lat": 48.24555, "lon": -70.25905},
            {"kind": "water", "name": "La Grosse Chute", "lat": 48.24270, "lon": -70.22229},
            {"kind": "water", "name": "Rivière Saint-Jean", "osm": "Rivière Saint-Jean"},
        ],
        "photos": [
            photo("Fjord du Saguenay depuis la Montagne Blanche.jpg", "Anthoni Barbe", BY_SA_4),
            photo("Anse St Jean mtnv.jpg", "Ldesbiens", BY_SA_25),
            photo("L'Anse-Saint-Jean View of Fjord du Saguenay from L'Anse de Tabatière.jpg", "Ymblanter", BY_SA_4),
        ],
    },
    "hutte": {
        # Sépaq, Monts-Valin visitor guide (mva_guide_visiteur.pdf), summer and fall trails: Le Pic-de-la-Hutte from
        # the Centre de découverte et de services (230 m), 16 km return, 5 h, difficult, 670 m of gain, summit 902 m;
        # Tête-de-Chien 8 km return (576 m), Grand-Corbeau 12 km return (823 m). From the Pic-de-la-Hutte parking
        # (840 m): 3 km return, 1 h, easy (70 m). Winter guide 2025-2026: same 16 km and 670 m. Dogs only on
        # designated trails (Tête-de-Chien, Lac-des-Pères, Mirador on the 2019 Sépaq map). BRouter: 7.7 km one way
        # (official 8 km), 680 m of gain.
        "region": "quebec", "area": "saguenay", "slug": "pic-de-la-hutte", "published": TODAY,
        "park": "Parc national des Monts-Valin", "province": "QC", "free": False, "geo": (48.59566, -70.83869),
        "route": [(48.57967, -70.87981), (48.58047, -70.87110), (48.58967, -70.86114), (48.59661, -70.85434),
                  (48.59899, -70.84858), (48.59575, -70.84115), (48.59624, -70.84051), (48.59699, -70.83875)],
        "labels": [
            {"kind": "peak", "name": "Pic de la Hutte", "ele": 902, "lat": 48.59566, "lon": -70.83869},
            {"kind": "peak", "name": "Pic du Grand Corbeau", "ele": 823, "lat": 48.59412, "lon": -70.84489},
            {"kind": "peak", "name": "Pic de la Tête de Chien", "ele": 576, "lat": 48.58877, "lon": -70.85043},
            {"kind": "water", "name": "Lac des Pères", "osm": "Lacs des Pères"},
        ],
        "photos": [
            photo("2016-09 Monts Valin 30.jpg", "0x010C", BY_SA_4),
            photo("2016-09 Monts Valin 32.jpg", "0x010C", BY_SA_4),
            photo("2016-09 Monts Valin - lac des Pères 06.jpg", "0x010C", BY_SA_4),
        ],
    },

    # Charlevoix, added December 2026.
    "chouenne": {
        # Sépaq, Grands-Jardins visitor guide (sepaq.com/resources/docs/pq/grj/grj_guide_visiteur_en.pdf):
        # La Chouenne, 4.6 km round trip, 2 h, intermediate, 230 m, year round, from the Mont-du-Lac-des-Cygnes
        # Visitors Centre (route 381, km 21); summit "at an easy 730 m". Trail status sheet (grj_etat_sentiers.pdf,
        # Nov. 16, 2026): 4.6 km return, intermediate. Conflict: the 2026-2027 winter sheet gives 4.8 km, 3 h, and
        # the snowshoe page (search excerpt) 250 m; the summer figures are used. Dogs: allowed per Sépaq snowshoe
        # page and Bonjour Québec's dog-trail list; summer column not readable (sepaq.com returns 403).
        "region": "quebec", "area": "charlevoix", "slug": "la-chouenne", "published": TODAY,
        "park": "Parc national des Grands-Jardins", "province": "QC", "free": False, "geo": (47.65734, -70.61837),
        "route": [(47.66695, -70.62796), (47.66203, -70.62060), (47.66136, -70.62060), (47.65911, -70.61502),
                  (47.65734, -70.61837)],
        "labels": [
            {"kind": "view", "name": "La Chouenne", "lat": 47.65734, "lon": -70.61837, "side": "end"},
            {"kind": "view", "name": "Point de vue", "lat": 47.66297, "lon": -70.62130, "label": False},
            {"kind": "peak", "name": "Mont du Gros Bras", "lat": 47.66226, "lon": -70.63327},
            {"kind": "peak", "name": "Mont du Lac des Cygnes", "ele": 980, "lat": 47.66641, "lon": -70.60343, "fit": False},
        ],
        "photos": [
            photo("Sentier La Chouenne au parc national des Grands-Jardins.jpg", "LiloFl", BY_SA_4),
            photo("Vue depuis la Chouenne 2 - Parc national des Grands-Jardins, Québec.jpg", "Mathématicien joyeux", BY_SA_3),
            photo("Grands-Jardins.jpg", "Johanne Mitchell", BY_SA_4),
        ],
    },
    "palissades": {
        # Operator Aventurex (aventurex.ca/activite-detail/randonnee-pedestre, Dec. 2026): L'Aigle, 4.7 km loop,
        # intermediate; trails open all year; first departure 8:30, last 16:00 (14:30 in winter); hiking $9;
        # dogs on leash. No official gain or time. Rando Québec's Balise Québec sheet (LR0152, updated 2020):
        # L'Aigle 4.4 km loop, 327 m, intermediate. Hiker GPS (danenbottines.com): 4.9 km, 251 m, about 2 h 30;
        # SRTM along the route: 163 m. Gain written as "about 250 m" and time "about 2 h 30": estimates, not official.
        # The 60 m high suspended bridge advertised by Tourisme Charlevoix belongs to the via ferrata, not this trail.
        "region": "quebec", "area": "charlevoix", "slug": "palissades-de-charlevoix", "published": TODAY, "loop": True,
        "park": "Les Palissades de Charlevoix", "province": "QC", "free": False, "geo": (47.89918, -69.97814),
        "route": [(47.89526, -69.99087), (47.89447, -69.98591), (47.89743, -69.98514), (47.89946, -69.98147),
                  (47.89863, -69.97138), (47.89671, -69.97539), (47.89718, -69.97995), (47.89574, -69.98914),
                  (47.89526, -69.99087)],
        "labels": [
            {"kind": "peak", "name": "Les Palissades", "ele": 360, "lat": 47.89936, "lon": -69.98790},
            {"kind": "peak", "name": "Le Button", "ele": 275, "lat": 47.89590, "lon": -69.97371},
            {"kind": "water", "name": "Lac à Jean", "osm": "Lac à Jean"},
            {"kind": "water", "name": "Rivière Noire", "osm": "Rivière Noire"},
        ],
        "photos": [
            dict(photo("Les palissades - panoramio.jpg", "Jacques Dupont", BY_SA_3), crop=16 / 9),
        ],
    },

    # Gaspésie. Figures from the Parks Canada Forillon hiking page (parks.canada.ca, page dated 2026-11-04),
    # the Sépaq visitor guides of Parc national de la Gaspésie and of Parc national de l'Île-Bonaventure-et-du-
    # Rocher-Percé (PDF, 2026; sepaq.com pages answer 403), and the Géoparc de Percé trail map (2026).
    "capgaspe": {
        # parks.canada.ca Forillon, Hiking, Les Graves (moderate): from L'Anse-aux-Amérindiens by the trail, 8 km
        # return, 2–3 h, 310 m; by the gravel road 6.4 km return, 1.5–2.5 h, 172 m; full trail from Grande-Grave
        # 15.2 km return, 4–5 h, 532 m. Lighthouse on a 95 m cliff; the trail goes down to Land's End.
        # Admission fees May 30 to October 13, 2026 (parks.canada.ca Forillon fees). Dogs on a leash.
        "region": "quebec", "area": "gaspesie", "slug": "cap-gaspe", "published": TODAY,
        "park": "Forillon National Park", "province": "QC", "free": False, "geo": (48.75110, -64.16263),
        "route": [(48.76994, -64.19674), (48.76737, -64.19233), (48.76368, -64.18821), (48.76044, -64.18362),
                  (48.75705, -64.17713), (48.75647, -64.17156), (48.75300, -64.16559), (48.75083, -64.16258),
                  (48.75121, -64.16111)],
        "labels": [
            {"kind": "poi", "name": "Phare de Cap-Gaspé", "lat": 48.75110, "lon": -64.16263, "dy": -24},
            {"kind": "view", "name": "Le Bout-du-Monde", "lat": 48.75121, "lon": -64.16111, "side": "end"},
            {"kind": "water", "name": "Anse aux Amérindiens", "lat": 48.76745, "lon": -64.19383},
            {"kind": "water", "name": "Baie de Gaspé", "lat": 48.7560, "lon": -64.2000, "fit": False},
        ],
        "photos": [
            photo("Cap Gaspé, Forillon National Park (7613029376).jpg", "Andrea Schaffer from Sydney, Australia", BY_2),
            photo("Parc Forillon - Sentier des Graves (3860344862).jpg", "jacme31", BY_SA_2),
            photo("Cap-Gaspé.JPG", "Gérald Tapp", BY_SA_3),
        ],
    },
    "saintalban": {
        # parks.canada.ca Forillon, Hiking, Mont-Saint-Alban (moderate), from Cap-Bon-Ami: 3.6 km return to the
        # tower, 1.5–2 h; loop 7.9 km, 3–4 h. Tower at 285 m; "the first kilometre quite difficult".
        # Gain conflict: the French page gives 282 m to the tower (472 m loop); the English page gives 325 m (421 m
        # loop), the same figures as its Grande-Grave line. 282 m kept: parking ~30 m, tower 285 m (SRTM gain 236 m).
        "region": "quebec", "area": "gaspesie", "slug": "mont-saint-alban", "published": TODAY,
        "park": "Forillon National Park", "province": "QC", "free": False, "geo": (48.81127, -64.22686),
        "route": [(48.81030, -64.22150), (48.80902, -64.22124), (48.80730, -64.22223), (48.80446, -64.22055),
                  (48.80641, -64.22390), (48.80898, -64.22585), (48.81124, -64.22694)],
        "labels": [
            {"kind": "view", "name": "Tour du mont Saint-Alban", "lat": 48.81127, "lon": -64.22686, "side": "end"},
            {"kind": "view", "name": "Cap Bon-Ami", "lat": 48.80899, "lon": -64.22014},
            {"kind": "poi", "name": "Phare de Cap-des-Rosiers", "lat": 48.85628, "lon": -64.20102, "fit": False},
            {"kind": "water", "name": "Golfe du Saint-Laurent", "lat": 48.8150, "lon": -64.2050, "fit": False},
        ],
        "photos": [
            photo("Cap bon ami.jpg", "Terrafka", BY_SA_4),
            photo("Cap Bon-Ami.JPG", "Gérald Tapp", BY_SA_3),
            photo("Phare de Cap-des-Rosiers vu de la tour du Mont Saint-Alban.JPG", "Gérald Tapp", BY_SA_3),
        ],
    },
    "xalibu": {
        # Sépaq, Parc national de la Gaspésie visitor guide 2026: Mont Xalibu, from the Lac aux Américains parking,
        # 10.6 km return, 5 h, 540 m, difficult; open from the second Saturday of June to Thanksgiving; no dogs.
        # Summit 1,140 m (OpenStreetMap, Wikipedia; not in the Sépaq guide).
        "region": "quebec", "area": "gaspesie", "slug": "mont-xalibu", "published": TODAY,
        "park": "Parc national de la Gaspésie", "province": "QC", "free": False, "geo": (48.96412, -66.01168),
        "route": [(48.95452, -66.04312), (48.95618, -66.03275), (48.95751, -66.02668), (48.96230, -66.02537),
                  (48.96826, -66.02839), (48.97078, -66.02218), (48.96742, -66.01740), (48.96316, -66.01255),
                  (48.96403, -66.01166)],
        "labels": [
            {"kind": "peak", "name": "Mont Xalibu", "ele": 1140, "lat": 48.96412, "lon": -66.01168},
            {"kind": "water", "name": "Lac aux Américains", "osm": "Lac aux Américains"},
            {"kind": "water", "name": "Lac Caplan", "osm": "Lac Caplan"},
            {"kind": "peak", "name": "Mont Joseph-Fortin", "ele": 1080, "lat": 48.94679, "lon": -66.01685, "fit": False},
            {"kind": "peak", "name": "Mont Jacques-Cartier", "ele": 1268, "lat": 48.98872, "lon": -65.94824, "fit": False},
        ],
        "photos": [
            photo("Lac aux Américains vu du Mont Xalibu, Parc national de la Gaspésie, Québec, Canada.jpg", "Thekidpossum", BY_SA_4),
            photo("032 - Parc national de la Gaspésie Mont Xalibu (29333160990).jpg", "Arfphandal Forfal Forphan", CC0),
            photo("ChicChocfrommountxalibu.jpg", "Jean-Philippe Caron", BY_SA_4),
        ],
    },
    "americains": {
        # Sépaq, Parc national de la Gaspésie visitor guide 2026: Lac aux Américains, 2.6 km return, 1 h 30, 90 m,
        # easy; self-guided, family experience; no dogs. Same parking as Mont Xalibu.
        "region": "quebec", "area": "gaspesie", "slug": "lac-aux-americains", "published": TODAY,
        "park": "Parc national de la Gaspésie", "province": "QC", "free": False, "geo": (48.95719, -66.02633),
        "route": [(48.95452, -66.04312), (48.95618, -66.03275), (48.95738, -66.02830), (48.95719, -66.02633)],
        "labels": [
            {"kind": "water", "name": "Lac aux Américains", "osm": "Lac aux Américains"},
            {"kind": "view", "name": "Point de vue", "lat": 48.95719, "lon": -66.02633, "label": False},
            {"kind": "peak", "name": "Mont Xalibu", "ele": 1140, "lat": 48.96412, "lon": -66.01168, "fit": False},
        ],
        "photos": [
            photo("Parc national de la Gaspésie - lac aux Américains - 2.jpg", "Cantons-de-l'Est", BY_SA_4),
            photo("Lac aux Américains 2010.jpg", "Emmanuel Milou", BY_SA_2),
            photo("Parc de la Gaspésie (Lac aux Américains) - panoramio.jpg", "pat2net", ("CC BY 3.0", "https://creativecommons.org/licenses/by/3.0")),
        ],
    },
    "ernestlaforce": {
        # Sépaq, Parc national de la Gaspésie visitor guide 2026: Mont Ernest-Laforce, loop, 4.6 km, 2 h, 155 m,
        # intermediate, "360° view of the surrounding mountains"; self-guided, family experience; no dogs.
        # Winter trail conditions report (December 10, 2026): same loop for snowshoes, 4.6 km, 155 m.
        # Summit 820 m (OpenStreetMap). Moose: photo of a cow moose "on Mont Ernest-Laforce" (Commons), not Sépaq.
        "region": "quebec", "area": "gaspesie", "slug": "mont-ernest-laforce", "published": TODAY, "loop": True,
        "park": "Parc national de la Gaspésie", "province": "QC", "free": False, "geo": (48.91893, -66.08142),
        "route": [(48.92510, -66.06300), (48.92356, -66.06703), (48.91747, -66.07138), (48.91762, -66.07658),
                  (48.91653, -66.08185), (48.91850, -66.08171), (48.91979, -66.07906), (48.92125, -66.07529),
                  (48.92140, -66.07033), (48.92356, -66.06703), (48.92510, -66.06300)],
        "labels": [
            {"kind": "peak", "name": "Mont Ernest-Laforce", "ele": 820, "lat": 48.91893, "lon": -66.08142},
            {"kind": "peak", "name": "Mont Olivine", "ele": 670, "lat": 48.91189, "lon": -66.11414, "fit": False},
        ],
        "photos": [
            photo("Massifdeschicschocsdumonternestlaforce.jpg", "Jean-Philippe Caron", BY_SA_4),
            photo("Mont Olivine du mont Ernest Laforce.jpg", "Fralambert", BY_SA_4),
            photo("Orignal femelle.jpg", "Emmanuel Milou", BY_SA_2),
        ],
    },
    "bonaventure": {
        # Sépaq, Parc national de l'Île-Bonaventure-et-du-Rocher-Percé visitor guide 2026: Les Colonies, 6.6 km
        # return, 2 h, 135 m, intermediate, "the easiest and most direct route to the gannet colony"; start at the
        # island's service area. Boat crossing by private companies, not included in the park access fee; access
        # right sold at La Neigère, rue du Quai. About 110,000 northern gannets. Season May 31 – October 12, 2026
        # (sepaq.com search excerpts; the page itself answers 403).
        "region": "quebec", "area": "gaspesie", "slug": "ile-bonaventure", "published": TODAY,
        "park": "Parc national de l'Île-Bonaventure-et-du-Rocher-Percé", "province": "QC", "free": False,
        "geo": (48.49369, -64.14490),
        "route": [(48.50250, -64.17527), (48.50182, -64.17327), (48.50154, -64.17128), (48.49896, -64.16953),
                  (48.49902, -64.16621), (48.50013, -64.16508), (48.49877, -64.15932), (48.49606, -64.15327),
                  (48.49386, -64.14541), (48.49369, -64.14490)],
        "labels": [
            {"kind": "view", "name": "Colonie de fous de Bassan", "lat": 48.49369, "lon": -64.14490, "side": "end"},
            {"kind": "poi", "name": "Rocher Percé", "lat": 48.52374, "lon": -64.19867, "fit": False},
        ],
        "photos": [
            photo("Northern gannet colony – Île Bonaventure, QC – (2018-07-19).jpg", "Ryan Sharpe", BY_SA_4),
            photo("Northern gannet colony (7614107864).jpg", "Andrea Schaffer from Sydney, Australia", BY_2),
            photo("Île Bonaventure.jpg", "jacme31", BY_SA_2),
        ],
    },
    "sainteanne": {
        # Géoparc mondial UNESCO de Percé, trail map 2026 (geoparcdeperce.com/sentiers): Sentier des Belvédères,
        # 2.5 km, easy to intermediate; glass platform at 193 m, Table à Roland at 318 m on the summit.
        # No official gain or time: gain about 260 m (SRTM along the route, 52 to 316 m); time estimated.
        # Trails free; the platform ($15) and its shuttle ($11) are paid; dogs on a leash (geoparcdeperce.com).
        "region": "quebec", "area": "gaspesie", "slug": "mont-sainte-anne-perce", "published": TODAY,
        "park": "Géoparc mondial UNESCO de Percé", "province": "QC", "free": True, "geo": (48.52048, -64.23416),
        "route": [(48.52685, -64.22014), (48.52816, -64.22123), (48.52650, -64.22242), (48.52401, -64.22466),
                  (48.52332, -64.22703), (48.52376, -64.23191), (48.52204, -64.23311), (48.52089, -64.23384),
                  (48.52048, -64.23416)],
        "labels": [
            {"kind": "peak", "name": "Mont Sainte-Anne", "ele": 340, "lat": 48.52128, "lon": -64.23536},
            {"kind": "view", "name": "Plateforme vitrée", "lat": 48.52297, "lon": -64.22599},
            {"kind": "poi", "name": "Rocher Percé", "lat": 48.52374, "lon": -64.19867, "fit": False},
        ],
        "photos": [
            photo("Percé vu du mont Sainte-Anne.jpg", "Andrea Schaffer", BY_2),
            photo("Plateforme vitrée suspendue.jpg", "ChargerDecharger2026", CC0),
            photo("Mont Sainte-Anne above a parking lot in Percé, Quebec.jpg", "Z3lvs", CC0),
        ],
    },

    # Canada. Sources: Parks Canada trail pages and maps (fetched December 2026), BC Parks for Garibaldi.
    "agnes": {
        # parks.canada.ca Lake Louise area map, July 2026: 3.9 km one way, 495 m gain, 2.5–3 h return, moderate.
        "region": "canada", "area": "rockies", "slug": "lake-agnes", "published": TODAY,
        "park": "Banff National Park", "province": "AB", "free": False, "geo": (51.41641, -116.24421),
        "route": [(51.41745, -116.21935), (51.41649, -116.22948), (51.41644, -116.23743), (51.41641, -116.24421)],
        "labels": [
            {"kind": "poi", "name": "Lake Agnes Tea House", "lat": 51.41641, "lon": -116.24421, "dy": -24},
            {"kind": "peak", "name": "Big Beehive", "ele": 2270, "lat": 51.41444, "lon": -116.24348},
            {"kind": "peak", "name": "Little Beehive", "ele": 2173, "lat": 51.42113, "lon": -116.23744},
            {"kind": "water", "name": "Lake Agnes", "lat": 51.41490, "lon": -116.24771, "fit": False},
            {"kind": "water", "name": "Mirror Lake", "osm": "Mirror Lake"},
            {"kind": "water", "name": "Lake Louise", "osm": "Lake Louise"},
        ],
        "photos": [
            photo("Lake Agnes, Banff National Park, Canada (54881458499).jpg", "Christoph Strässler", BY_SA_4),
            photo("Lake Louise from the Lake Agnes Trail.jpg", "Pete Klosterman", BY_2),
            photo("Lake Agnes Tea House (15464773570).jpg", "Wilson Hui", BY_2),
        ],
    },
    "wilcox": {
        # parks.canada.ca Jasper, Glaciers and icefields trails: 8 km return to the pass (2.4 km to the first
        # viewpoint), 390 m, 2–3 h, moderate; trailhead at the Wilcox Creek campground road.
        "region": "canada", "area": "rockies", "slug": "wilcox-pass", "published": TODAY,
        "park": "Jasper National Park", "province": "AB", "free": False, "geo": (52.23993, -117.22014),
        "route": [(52.21821, -117.18498), (52.22261, -117.19827), (52.22748, -117.20318), (52.23386, -117.21005),
                  (52.23993, -117.22014)],
        "labels": [
            {"kind": "view", "name": "First viewpoint", "lat": 52.22261, "lon": -117.19827, "label": False},
            {"kind": "peak", "name": "Mount Wilcox", "osm": "Mount Wilcox"},
            {"kind": "peak", "name": "Nigel Peak", "osm": "Nigel Peak"},
            {"kind": "water", "name": "Wilcox Lake", "osm": "Wilcox Lake"},
        ],
        "photos": [
            photo("20130630 30 Wilcox Pass Trail (11659532956).jpg", "David Wilson", BY_2),
            photo("Athabasca glacier from a ridge near Wilcox pass (1976904089).jpg", "KimonBerlin", BY_SA_2),
            photo("Bighorn near Wilcox pass (1977702644).jpg", "KimonBerlin", BY_SA_2),
        ],
    },
    "garibaldi": {
        # bcparks.ca Garibaldi park, Black Tusk/Garibaldi Lake area and trail information (May 2026):
        # 9 km one way to the lake; 770 m to the junction then 130 m more. Free day-use pass on weekends.
        "region": "canada", "area": "bc", "slug": "garibaldi-lake", "published": TODAY,
        "park": "Garibaldi Provincial Park", "province": "BC", "free": True, "geo": (49.94468, -123.05486),
        "route": [(49.95736, -123.12003), (49.95125, -123.09553), (49.94734, -123.08413), (49.94552, -123.07062),
                  (49.94468, -123.05486)],
        "labels": [
            {"kind": "water", "name": "Garibaldi Lake", "osm": "Garibaldi Lake"},
            {"kind": "water", "name": "Lesser Garibaldi Lake", "osm": "Lesser Garibaldi Lake"},
            {"kind": "water", "name": "Barrier Lake", "osm": "Barrier Lake"},
            {"kind": "peak", "name": "Mount Price", "osm": "Mount Price"},
            {"kind": "peak", "name": "Clinker Peak", "osm": "Clinker Peak"},
        ],
        "photos": [
            photo("Mountains seen from Garibaldi Lake (Unsplash).jpg", "Bryce Evans", CC0),
            photo("Garibaldi Lake 2019.jpg", "Oleg Mayorov", BY_SA_4),
            photo("Garibaldi Lake BC.jpg", "Andysonic777", BY_SA_3),
        ],
    },
    "grotto": {
        # parks.canada.ca Bruce Peninsula trails: Georgian Bay – Marr Lake trail to Indian Head Cove and the
        # Grotto, 3 km, 3 h, moderate to difficult; parking reservation May 1 to October 31.
        "region": "canada", "area": "ontario", "slug": "the-grotto", "published": TODAY, "loop": True, "pad": 170,
        "park": "Bruce Peninsula National Park", "province": "ON", "free": False, "geo": (45.24509, -81.52399),
        "route": [(45.23592, -81.52471), (45.24095, -81.52304), (45.24506, -81.52146), (45.24480, -81.52275),
                  (45.24509, -81.52399), (45.24394, -81.52817), (45.24130, -81.52920), (45.23592, -81.52471)],
        "labels": [
            {"kind": "view", "name": "The Grotto", "lat": 45.24509, "lon": -81.52399},
            {"kind": "poi", "name": "Indian Head Cove", "lat": 45.24480, "lon": -81.52275, "dy": 26},
            {"kind": "view", "name": "Halfway Rock Point", "lat": 45.24556, "lon": -81.52179},
            {"kind": "water", "name": "Marr Lake", "osm": "Marr Lake"},
            {"kind": "water", "name": "Horse Lake", "osm": "Horse Lake"},
            {"kind": "water", "name": "Georgian Bay", "lat": 45.2500, "lon": -81.5200, "fit": False},
        ],
        "photos": [
            photo("Indian Head Cove, Bruce National Park, May 2018.jpg", "Jaimie Snelgrove", BY_SA_4),
            photo("20170626 Bruce Peninsula Park Grotto.jpg", "Kingslee13", BY_SA_4),
            photo("Bruce Peninsula National Park – The Grotto–Ontario (1).jpg", "Mhsheikholeslami", BY_SA_4),
        ],
    },
    "skyline": {
        # parks.canada.ca Cape Breton Highlands, Skyline: 6.5 km return or 8.2 km loop, 2–3 h, easy;
        # 290–405 m; timed parking reservation June 26 to October 25, 2026; no dogs.
        "region": "canada", "area": "atlantic", "slug": "skyline-trail", "published": TODAY,
        "park": "Cape Breton Highlands National Park", "province": "NS", "free": False, "geo": (46.74769, -60.91101),
        "route": [(46.73769, -60.88038), (46.74366, -60.88046), (46.74853, -60.89460), (46.75058, -60.89941),
                  (46.74987, -60.90720), (46.74769, -60.91101)],
        "labels": [
            {"kind": "view", "name": "Skyline headland", "lat": 46.74769, "lon": -60.91101, "label": False},
            {"kind": "water", "name": "Gulf of St. Lawrence", "lat": 46.7560, "lon": -60.9250, "fit": False},
            {"kind": "water", "name": "French Lake", "osm": "French Lake"},
        ],
        "photos": [
            photo("Skyline Trail on the Cabot Trail - Cape Breton Highlands National Park (22742668662).jpg", "Tony Webster", BY_SA_2),
            photo("Skyline-Trail-ns-boardwalk.jpg", "Ericbodden", BY_SA_3),
            photo("Cabot Trail (6309475638).jpg", "Chris M Morris", BY_2),
        ],
    },
    "grosmorne": {
        # parks.canada.ca Gros Morne, Gros Morne Mountain: 17 km return, 1,000 m, 6–8.5 h, difficult; summit
        # 806 m; summit trail closed May 1 to June 27; loop clockwise, up the gully and down Ferry Gulch.
        "region": "canada", "area": "atlantic", "slug": "gros-morne-mountain", "published": TODAY, "loop": True,
        "profile": "shortest",  # hiking-mountain avoids the scree gully (sac_scale=alpine_hiking)
        "park": "Gros Morne National Park", "province": "NL", "free": False, "geo": (49.59401, -57.78388),
        "route": [(49.56578, -57.83225), (49.57935, -57.80298), (49.58293, -57.79696), (49.58722, -57.79580),
                  (49.59406, -57.78408), (49.60060, -57.77988), (49.59365, -57.77231), (49.58293, -57.79696),
                  (49.57935, -57.80298), (49.56578, -57.83225)],
        "labels": [
            {"kind": "peak", "name": "Gros Morne", "ele": 806, "lat": 49.59401, "lon": -57.78388},
            {"kind": "view", "name": "Ten Mile Pond Lookout", "lat": 49.60050, "lon": -57.78110},
            {"kind": "water", "name": "Ten Mile Pond", "osm": "Ten Mile Pond"},
        ],
        "photos": [
            photo("2015-08-18 SAM 6610.jpg", "Sgagnon90", BY_SA_4),
            photo("Gros Morne Mountain, Newfoundland (14588656563).jpg", "Larry from Charlottetown", BY_2),
            photo("View hiking Gros Morne Mountain.jpg", "BlueDrury", BY_SA_4),
        ],
    },

    "johnston": {
        # parks.canada.ca Banff, Hiking (randonnee-hiking page, fetched Dec. 2026): Johnston Canyon Trail, easy;
        # to the Lower Falls 1.1 km one way, 85 m gain, 1 h return; to the Upper Falls 2.4 km one way, 215 m gain,
        # 125 m loss, 2 h return; Upper Falls 30 m high, top-of-falls viewpoint 265 m further. Ink Pots Trail:
        # 5.5 km one way, 425 m gain, 215 m loss, 4 h return. Trailhead: Johnston Canyon day-use area, Bow Valley
        # Parkway, 25 km NW of Banff; Roam Route 9 in summer. Closure: trail, P1 parking and washrooms closed for rock
        # slope remediation from October 13 to December 16, 2026 (Banff bulletin); Upper Falls and Ink Pots still
        # reachable from the Moose Meadows trailhead. BRouter: 2.6 km to the Upper Falls (+8 %).
        "region": "canada", "area": "rockies", "slug": "johnston-canyon", "published": TODAY,
        "park": "Banff National Park", "province": "AB", "free": False, "geo": (51.26186, -115.83129),
        "route": [(51.24600, -115.84060), (51.25088, -115.83798), (51.25469, -115.83729), (51.25622, -115.83616),
                  (51.26069, -115.83101), (51.26153, -115.83063), (51.26186, -115.83129)],
        "labels": [
            {"kind": "view", "name": "Upper Falls", "lat": 51.26186, "lon": -115.83129, "side": "end"},
            {"kind": "view", "name": "Lower Falls", "lat": 51.25486, "lon": -115.83732},
            {"kind": "poi", "name": "Ink Pots", "lat": 51.27831, "lon": -115.82355, "fit": False},
        ],
        "photos": [
            photo("Upper Falls, Johnston Canyon, view from platform 20240822 2.jpg", "DXR", BY_SA_4),
            photo("Johnston Canyon trip Alberta Aug 2013 (9592835013).jpg", "Thank you for visiting my page", BY_2),
            photo("Johnston Canyon, Banff National Park, Alberta, 2025-07-12 12.jpg", "Chris Woodrich", BY_SA_4),
        ],
    },
    "haling": {
        # albertaparks.ca Kananaskis Country trail report "Ha Ling" (updated Aug. 8, 2026): 3.5 km to the saddle,
        # 3.9 km to the summit, 810 m; maintained to the saddle, the last 400 m and 103 m on an unmaintained trail
        # over loose rock. Alberta Parks Ha Ling tear sheet (Oct. 2019): summit 2474 m (same in OSM), start at the
        # Goat Creek parking. Travel Alberta: 7.8 km return, year-round, microspikes in winter. No official time
        # or difficulty: "about 4 to 5 h" and "Difficult" are estimates (third-party guides give 3.5 to 5 h).
        # Kananaskis Conservation Pass (alberta.ca): $15/day, $90/year per vehicle. BRouter: 3.9 km (0 %).
        "region": "canada", "area": "rockies", "slug": "ha-ling-peak", "published": TODAY,
        "park": "Bow Valley Wildland Provincial Park", "province": "AB", "free": False, "geo": (51.06428, -115.39949),
        "route": [(51.06215, -115.41810), (51.06071, -115.41715), (51.05690, -115.41617), (51.05980, -115.41374),
                  (51.06001, -115.40977), (51.06380, -115.40834), (51.06090, -115.40244), (51.06263, -115.40010),
                  (51.06428, -115.39949)],
        "labels": [
            {"kind": "peak", "name": "Ha Ling Peak", "ele": 2474, "lat": 51.06428, "lon": -115.39949},
            {"kind": "peak", "name": "Miner's Peak", "ele": 2450, "lat": 51.05931, "lon": -115.39424},
            {"kind": "peak", "name": "Mount Lawrence Grassi", "ele": 2682, "lat": 51.05380, "lon": -115.39092, "fit": False},
            {"kind": "water", "name": "Whitemans Pond", "osm": "Whitemans Pond"},
        ],
        "photos": [
            photo("Ha Ling - panoramio (1).jpg", "Jack Borno", BY_SA_3),
            photo("Canmore & Fairholme Range seen from Ha Ling Peak.jpg", "Khoshhat", BY_SA_4),
            photo("Ha ling and rundle.jpg", "Khoshhat", BY_SA_4),
        ],
    },
    "fivelakes": {
        # parks.canada.ca Jasper, Day hiking "South of town" and 2026 trail map (fetched Dec. 2026): trails rebuilt
        # after the July 2024 wildfire and reopened in 2026 (Jasper recovery page). Wetland Way 1.8 km return, easy;
        # Emerald Loop (Emerald Circuit on the map) 5.4 km loop, moderate, past all five lakes and the Red Chairs;
        # Valley Loop 7.7 km loop, moderate. Trailhead P15, 9 km south of Jasper on the Icefields Parkway. Day-hiking
        # table: elevation "TBD"; dogs yes. No official time or gain for the new loops: the old 4.6 km loop was
        # 66 m and 2 h (older Parks Canada table); BRouter/SRTM gives about 75 m. BRouter: 5.3 km loop (-2 %).
        # OSM still has parts of the old layout (trails 9, 9a, 9b); the route follows them where they match the map.
        "region": "canada", "area": "rockies", "slug": "valley-of-the-five-lakes", "published": TODAY, "loop": True,
        "park": "Jasper National Park", "province": "AB", "free": False, "geo": (52.81622, -118.00568),
        "route": [(52.80852, -118.02300), (52.81245, -118.01376), (52.81777, -118.01282), (52.81999, -118.01299),
                  (52.81804, -118.00880), (52.81642, -118.00548), (52.81505, -118.00300), (52.81455, -118.00639),
                  (52.81414, -118.00931), (52.81554, -118.01149), (52.81591, -118.01343), (52.81245, -118.01376),
                  (52.80852, -118.02300)],
        "labels": [
            {"kind": "view", "name": "Red Chairs", "lat": 52.81622, "lon": -118.00568},
            {"kind": "water", "name": "First Lake", "osm": "First Lake"},
            {"kind": "water", "name": "Fourth Lake", "osm": "Fourth Lake"},
            {"kind": "water", "name": "Fifth Lake", "osm": "Fifth Lake"},
        ],
        "photos": [
            photo("Valley of Five Lakes (9826528935).jpg", "Gary", BY_SA_2),
            photo("Valley of Five Lakes.jpg", "NingChien", BY_SA_4),
            photo("Fifth Lake, Jasper, AB (15711137837).jpg", "PiConsti", BY_SA_2),
        ],
    },
    "sixglaciers": {
        # parks.canada.ca Banff, Hiking, Lake Louise moderate trails (fetched Dec. 2026): Plain of Six Glaciers Trail,
        # 5.9 km one way, 595 m gain, 250 m loss, 4 h return, from the Lake Louise lakeshore parking (paid; Parks
        # Canada shuttle, Roam 8X); tea house (seasonal); with Lake Agnes via the Highline Trail, a 14.3 km loop,
        # 5 h. Moderate trails "exposed to avalanche hazard, travel not recommended from mid-October to mid-June".
        # BRouter: 5.7 km from the shore in front of the Chateau to the tea house (-3 %); the viewpoint at the end
        # of the trail is about 1.3 km further (OSM).
        "region": "canada", "area": "rockies", "slug": "plain-of-six-glaciers", "published": TODAY,
        "park": "Banff National Park", "province": "AB", "free": False, "geo": (51.39353, -116.27286),
        "route": [(51.41666, -116.21609), (51.41738, -116.22269), (51.41608, -116.22626), (51.41167, -116.23460),
                  (51.40820, -116.23948), (51.40338, -116.24443), (51.40154, -116.25208), (51.39875, -116.26149),
                  (51.39403, -116.26733), (51.39353, -116.27286)],
        "labels": [
            {"kind": "poi", "name": "Plain of Six Glaciers Tea House", "lat": 51.39353, "lon": -116.27286},
            {"kind": "view", "name": "Six Glaciers viewpoint", "lat": 51.38646, "lon": -116.28504, "fit": False},
            {"kind": "peak", "name": "Mount Victoria", "ele": 3467, "lat": 51.37749, "lon": -116.30773, "fit": False},
            {"kind": "peak", "name": "Mount Lefroy", "ele": 3423, "lat": 51.36179, "lon": -116.27996, "fit": False},
            {"kind": "water", "name": "Lake Louise", "osm": "Lake Louise"},
        ],
        "photos": [
            photo("Plain of the Six Glaciers.jpg", "Florian Fuchs", ("CC BY 3.0", "https://creativecommons.org/licenses/by/3.0")),
            photo("Plain of 6 Glaciers.jpg", "LPeezy", BY_SA_4),
            photo("Plain of Six Glaciers Teahouse.jpg", "Florian Fuchs", ("CC BY 3.0", "https://creativecommons.org/licenses/by/3.0")),
        ],
    },

    "joffre": {
        # BC Parks trail map (joffre_lakes_trail_map, bcparks.ca): 4.7 km one way to the Upper Lake campground,
        # 490 m gain, 3.5 h one way; trail easy to the lower lake, medium, then strenuous below the upper lake.
        # bcparks.ca park page: about 400 m from the parking lot to Upper Joffre Lake (conflict with the map's 490 m;
        # the map figure is used); no dogs; no parking on Highway 99. news.gov.bc.ca 2026ENV0022: free trail pass
        # per person May 11 – Oct 25, 2026; park closed June 20–27 and Sept 8–30, 2026 (dates disputed by the Lil̓wat).
        "region": "canada", "area": "bc", "slug": "joffre-lakes", "published": TODAY,
        "park": "Pipi7íyekw/Joffre Lakes Park", "province": "BC", "free": True, "geo": (50.34402, -122.47730),
        "route": [(50.36982, -122.50046), (50.36742, -122.49950), (50.36286, -122.49476), (50.35618, -122.48824),
                  (50.35262, -122.48243), (50.35009, -122.47827), (50.34774, -122.48054), (50.34402, -122.47730)],
        "labels": [
            {"kind": "water", "name": "Upper Joffre Lake", "osm": "Upper Joffre Lake"},
            {"kind": "water", "name": "Middle Joffre Lake", "osm": "Middle Joffre Lake"},
            {"kind": "water", "name": "Lower Joffre Lake", "osm": "Lower Joffre Lake"},
            {"kind": "peak", "name": "Slalok Mountain", "ele": 2653, "lat": 50.32756, "lon": -122.47309, "fit": False},
            {"kind": "peak", "name": "Mount Matier", "ele": 2783, "lat": 50.32611, "lon": -122.44280, "fit": False},
        ],
        "photos": [
            photo("Upper Joffre Lake - British Columbia, Canada.jpg", "Giuseppe Milo", BY_2),
            photo("Joffre Lakes Provincial Park.jpg", "CastleTK", BY_SA_4),
            photo("Middle Joffre Lake Nicolas May.jpg", "Nicolas May", BY_SA_4),
        ],
    },
    "chief": {
        # bcparks.ca Stawamus Chief park page: First Peak 1.5 km, 540 m; Second Peak 1.7 km, 590 m; Third Peak 1.8 km,
        # 630 m (one way); "steep and difficult climb"; pets leashed except on the Chief Peaks Trail; illegally
        # parked vehicles towed; no day-use pass. BC Parks brochure map (2009): summits 610, 655 and 702 m.
        # No official time: 3–5 h return estimated from Explore Squamish (tourism office, 2–4 h First Peak, 4–5 h Second).
        "region": "canada", "area": "bc", "slug": "stawamus-chief", "published": TODAY,
        "park": "Stawamus Chief Provincial Park", "province": "BC", "free": True, "geo": (49.68438, -123.14162),
        "route": [(49.67959, -123.15465), (49.67676, -123.15365), (49.67610, -123.15055), (49.67723, -123.14756),
                  (49.67887, -123.14627), (49.68070, -123.14464), (49.68310, -123.14350), (49.68438, -123.14162)],
        "labels": [
            {"kind": "peak", "name": "Second Peak", "ele": 655, "lat": 49.68438, "lon": -123.14162, "side": "end"},
            {"kind": "peak", "name": "First Peak", "ele": 610, "lat": 49.68279, "lon": -123.14412},
            {"kind": "peak", "name": "Third Peak", "ele": 702, "lat": 49.68583, "lon": -123.13517},
            {"kind": "water", "name": "Howe Sound", "lat": 49.6790, "lon": -123.1700, "fit": False},
        ],
        "photos": [
            photo("Stawamus Chief Provincial Park, BC (DSCF7644).jpg", "Trougnouf (Benoit Brummer)", ("CC BY 4.0", "https://creativecommons.org/licenses/by/4.0")),
            photo("Stawamus Chief Provincial Park, BC (DSCF7743).jpg", "Trougnouf (Benoit Brummer)", ("CC BY 4.0", "https://creativecommons.org/licenses/by/4.0")),
            photo("Stawamus Chief Provincial Park, BC (DSCF7818).jpg", "Trougnouf (Benoit Brummer)", ("CC BY 4.0", "https://creativecommons.org/licenses/by/4.0")),
        ],
    },
    "grind": {
        # metrovancouver.org current conditions, Grouse Grind: about 2.5 km, from 300 m to 1,100 m, 2–2.5 h for
        # people with good fitness, difficult; no dogs; no downhill hiking (gondola, fee, or BCMC route 2.9 km);
        # no toilets; AEDs at markers 10/40, 20/40, 30/40; closed in winter and for spring/fall maintenance.
        # grousemountain.com Grind FAQ: 2.5 km, 800 m, 2,830 steps, no fee to climb, download $20 adult / $10
        # child 5–12 online. 2026 reopening April 21, 7 a.m.–6 p.m. (Metro Vancouver, via North Shore Daily Post).
        "region": "canada", "area": "bc", "slug": "grouse-grind", "published": TODAY,
        "park": "Grouse Mountain Regional Park", "province": "BC", "free": True, "geo": (49.37928, -123.08334),
        "route": [(49.37109, -123.09820), (49.37081, -123.09530), (49.37274, -123.09164), (49.37352, -123.09103),
                  (49.37705, -123.08699), (49.37829, -123.08385), (49.37897, -123.08330)],
        "labels": [
            {"kind": "poi", "name": "Peak Chalet", "lat": 49.37928, "lon": -123.08334, "side": "end"},
            {"kind": "peak", "name": "Grouse Mountain", "ele": 1231, "lat": 49.38623, "lon": -123.07608},
            {"kind": "water", "name": "Blue Grouse Lake", "osm": "Blue Grouse Lake"},
        ],
        "photos": [
            photo("Atop Grouse Mountain in Vancouver BC - spectacular view down on the City & Harbour - (18914382855).jpg", "Murray Foubister", BY_SA_2),
            photo("Grouse grind steps.jpg", "Exien", ("Public domain", "https://creativecommons.org/publicdomain/mark/1.0/")),
            photo("Grouse Grind.JPG", "Sword Fern", BY_SA_3),
        ],
    },
    "lionshead": {
        # No official distance, gain or time. Route computed: about 3.6 km one way from the McCurdy Drive lot
        # (BRouter on OSM), SRTM gain about 60 m. Time estimated (10Adventures: about 1 h to the lookout).
        # northbrucepeninsula.ca/parking: McCurdy lot reservation May 15 – Oct 15, $20 for 4 h or $30 a day, 24 h
        # ahead; Lion's Head Arena $3/h or $15/day; free shuttle July 3 – Sept 7, Fri–Sun and holidays, 10 a.m.–6 p.m.
        "region": "canada", "area": "ontario", "slug": "lions-head", "published": TODAY,
        "park": "Lion’s Head Provincial Nature Reserve", "province": "ON", "free": True, "geo": (45.00511, -81.22714),
        "route": [(44.99004, -81.24229), (44.98957, -81.24194), (44.98961, -81.23238), (44.99768, -81.22825),
                  (45.00028, -81.22946), (45.00511, -81.22714)],
        "labels": [
            {"kind": "view", "name": "Lion’s Head Lookout", "lat": 45.00511, "lon": -81.22714, "side": "end"},
            {"kind": "poi", "name": "Potholes", "lat": 44.99827, "lon": -81.22799},
            {"kind": "water", "name": "Isthmus Bay", "lat": 44.99622, "lon": -81.24568},
            {"kind": "water", "name": "McKay’s Harbour", "lat": 45.00577, "lon": -81.21243, "fit": False},
        ],
        "photos": [
            photo("Lion's Head PP.jpg", "The Cosmonaut", ("CC BY-SA 2.5 CA", "https://creativecommons.org/licenses/by-sa/2.5/ca/")),
            photo("Lion's Head July 2016.jpg", "HZep22", BY_SA_4),
            photo("DSC 02242 Lion's Head 2.jpg", "MBi", BY_SA_4),
        ],
    },
    "crack": {
        # ontarioparks.ca Killarney activities: The Crack, 6 km (4 hour), difficult. Ontario Parks blog (Oct. 2025):
        # about 4 h return for experienced hikers, Killarney's most difficult trail; trailhead lot 7 km east of the
        # George Lake permit office; daily vehicle permit specific to this lot ($18 in 2025), reservable 5 days
        # ahead from 7 a.m.; no roadside parking; dogs on a 2 m leash; back an hour before dark.
        # Conflict: the OSM trail is about 3.9 km one way (BRouter), i.e. nearly 8 km return; Wikipedia says 7.5 km.
        # No official gain: about 140 m one way from SRTM.
        "region": "canada", "area": "ontario", "slug": "the-crack-killarney", "published": TODAY,
        "park": "Killarney Provincial Park", "province": "ON", "free": False, "geo": (46.06148, -81.34816),
        "route": [(46.04375, -81.32502), (46.04401, -81.32431), (46.04402, -81.33186), (46.04665, -81.34041),
                  (46.04917, -81.34130), (46.05200, -81.34303), (46.05649, -81.34256), (46.06148, -81.34816)],
        "labels": [
            {"kind": "view", "name": "The Crack", "lat": 46.06148, "lon": -81.34816, "side": "end"},
            {"kind": "water", "name": "Killarney Lake", "osm": "Killarney Lake"},
            {"kind": "water", "name": "Kakakise Lake", "osm": "Kakakise Lake"},
            {"kind": "water", "name": "Freeland Lake", "osm": "Freeland Lake"},
        ],
        "photos": [
            photo("Top view of Killarney from the Crack terminus JQ6DCcUfBgA.jpg", "Jason Wong", BY_SA_4),
            photo("The crack.jpg", "Mrspaceweb", BY_SA_4),
            photo("Killarney Provincial Park-The Crack Trail-The Crack-Crevice-Ontario-20211009.jpg", "Mhsheikholeslami", BY_SA_4),
        ],
    },

    # Saskatchewan, Manitoba, New Brunswick, Prince Edward Island: Parks Canada trail pages (fetched December 2026).
    "seventymile": {
        # parks.canada.ca Grasslands, 70 Mile Butte trail page (modified Sept. 2023) and 2024 trail guide: 2 km loop,
        # 1 to 2 h, difficult; branches from the Eagle Butte Trail; "well-graded with short, steep sections and
        # switch-backs"; muddy after rain. Parks Canada prairie hikes article: 4.1 km (from the parking, with the
        # Eagle Butte approach; OSM about 3.9 km), 1.5 h. No official elevation gain (SRTM: about 823 m at the
        # trailhead, 918 m on top). Rattlesnakes, bison at 100 m, 4 L of water a day, little cell service; daily
        # admission; dogs on leash. Conditions report, Dec. 3, 2026: variable winter conditions.
        "region": "canada", "area": "prairies", "slug": "70-mile-butte", "published": TODAY, "loop": True, "pad": 170,
        "park": "Grasslands National Park", "province": "SK", "free": False, "geo": (49.19629, -107.65186),
        "route": [(49.20414, -107.66529), (49.20232, -107.66205), (49.20079, -107.66014), (49.19943, -107.65701),
                  (49.19844, -107.65018), (49.19629, -107.65186), (49.19587, -107.65590), (49.19943, -107.65701),
                  (49.20079, -107.66014), (49.20232, -107.66205), (49.20414, -107.66529)],
        "labels": [
            {"kind": "peak", "name": "70 Mile Butte", "lat": 49.19629, "lon": -107.65186},
            {"kind": "poi", "name": "Eagle Butte trailhead", "lat": 49.20414, "lon": -107.66529},
            {"kind": "water", "name": "Frenchman River", "lat": 49.18690, "lon": -107.67126, "fit": False},
        ],
        "photos": [
            photo("Hills of Grasslands National Park.jpg", "Hirgax", BY_SA_4),
            photo("Slopes of Grasslands National Park.jpg", "Hirgax", BY_SA_4),
            photo("Butte in Grasslands National Park.jpg", "Hirgax", BY_SA_4),
        ],
    },
    "gorgecreek": {
        # parks.canada.ca Riding Mountain summer trail guide: Gorge Creek, difficult, 6.4 km; "not a loop and
        # without connections to other trails"; most people leave a car at Birches, at the base of the escarpment,
        # and walk uphill first; no bikes. Parks Canada "best hiking in the Canadian Prairies" (June 2026): 6.4 km
        # one way, 2 h. The 2026 visitor guide and OSM give 5.5 km one way. No official elevation gain (Copernicus
        # DEM: 448 m at Birches, about 700 m at Dead Ox). Bears: bear spray; ticks April to November; dogs on leash.
        "region": "canada", "area": "prairies", "slug": "gorge-creek", "published": TODAY,
        "park": "Riding Mountain National Park", "province": "MB", "free": False, "geo": (50.67343, -99.62124),
        "route": [(50.68368, -99.56051), (50.68221, -99.57021), (50.67926, -99.58043), (50.67659, -99.59105),
                  (50.67438, -99.60086), (50.67507, -99.61204), (50.67343, -99.62124)],
        "labels": [
            {"kind": "poi", "name": "Birches", "lat": 50.68367, "lon": -99.55977, "side": "end"},
            {"kind": "poi", "name": "Dead Ox", "lat": 50.67314, "lon": -99.62152},
            {"kind": "view", "name": "Viewpoint", "lat": 50.67872, "lon": -99.58331, "label": False},
            {"kind": "water", "name": "McKinnon Lake", "lat": 50.66647, "lon": -99.63895, "fit": False},
        ],
        "photos": [
            photo("Escarpment to prairie sea - RMNP.jpg", "Krazytea", BY_SA_4),
            photo("Gorge Creek trail RMNP.jpg", "Krazytea", BY_SA_4),
            dict(photo("Overlooking farmland from the Manitoba Escarpment in Riding Mountain National Park in Manitoba, Canada. (37638852151).jpg", "Rob Swystun", BY_2), crop=3 / 2),
        ],
    },
    "dickson": {
        # parks.canada.ca Fundy, Dickson Falls trail page (modified Aug. 2025): 1.5 km loop, 30 min (the trail list
        # says 30 to 45 min), moderate (some elevation gain with short steep sections); boardwalk and stairs,
        # tumbling cascades; "the most popular trail in the park". No official elevation gain. Starts at the
        # lookout on Point Wolfe Road (OSM). Trail condition report: closed for the season, Dec. 10, 2026. Park open
        # year-round; daily admission; dogs on leash on the trails. OSM long loop about 1.4 km.
        "region": "canada", "area": "atlantic", "slug": "dickson-falls", "published": TODAY, "loop": True, "pad": 170,
        "park": "Fundy National Park", "province": "NB", "free": False, "geo": (45.58539, -64.97262),
        "route": [(45.58708, -64.97403), (45.58670, -64.97301), (45.58609, -64.97155), (45.58537, -64.97272),
                  (45.58470, -64.97311), (45.58438, -64.97404), (45.58625, -64.97500), (45.58708, -64.97403)],
        "labels": [
            {"kind": "view", "name": "Dickson Falls", "lat": 45.58539, "lon": -64.97262},
            {"kind": "view", "name": "Lookout", "lat": 45.58712, "lon": -64.97381},
            {"kind": "poi", "name": "Hells Kitchen", "lat": 45.58679, "lon": -64.97184, "fit": False},
        ],
        "photos": [
            photo("Fundy National Park of Canada 10.jpg", "Danielle Langlois", BY_SA_3),
            dict(photo("Dickson Falls Trailhead Lookout - Fundy National Park, New Brunswick (38488845580).jpg", "James Mann", BY_2), crop=16 / 9),
            photo("Fundy National Park of Canada 9.jpg", "Danielle Langlois", BY_SA_3),
        ],
    },
    "greenwich": {
        # parks.canada.ca PEI National Park, Greenwich Dunes trail page (modified Feb. 2024): 4.6 km, moderate;
        # packed gravel, flat with gently rolling sections, stairs and steep sections over the dune. The trail page
        # says "one way", but the trail list and the 2024 brochure say return, and the OSM trail is 2.2 km one
        # way: 4.6 km return. No official time or elevation gain. Trailhead 61 Greenwich Road (Route 313).
        # Greenwich trails May 15 - Sept. 30, not maintained Thanksgiving to Victoria Day; road and parking work
        # from Oct. 19 to about Dec. 2026. Dogs on 3 m leash on trails, banned from beaches April 1 - Oct. 15.
        "region": "canada", "area": "atlantic", "slug": "greenwich-dunes", "published": TODAY,
        "park": "Prince Edward Island National Park", "province": "PE", "free": False, "geo": (46.44918, -62.71409),
        "route": [(46.44349, -62.69409), (46.44201, -62.69473), (46.44290, -62.69947), (46.44369, -62.70666),
                  (46.44536, -62.70731), (46.44767, -62.70882), (46.44821, -62.71155), (46.44918, -62.71409)],
        "labels": [
            {"kind": "poi", "name": "Floating boardwalk", "lat": 46.44767, "lon": -62.70882},
            {"kind": "poi", "name": "Parabolic dunes", "lat": 46.44960, "lon": -62.71550},
            {"kind": "water", "name": "Gulf of St. Lawrence", "lat": 46.45300, "lon": -62.71500, "fit": False},
            {"kind": "water", "name": "St. Peters Bay", "lat": 46.43700, "lon": -62.71000, "fit": False},
        ],
        "photos": [
            photo("Winding boardwalk, Greenwich Dunes Trail, PEI (7909217210).jpg", "Larry from Charlottetown", BY_2),
            photo("Greenwich Dunes Trail, PEI (7606865444).jpg", "Larry from Charlottetown", BY_2),
            photo("Greenwich Dunes, PEI (14421827142).jpg", "Larry from Charlottetown", BY_2),
        ],
    },
}
