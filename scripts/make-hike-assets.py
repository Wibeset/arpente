#!/usr/bin/env python3
"""Draw the map, the elevation profile and the photos of each trail page.

For every hike in scripts/hikes/common.py (or only those named on the command line):

- the route is computed by BRouter (brouter.de, "hiking-mountain") on OpenStreetMap trails, through the
  waypoints of the hike; BRouter gives the elevations too (SRTM);
- water, rivers, roads and trails around it come from Overpass (OpenStreetMap), coastlines included;
- map.svg (1200×800) and profile.svg (1200×300) go to assets/hikes/<id>/, in the style of the first maps;
- photo-1..3.webp are Wikimedia Commons thumbnails, 1200 px wide, with photo-N-480.webp and
  photo-N-800.webp copies for srcset (needs cwebp and sips).

Downloads are cached in scripts/.cache/ (ignored by git). Run from anywhere:

    python3 scripts/make-hike-assets.py [id ...] [--no-photos]
"""
import hashlib
import json
import math
import subprocess
import sys
import time
import urllib.parse
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
CACHE = HERE / ".cache"
sys.path.insert(0, str(HERE / "hikes"))
from common import HIKES  # noqa: E402

UA = "arpente-site-builder/1.0 (static site maps)"
W, H = 1200, 800
BG, ACCENT, TEXT, WATER, WATER_TEXT = "#101112", "#8cc4a0", "#e1e1e1", "#1b3042", "#8fb0c8"
OVERPASS = ["https://maps.mail.ru/osm/tools/overpass/api/interpreter", "https://overpass-api.de/api/interpreter",
            "https://overpass.kumi.systems/api/interpreter"]
FONT = "Helvetica Neue, Helvetica, Arial, sans-serif"


# --- Downloads ------------------------------------------------------------------------------------

def fetch(url, data=None, binary=False):
    CACHE.mkdir(exist_ok=True)
    key = hashlib.sha1((url + (data or "")).encode()).hexdigest()
    path = CACHE / key
    if path.exists():
        raw = path.read_bytes()
    else:
        urls = OVERPASS if url == "overpass" else [url]
        for attempt in range(12):
            try:
                u = urls[attempt % len(urls)]
                req = urllib.request.Request(u, data=data.encode() if data else None, headers={"User-Agent": UA})
                with urllib.request.urlopen(req, timeout=180) as r:
                    raw = r.read()
                if not binary:
                    json.loads(raw)  # an error page is not cached
                break
            except Exception as e:  # Overpass is often busy: wait and try again.
                if attempt == 11:
                    raise
                print(f"  retry ({e})", file=sys.stderr)
                time.sleep(min(20 * (attempt + 1), 120))
        path.write_bytes(raw)
    return raw if binary else json.loads(raw)


def brouter(points, profile="hiking-mountain"):
    lonlats = "|".join(f"{lon:.6f},{lat:.6f}" for lat, lon in points)
    url = f"https://brouter.de/brouter?lonlats={lonlats}&profile={profile}&alternativeidx=0&format=geojson"
    feat = fetch(url)["features"][0]
    return [(c[1], c[0], c[2] if len(c) > 2 else None) for c in feat["geometry"]["coordinates"]]


def overpass(s, w, n, e):
    bbox = f"{s:.5f},{w:.5f},{n:.5f},{e:.5f}"
    q = f"""[out:json][timeout:180];
(
  way["natural"="water"]({bbox});
  relation["natural"="water"]({bbox});
  way["waterway"="riverbank"]({bbox});
  relation["waterway"="riverbank"]({bbox});
  way["natural"="coastline"]({bbox});
  way["waterway"~"^(river|stream|canal)$"]({bbox});
  way["highway"]({bbox});
);
out geom;"""
    return fetch("overpass", data="data=" + urllib.parse.quote(q))["elements"]


# --- Projection -----------------------------------------------------------------------------------

def merc(lat, lon):
    x = math.radians(lon) * 6378137
    y = math.log(math.tan(math.pi / 4 + math.radians(lat) / 2)) * 6378137
    return x, y


