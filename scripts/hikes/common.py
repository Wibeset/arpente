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
    "albert": {"region": "quebec", "slug": "mont-albert", "existing": True, "photos": [{"size": (1200, 919)}]},
    "acropole": {"region": "quebec", "slug": "acropole-des-draveurs", "existing": True, "photos": [{"size": (1200, 800)}]},
    "statue": {"region": "quebec", "slug": "sentier-de-la-statue", "existing": True, "photos": [{"size": (1200, 900)}]},

    # Québec, added later. Figures from the Sépaq trail pages and visitor guides (sepaq.com, 2026).
    "jacquescartier": {
        # Sépaq: 8.2 km return, 465 m, 4 h, difficult; July 1 – September 30, 10 a.m. to 4 p.m., by shuttle only.
        "region": "quebec", "slug": "mont-jacques-cartier", "published": TODAY,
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
        "region": "quebec", "slug": "mont-du-lac-des-cygnes", "published": TODAY,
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
        "region": "quebec", "slug": "les-loups", "published": TODAY,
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
        "region": "quebec", "slug": "la-roche", "published": TODAY,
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
        "region": "quebec", "slug": "pic-champlain", "published": TODAY,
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

    # Canada. Sources: Parks Canada trail pages and maps (fetched December 2026), BC Parks for Garibaldi.
    "agnes": {
        # parks.canada.ca Lake Louise area map, July 2026: 3.9 km one way, 495 m gain, 2.5–3 h return, moderate.
        "region": "canada", "slug": "lake-agnes", "published": TODAY,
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
        "region": "canada", "slug": "wilcox-pass", "published": TODAY,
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
        "region": "canada", "slug": "garibaldi-lake", "published": TODAY,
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
        "region": "canada", "slug": "the-grotto", "published": TODAY, "loop": True, "pad": 170,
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
        "region": "canada", "slug": "skyline-trail", "published": TODAY,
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
        "region": "canada", "slug": "gros-morne-mountain", "published": TODAY, "loop": True,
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
}