def unmerc(x, y):
    return math.degrees(2 * math.atan(math.exp(y / 6378137)) - math.pi / 2), math.degrees(x / 6378137)


class View:
    """Fits the route in the 1200×800 frame, with room for the labels, the scale and the north arrow."""

    def __init__(self, pts, pad=150, extra=()):
        xs, ys = zip(*(merc(la, lo) for la, lo in list(pts) + list(extra)))
        x0, x1, y0, y1 = min(xs), max(xs), min(ys), max(ys)
        self.k = min((W - 2 * pad) / max(x1 - x0, 1), (H - 2 * pad) / max(y1 - y0, 1))
        self.cx, self.cy = (x0 + x1) / 2, (y0 + y1) / 2
        lat0 = unmerc(self.cx, self.cy)[0]
        self.px_per_m = self.k / math.cos(math.radians(lat0))  # mercator stretch at this latitude

    def __call__(self, lat, lon):
        x, y = merc(lat, lon)
        return W / 2 + (x - self.cx) * self.k, H / 2 - (y - self.cy) * self.k

    def bbox(self, margin=80):
        (s, w), (n, e) = (unmerc(self.cx + (-W / 2 - margin) / self.k, self.cy + (-H / 2 - margin) / self.k),
                          unmerc(self.cx + (W / 2 + margin) / self.k, self.cy + (H / 2 + margin) / self.k))
        return s, w, n, e


# --- Geometry -------------------------------------------------------------------------------------

LO, HI_X, HI_Y = -40, W + 40, H + 40  # drawing is clipped a little outside the frame


def clip_poly(pts):
    """Sutherland–Hodgman against the enlarged frame: fine for filled shapes drawn even-odd."""
    def clip(pts, inside, cross):
        out = []
        for i, p in enumerate(pts):
            q = pts[i - 1]
            if inside(p):
                if not inside(q):
                    out.append(cross(q, p))
                out.append(p)
            elif inside(q):
                out.append(cross(q, p))
        return out

    def at_x(x):
        return lambda a, b: (x, a[1] + (b[1] - a[1]) * (x - a[0]) / (b[0] - a[0]))

    def at_y(y):
        return lambda a, b: (a[0] + (b[0] - a[0]) * (y - a[1]) / (b[1] - a[1]), y)

    for inside, cross in ((lambda p: p[0] >= LO, at_x(LO)), (lambda p: p[0] <= HI_X, at_x(HI_X)),
                          (lambda p: p[1] >= LO, at_y(LO)), (lambda p: p[1] <= HI_Y, at_y(HI_Y))):
        if not pts:
            break
        pts = clip(pts, inside, cross)
    return pts


def inside(p):
    return LO <= p[0] <= HI_X and LO <= p[1] <= HI_Y


def clip_line(pts):
    """Keeps the runs of a line that come into the frame, with one point beyond each end."""
    runs, run = [], []
    for i, p in enumerate(pts):
        near = inside(p) or (i > 0 and inside(pts[i - 1])) or (i + 1 < len(pts) and inside(pts[i + 1]))
        if near:
            run.append(p)
        elif run:
            runs.append(run)
            run = []
    if run:
        runs.append(run)
    return [r for r in runs if len(r) > 1]


def simplify(pts, tol):
    """Drops points closer than tol to the previous kept one (the drawing is integer pixels)."""
    out = [pts[0]]
    for p in pts[1:-1]:
        if abs(p[0] - out[-1][0]) + abs(p[1] - out[-1][1]) >= tol:
            out.append(p)
    out.append(pts[-1])
    return out


# Narrower copies of each photo, for phones and for the small cards (srcset).
VARIANTS = (480, 800)


def douglas_peucker(pts, eps=0.8):
    """Drops the points that stay within eps px of the line through their neighbours: invisible, much lighter."""
    if len(pts) < 3:
        return pts
    keep = [False] * len(pts)
    keep[0] = keep[-1] = True
    stack = [(0, len(pts) - 1)]
    while stack:
        a, b = stack.pop()
        (x1, y1), (x2, y2) = pts[a], pts[b]
        dx, dy = x2 - x1, y2 - y1
        length = math.hypot(dx, dy)
        far, at = 0, -1
        for i in range(a + 1, b):
            x, y = pts[i]
            dist = abs(dy * x - dx * y + x2 * y1 - y2 * x1) / length if length else math.hypot(x - x1, y - y1)
            if dist > far:
                far, at = dist, i
        if far > eps:
            keep[at] = True
            stack += [(a, at), (at, b)]
    return [p for p, k in zip(pts, keep) if k]


def path_rel(pts, closed=False):
    """A path of integer points in relative coordinates: "M10,20l3-2 4,1z" is shorter than absolute ones."""
    pts = douglas_peucker(pts)
    steps = " ".join(f"{x - px},{y - py}" for (px, py), (x, y) in zip(pts, pts[1:]))
    d = f"M{pts[0][0]},{pts[0][1]}" + ("l" + steps.replace(",-", "-").replace(" -", "-") if steps else "")
    return d + ("z" if closed else "")


def path_d(pts, closed=False, nd=0):
    f = (lambda v: f"{round(v)}") if nd == 0 else (lambda v: f"{v:.{nd}f}")
    d = "M" + "L".join(f"{f(x)},{f(y)}" for x, y in pts)
    return d + ("Z" if closed else "")


def join_ways(ways):
    """Joins way geometries (lists of (lat, lon)) end to end into rings or chains."""
    ways = [list(w) for w in ways if len(w) > 1]
    out = []
    while ways:
        cur = ways.pop()
        changed = True
        while changed and cur[0] != cur[-1]:
            changed = False
            for i, w in enumerate(ways):
                if w[0] == cur[-1]:
                    cur += w[1:]
                elif w[-1] == cur[-1]:
                    cur += w[::-1][1:]
                elif w[-1] == cur[0]:
                    cur = w[:-1] + cur
                elif w[0] == cur[0]:
                    cur = w[::-1][:-1] + cur
                else:
                    continue
                ways.pop(i)
                changed = True
                break
        out.append(cur)
    return out


def coast_polygons(chains, proj):
    """Sea polygons from coastline chains (land on the left): closes them along the frame edge."""
    rect = [(LO, LO), (HI_X, LO), (HI_X, HI_Y), (LO, HI_Y)]  # screen coordinates, clockwise on screen
    perim = 2 * (HI_X - LO) + 2 * (HI_Y - LO)

    def pos(p):  # distance along the frame, clockwise on screen from the top-left corner
        x, y = p
        if abs(y - LO) < 1e-6:
            return x - LO
        if abs(x - HI_X) < 1e-6:
            return (HI_X - LO) + (y - LO)
        if abs(y - HI_Y) < 1e-6:
            return (HI_X - LO) + (HI_Y - LO) + (HI_X - x)
        return 2 * (HI_X - LO) + (HI_Y - LO) + (HI_Y - y)

    def crossing(a, b):  # where the segment a(inside)→b(outside) leaves the frame
        t = 1.0
        for v0, v1, lim in ((a[0], b[0], LO), (a[0], b[0], HI_X), (a[1], b[1], LO), (a[1], b[1], HI_Y)):
            if v1 != v0:
                s = (lim - v0) / (v1 - v0)
                if 0 <= s < t:
                    t = s
        return (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t)

    closed, pieces = [], []
    for c in chains:
        pts = [proj(la, lo) for la, lo in c]
        if c[0] == c[-1]:
            if any(inside(p) for p in pts):
                closed.append(clip_poly(pts))
            continue
        run = []
        for i, p in enumerate(pts):
            if inside(p):
                if not run:
                    run = [crossing(p, pts[i - 1]) if i > 0 else p]
                run.append(p)
            elif run:
                run.append(crossing(run[-1], p))
                pieces.append(run)
                run = []
        if run:
            pieces.append(run)
    pieces = [p for p in pieces if pos_ok(p[0]) and pos_ok(p[-1])]
    polys = []
    if pieces:
        # Water is on the right of the coast; on screen (y down) that is the left of travel, so the
        # frame is walked clockwise on screen from where a piece leaves to where the next one enters.
        todo = list(pieces)
        while todo:
            ring = list(todo.pop(0))
            for _ in range(len(pieces) + 1):
                end = pos(ring[-1])
                # The next entry point going clockwise (increasing position) from end.
                cands = [(((pos(p[0]) - end) % perim), k) for k, p in enumerate(todo)]
                own = (pos(ring[0]) - end) % perim
                best = min(cands) if cands else None
                target = ring[0] if best is None or own <= best[0] else todo[best[1]][0]
                dist = own if target is ring[0] else best[0]
                # Corners passed on the way.
                corners = sorted(((pos(c) - end) % perim, c) for c in rect)
                ring += [c for d, c in corners if 0 < d < dist]
                if target is ring[0]:
                    break
                ring += todo.pop(best[1])
            polys.append(ring)
        polys += closed  # islands: holes in the sea, drawn even-odd
    elif closed:
        polys = [rect] + closed  # only islands in sight: the frame is sea
    return polys


def pos_ok(p):
    return (abs(p[0] - LO) < 1e-6 or abs(p[0] - HI_X) < 1e-6 or abs(p[1] - LO) < 1e-6 or abs(p[1] - HI_Y) < 1e-6)


# --- Drawing --------------------------------------------------------------------------------------

MAJOR = {"motorway", "trunk", "primary", "secondary", "tertiary", "motorway_link", "trunk_link", "primary_link",
         "secondary_link", "tertiary_link"}
MINOR = {"unclassified", "residential", "service", "living_street", "road", "track"}
TRAIL = {"path", "footway", "bridleway", "steps", "cycleway", "pedestrian"}


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def nice_step(length_m, target_px, px_per_m):
    for step in (100, 200, 250, 500, 1000, 2000, 5000, 10000):
        if step * px_per_m >= target_px:
            return step
    return 10000


def resolve_labels(hike, pts):
    """Labels given by OSM name only get their position (and elevation) from Overpass, near the route."""
    lats, lons = [p[0] for p in pts], [p[1] for p in pts]
    s, w, n, e = min(lats) - 0.08, min(lons) - 0.12, max(lats) + 0.08, max(lons) + 0.12
    for l in hike.get("labels", []):
        if "lat" in l:
            continue
        name = l.get("osm", l["name"]).replace('"', '\\"')
        q = f'[out:json][timeout:90];nwr["name"="{name}"]({s:.4f},{w:.4f},{n:.4f},{e:.4f});out center tags;'
        els = fetch("overpass", data="data=" + urllib.parse.quote(q))["elements"]
        if not els:
            print(f"  label not found: {l['name']}", file=sys.stderr)
            l["skip"] = True
            continue
        el = next((x for x in els if x["type"] == "node"), els[0])
        c = el if el["type"] == "node" else el["center"]
        l["lat"], l["lon"] = c["lat"], c["lon"]
        l.setdefault("fit", False)
        if l["kind"] == "peak" and "ele" not in l and el.get("tags", {}).get("ele"):
            l["ele"] = round(float(el["tags"]["ele"].split()[0].replace(",", ".")))


def draw_map(hike, route, out):
    pts = [(la, lo) for la, lo, _ in route]
    resolve_labels(hike, pts)
    hike["labels"] = [l for l in hike.get("labels", []) if not l.get("skip")]
    extra = [(l["lat"], l["lon"]) for l in hike.get("labels", []) if l.get("fit", True)]
    view = View(pts, pad=hike.get("pad", 150), extra=extra)
    proj = view
    elements = overpass(*view.bbox())

    water_polys, coast, rivers, streams, major, minor, trails = [], [], [], [], [], [], []
    for el in elements:
        tags = el.get("tags", {})
        if el["type"] == "way":
            geom = [(g["lat"], g["lon"]) for g in el.get("geometry", [])]
            if len(geom) < 2:
                continue
            if tags.get("natural") == "coastline":
                coast.append(geom)
            elif tags.get("natural") == "water" or tags.get("waterway") == "riverbank":
                if geom[0] == geom[-1]:
                    water_polys.append(geom)
            elif tags.get("waterway") in ("river", "canal"):
                rivers.append(geom)
            elif tags.get("waterway") == "stream":
                streams.append(geom)
            elif "highway" in tags:
                hw = tags["highway"]
                (major if hw in MAJOR else minor if hw in MINOR else trails if hw in TRAIL else []).append(geom)
        elif el["type"] == "relation":
            members = [[(g["lat"], g["lon"]) for g in m.get("geometry", [])]
                       for m in el.get("members", []) if m.get("type") == "way" and m.get("geometry")]
            water_polys += [r for r in join_ways(members) if len(r) > 3 and r[0] == r[-1]]

    def poly_paths(polys):
        out = []
        for poly in polys:
            p = clip_poly([proj(la, lo) for la, lo in poly])
            p = simplify([(round(x), round(y)) for x, y in p], 1) if p else p
            if len(p) > 2:
                out.append(f'<path d="{path_rel(p, closed=True)}"/>')
        return out

    def line_paths(lines, attr=""):
        """All the lines of one kind in a single path: they share their stroke, so they draw the same."""
        ds = []
        for line in lines:
            for run in clip_line([proj(la, lo) for la, lo in line]):
                run = simplify([(round(x), round(y)) for x, y in run], 1)
                if len(run) > 1:
                    ds.append(path_rel(run))
        return [f'<path d="{"".join(ds)}"{attr}/>'] if ds else []

    sea = []
    for poly in coast_polygons(join_ways(coast), proj):
        p = simplify([(round(x), round(y)) for x, y in poly], 1)
        if len(p) > 2:
            sea.append(f'<path d="{path_rel(p, closed=True)}"/>')

    svg = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
           f'font-family="{FONT}" font-size="19">',
           f'<style>.halo{{paint-order:stroke;stroke:{BG};stroke-width:5px;stroke-linejoin:round}}</style>',
           f'<rect width="{W}" height="{H}" fill="{BG}"/>',
           '<g fill="#15231a"></g>',
           f'<g fill="{WATER}" fill-rule="evenodd">' + "".join(sea + poly_paths(water_polys)) + "</g>",
           f'<g fill="none" stroke="{WATER}" stroke-linecap="round" stroke-linejoin="round">'
           + "".join(line_paths(rivers, ' stroke-width="5"') + line_paths(streams, ' stroke-width="1.6"')) + "</g>",
           '<g fill="none" stroke="#2c2d31" stroke-width="2" stroke-linecap="round">' + "".join(line_paths(minor)) + "</g>",
           '<g fill="none" stroke="#3b3c42" stroke-width="4" stroke-linecap="round">' + "".join(line_paths(major)) + "</g>",
           '<g fill="none" stroke="#4a4b52" stroke-width="1.6" stroke-dasharray="4 5" stroke-linecap="round">'
           + "".join(line_paths(trails)) + "</g>"]

    rp = simplify([proj(la, lo) for la, lo in pts], 1.5)
    d = path_d(rp, nd=1)
    svg.append(f'<path d="{d}" fill="none" stroke="{ACCENT}" stroke-opacity=".25" stroke-width="16" '
               'stroke-linecap="round" stroke-linejoin="round"/>')
    svg.append(f'<path d="{d}" fill="none" stroke="{ACCENT}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>')
    (sx, sy), (ex, ey) = rp[0], rp[-1]
    if not hike.get("loop"):
        svg.append(f'<circle cx="{ex:.1f}" cy="{ey:.1f}" r="8" fill="{BG}" stroke="{ACCENT}" stroke-width="4"/>')
    svg.append(f'<circle cx="{sx:.1f}" cy="{sy:.1f}" r="11" fill="{ACCENT}" stroke="{BG}" stroke-width="4"/>')

    labels = []
    for l in hike.get("labels", []):
        x, y = proj(l["lat"], l["lon"])
        if not (30 < x < W - 30 and 30 < y < H - 60):
            continue  # off the map
        name = l["name"] + (f' · {l["ele"]} m' if l.get("ele") else "")
        side = l.get("side") or ("end" if x > W - 330 else "start")
        dx = 14.5 if side == "start" else -14.5
        if l["kind"] == "peak":
            labels.append(f'<path d="M{round(x)},{round(y) - 9}l8,14h-16z" fill="{TEXT}"/>')
        elif l["kind"] == "view":
            labels.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="6" fill="none" stroke="{TEXT}" stroke-width="2.4"/>')
        if l.get("label") is False:
            continue
        ty = y + 5.3 + l.get("dy", 0)
        if l["kind"] == "water":
            labels.append(f'<text x="{x:.1f}" y="{ty:.1f}" text-anchor="{l.get("side", "middle")}" font-style="italic" '
                          f'fill="{WATER_TEXT}" class="halo">{esc(l["name"])}</text>')
        else:
            labels.append(f'<text x="{x + dx:.1f}" y="{ty:.1f}" text-anchor="{side}" fill="{TEXT}" class="halo">{esc(name)}</text>')
    svg.append("".join(labels))

    step = nice_step(0, 170, view.px_per_m)
    bar = step * view.px_per_m
    unit = f"{step // 1000} km" if step >= 1000 else f"{step} m"
    svg.append(f'<g transform="translate(32 760)" fill="#9a9aa6"><rect width="{bar:.1f}" height="4" y="-2"/>'
               f'<rect width="2" height="14" y="-7"/><rect width="2" height="14" x="{bar - 2:.1f}" y="-7"/>'
               f'<text x="{bar + 12:.1f}" y="7" class="halo">{unit}</text></g>')
    svg.append('<g transform="translate(1156 52)" fill="#9a9aa6"><path d="M0,-22l9,24-9,-6-9,6z"/>'
               '<text y="26" text-anchor="middle" font-size="16" class="halo">N</text></g>')
    svg.append('<text x="1180" y="782" text-anchor="end" font-size="14" fill="#6e6e78" class="halo">© OpenStreetMap contributors</text>')
    svg.append("</svg>")
    out.write_text("\n".join(svg) + "\n")


def haversine(a, b):
    la1, lo1, la2, lo2 = map(math.radians, (a[0], a[1], b[0], b[1]))
    h = math.sin((la2 - la1) / 2) ** 2 + math.cos(la1) * math.cos(la2) * math.sin((lo2 - lo1) / 2) ** 2
    return 2 * 6371000 * math.asin(math.sqrt(h))


def draw_profile(route, out):
    dist, d = [0.0], 0.0
    for a, b in zip(route, route[1:]):
        d += haversine(a, b)
        dist.append(d)
    eles = [e for _, _, e in route]
    # Fill gaps in elevation with the previous value.
    last = next(e for e in eles if e is not None)
    eles = [last := (e if e is not None else last) for e in eles]
    total, lo, hi = dist[-1], min(eles), max(eles)
    step = next(s for s in (50, 100, 200, 250, 500) if (hi - lo) / s <= 4)
    base = math.floor(lo / step) * step
    top = max(hi, base + step)
    x0, x1, y0, y1 = 64, 1184, 260, 16
    X = lambda m: x0 + (x1 - x0) * m / total
    Y = lambda e: y0 - (y0 - y1) * (e - base) / (top - base)
    svg = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 300" width="1200" height="300" '
           f'font-family="{FONT}" font-size="16" fill="#9a9aa6">', f'<rect width="1200" height="300" fill="{BG}"/>']
    grid, e = [], base
    while e <= top + 0.01:
        grid.append(f'<text x="54" y="{Y(e) + 5:.1f}" text-anchor="end">{e} m</text><path d="M64,{Y(e):.1f}H1184" stroke="#222326"/>')
        e += step
    svg.append("".join(grid))
    pts = simplify([(X(m), Y(e)) for m, e in zip(dist, eles)], 1.2)
    line = "L".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    svg.append(f'<path d="M{x0:.1f},{y0:.1f}L{line}L{x1:.1f},{y0:.1f}Z" fill="{ACCENT}" fill-opacity=".16"/>')
    svg.append(f'<path d="M{line}" fill="none" stroke="{ACCENT}" stroke-width="3" stroke-linejoin="round"/>')
    kstep = next(s for s in (1, 2, 5, 10) if total / 1000 / s <= 8)
    ticks, k = [], 0
    while k * 1000 <= total + 1:
        ticks.append(f'<text x="{X(k * 1000):.1f}" y="288" text-anchor="middle">{k} km</text>')
        k += kstep
    svg.append("".join(ticks))
    svg.append("</svg>")
    out.write_text("\n".join(svg) + "\n")
    return total, lo, hi


def photos(hike, folder):
    for i, ph in enumerate(hike["photos"], 1):
        out = folder / f"photo-{i}.webp"
        if out.exists():
            continue
        title = "File:" + ph["file"]
        meta = fetch("https://commons.wikimedia.org/w/api.php?action=query&format=json&prop=imageinfo"
                     "&iiprop=size&titles=" + urllib.parse.quote(title))
        w0, h0 = (lambda ii: (ii["width"], ii["height"]))(next(iter(meta["query"]["pages"].values()))["imageinfo"][0])
        # "crop": a width/height ratio, for panoramas: take a thumbnail tall enough, then keep its centre.
        ratio = ph.get("crop")
        want = 1200 if not ratio or w0 / h0 <= ratio else min(w0, math.ceil(1200 * (w0 / h0) / ratio))
        info = fetch("https://commons.wikimedia.org/w/api.php?action=query&format=json&prop=imageinfo"
                     f"&iiprop=url|size&iiurlwidth={want}&titles=" + urllib.parse.quote(title))
        page = next(iter(info["query"]["pages"].values()))
        ii = page["imageinfo"][0]
        src = ii["thumburl"] if ii["width"] > want else ii["url"]
        raw = fetch(src, binary=True)
        tmp = CACHE / ("photo" + Path(urllib.parse.urlparse(src).path).suffix.lower())
        tmp.write_bytes(raw)
        crop = []
        if ratio and w0 / h0 > ratio:
            sw, sh = ii.get("thumbwidth", ii["width"]), ii.get("thumbheight", ii["height"])
            cw = round(sh * ratio)
            crop = ["-crop", str((sw - cw) // 2), "0", str(cw), str(sh)]
        subprocess.run(["cwebp", "-quiet", "-q", "78", "-m", "6", *crop, "-resize", "1200", "0", str(tmp), "-o", str(out)], check=True)
        for width in VARIANTS:
            subprocess.run(["cwebp", "-quiet", "-q", "78", "-m", "6", *crop, "-resize", str(width), "0", str(tmp),
                            "-o", str(out.with_name(f"photo-{i}-{width}.webp"))], check=True)
        dims = subprocess.run(["sips", "-g", "pixelWidth", "-g", "pixelHeight", str(out)], capture_output=True, text=True).stdout
        print(f"  photo-{i}: {' '.join(l.split()[-1] for l in dims.splitlines()[1:])}")


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    for hid, hike in HIKES.items():
        if args and hid not in args:
            continue
        if hike.get("existing"):  # drawn before this script, kept as they are
            continue
        print(hid)
        folder = ROOT / "assets" / "hikes" / hid
        folder.mkdir(parents=True, exist_ok=True)
        route = brouter(hike["route"], hike.get("profile", "hiking-mountain"))
        draw_map(hike, route, folder / "map.svg")
        total, lo, hi = draw_profile(route, folder / "profile.svg")
        print(f"  route {total / 1000:.2f} km, {lo:.0f}–{hi:.0f} m")
        lengths_file = HERE / "hikes" / "lengths.json"
        lengths = json.loads(lengths_file.read_text()) if lengths_file.exists() else {}
        lengths[hid] = round(total / 1000, 1)  # shown in the map captions by make-hikes.py
        lengths_file.write_text(json.dumps(dict(sorted(lengths.items())), indent=1) + "\n")
        if "--no-photos" not in sys.argv:
            photos(hike, folder)


if __name__ == "__main__":
    main()
