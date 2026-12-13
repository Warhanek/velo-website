"""Build page data and GPX for The Rift 200 river-crossing map.
Track: official Rift200_20250619 (Ride with GPS 56543922), 193.9 km, used in 2025 and 2026.
Shared sections are classified from the Abyss analysis (crossings.py / build_data.py);
the Rift-only section km 56-99 comes from an OpenStreetMap query of that area."""
import json, math, sys
HERE = __import__('os').path.dirname(__import__('os').path.abspath(__file__))
sys.path.insert(0, __import__('os').path.join(HERE, '..', 'abyss'))
from rift_common import RPTS, RKM, RELEV, project
from crossings import PTS as APTS, C as AC

# ---- projection to a 1000-wide box
lat0 = sum(p[0] for p in RPTS) / len(RPTS)
kx = math.cos(math.radians(lat0))
xs = [p[1] * kx for p in RPTS]; ys = [p[0] for p in RPTS]
minx, maxx, miny, maxy = min(xs), max(xs), min(ys), max(ys)
W = 1000.0; S = W / (maxx - minx); H = round((maxy - miny) * S, 1)
def XY(lat, lon): return [round((lon * kx - minx) * S, 1), round((maxy - lat) * S, 1)]
def at_km(k):
    i = min(range(len(RKM)), key=lambda j: abs(RKM[j] - k))
    if RKM[i] > k and i > 0: i -= 1
    j = min(i + 1, len(RKM) - 1)
    t = 0 if RKM[j] == RKM[i] else (k - RKM[i]) / (RKM[j] - RKM[i])
    t = max(0, min(1, t))
    return (RPTS[i][0] + t * (RPTS[j][0] - RPTS[i][0]), RPTS[i][1] + t * (RPTS[j][1] - RPTS[i][1]))

PAVED = [(0, 8.0), (185.9, 193.9)]
def surf(k): return 'p' if any(a <= k <= b for a, b in PAVED) else 'g'
route = [[*XY(*p), round(k, 1), surf(k)] for p, k in zip(RPTS, RKM)]

# ---- crossings
cross = []
def add(km, lat, lon, cls, name, kind, note, src, dt=''):
    cross.append(dict(km=round(km, 2), lat=round(lat, 5), lon=round(lon, 5), cls=cls, name=name, kind=kind,
                      note=note, src=src, dt=dt, xy=XY(lat, lon)))

# shared sections: Abyss crossings that lie on the Rift track (both passes of the out-and-back road)
for ak, (la, lo) in sorted(APTS.items()):
    if ak >= 300:  # Abyss return leg duplicates the outbound points
        continue
    for lo_, hi_ in [(0, 97), (97, 200)]:
        d, rk = project(la, lo, lo_, hi_)
        if d >= 60: continue
        if any(abs(c['km'] - rk) < 0.05 for c in cross): continue
        cls, name, kind, note, src = AC.get(ak, ('dry', 'Stream', 'Culvert or road crossing',
                                                 'No ford mapped in OpenStreetMap, likely a culvert', 'OSM'))
        add(rk, la, lo, cls, name, kind, note, src)

# overrides for the Rift wording
FISKA = ('Ridden by most: a 2021 rider called it "hubs deep" and about 15 pedal strokes wide. The organiser warns of '
         'deep water in spots and says to pick the shallowest line. Runoff river, so it rises after rain')
for c in cross:
    if c['name'] == 'Fiská':
        c.update(note=FISKA, src='Organiser (Komoot); 2021 race reports', dt='Hub to knee, 35–60 cm',
                 kind='Ford, crossed twice (km 15 and 178.9)')
    if c['name'] in ('Helliskvísl', 'Rauðfossakvísl') and c['cls'] == 'medium':
        c['cls'] = 'skip'  # replaced by the OSM points below
cross = [c for c in cross if c['cls'] != 'skip']

# Rift-only section, km 56-99 (OpenStreetMap query of the area)
SEAS = 'Seasonal stream; no ford mapped, often dry or a trickle in summer'
add(58.58, 63.91274, -19.38902, 'small', 'Seasonal stream', 'Ford', 'At the km 58 feed station', 'OSM ford')
add(64.59, 63.95134, -19.41558, 'small', 'Seasonal stream', 'Track crossing', SEAS, 'OSM')
add(68.12, 63.97210, -19.45844, 'small', 'Seasonal stream', 'Track crossing', SEAS, 'OSM')
add(79.35, 64.03239, -19.37890, 'small', 'Stream', 'Ford', '3 km before Rauðfossakvísl', 'OSM ford')
add(82.55, 64.04033, -19.32872, 'deep', 'Rauðfossakvísl', 'Ford on F225, into the loop',
    'The outbound ford before the 15 km loop round Landmannahellir. A 2021 rider could not find a line and walked it knee-deep; '
    'the organiser lists it as a major crossing and published a video on how to cross it. Spring-fed, so the level is steady through the day',
    'Organiser (Komoot, YouTube); 2021 race reports; OSM ford', 'Knee-deep, about 40–50 cm')
add(86.87, 64.02589, -19.25082, 'dry', 'Unnamed river', 'Bridge on F225', 'Road bridge', 'OSM bridge')
add(87.20, 64.02716, -19.24476, 'small', 'Seasonal stream', 'Ford on F225', 'Mapped as an intermittent ford', 'OSM ford')
add(87.74, 64.03035, -19.23673, 'dry', 'Stream', 'Culvert', 'Culvert under F225', 'OSM culvert')
add(88.04, 64.03289, -19.23451, 'dry', 'Klukkugilskvísl', 'Culvert', 'Culvert under F225, 3 km before Landmannahellir', 'OSM culvert')
add(97.17, 64.04107, -19.32939, 'medium', 'Helliskvísl', 'Ford, out of the loop',
    'Two arms 50 m apart (Helliskvísl, then Rauðfossakvísl) at the drop bag. The same 2021 rider rode this pass at about 20 cm; '
    'a 2026 rider rode it at speed and came out soaked. Both arms are spring-fed',
    'Organiser (Komoot); 2021 and 2026 race reports; OSM ford', 'Shin-deep, about 20–40 cm')
add(97.22, 64.04060, -19.32961, 'medium', 'Rauðfossakvísl', 'Ford, out of the loop',
    'Second arm of the drop-bag crossing; the drop bag is right after it', 'OSM ford', 'Shin-deep, about 20–40 cm')
cross.sort(key=lambda c: c['km'])

# ---- named rivers rated for drinking
def wp(km, name, v, kind, note, src):
    la, lo = at_km(km)
    return dict(km=km, name=name, v=v, kind=kind, note=note, src=src, xy=XY(la, lo), lat=round(la, 5), lon=round(lo, 5))
water = [
    wp(15.0, 'Fiská', 'ok', 'Ford, also km 178.9',
       'Runoff river with spring character (dragá með lindáreinkennum), rising on Rauðnefsstaðafjall; grazing land around', 'Fish survey, laxakeldum.is'),
    wp(20.7, 'Eystri-Rangá', 'avoid', 'Bridge, also km 173.1',
       'Spring-fed at source but takes glacial water from Tindfjallajökull and turns glacier-tinted in melt', 'Rangárþing eystra plan; laxakeldum.is'),
    wp(37.2, 'Hraunkvísl', 'unk', 'Culvert, also km 157.2',
       'No source on its type. On satellite imagery the channel looks dry, so do not count on it at km 157 either', 'Satellite imagery (Esri)'),
    wp(82.55, 'Rauðfossakvísl', 'good', 'Ford on F225',
       'Rises 6 km upstream from Rauðauga, a clear cold spring; the red riverbed is iron staining, not the water', 'Náttúrufræðistofnun 2022; hiticeland.com'),
    wp(88.04, 'Klukkugilskvísl', 'good', 'Culvert on F225',
       'Headwater of Helliskvísl: cold springs and snow-patch meltwater', 'nat.is'),
    wp(90.87, 'Helliskvísl', 'good', 'At Landmannahellir hut (km 92)',
       'Cold springs and snow-patch meltwater; once glacial, ran clear by about 1940', 'nat.is; Náttúrufræðingurinn 1953'),
    wp(97.2, 'Helliskvísl + Rauðfossakvísl', 'good', 'Two fords at the drop bag (km 98)',
       'Same spring-fed system. Last natural water you can count on until Fiská at km 178.9: the feeds at km 136 and 166 bridge the gap', 'is.wikipedia; fos.is'),
]

# ---- official feed stations (therift.bike, 2026) and huts
FEEDS = [(30, 'Feed 1 · water + nutrition'), (58, 'Feed 2 · 4 h cut-off'), (98, 'Feed 3 · drop bag, 7 h cut-off'),
         (136, 'Feed 4 · 10.5 h cut-off'), (166, 'Feed 5 · water + nutrition')]
pois = [dict(km=0, name='Start / finish Hvolsvöllur', xy=XY(*RPTS[0]))]
for k, n in FEEDS:
    la, lo = at_km(k); pois.append(dict(km=k, name=n, xy=XY(la, lo), lat=round(la, 5), lon=round(lo, 5), feed=True))
la, lo = 64.0570, -19.2450
pois.append(dict(km=92.3, name='Landmannahellir hut', xy=XY(la, lo), lat=la, lon=lo))

elev = RELEV
D = dict(W=W, H=H, route=route, elev=elev, water=water, pois=pois, cross=cross, maxK=round(RKM[-1], 1))
json.dump(D, open(__import__('os').path.join(HERE, 'page_data.json'), 'w'), ensure_ascii=False, separators=(',', ':'))

from collections import Counter
print('H', H, 'cross', len(cross), Counter(c['cls'] for c in cross))
for c in cross:
    if c['cls'] not in ('dry',): print(c['km'], c['cls'], c['name'])

# ---- GPX
from xml.sax.saxutils import escape as E
def w(lat, lon, name, desc, sym):
    return f'<wpt lat="{lat:.5f}" lon="{lon:.5f}"><name>{E(name)}</name><desc>{E(desc)}</desc><sym>{sym}</sym></wpt>'
VL = {'good': 'Spring or snow-fed', 'ok': 'Clear-water river, filter', 'unk': 'Not verified', 'avoid': 'Glacial or silty, avoid'}
wpts = []
for x in water:
    wpts.append(w(x['lat'], x['lon'], f"{x['name']} km {x['km']}", f"{VL[x['v']]}. {x['note']}", 'Drinking Water' if x['v'] in ('good', 'ok') else 'Waypoint'))
for c in cross:
    if c['cls'] in ('deep', 'medium'):
        wpts.append(w(c['lat'], c['lon'], f"WADE {c['dt'].split(',')[0]}: {c['name']} km {c['km']}", c['note'], 'Danger Area'))
for p in pois[1:]:
    if p.get('feed'): wpts.append(w(p['lat'], p['lon'], f"{p['name'].split(' ·')[0]} km {p['km']}", p['name'], 'Food Source'))
gpx = ('<?xml version="1.0" encoding="UTF-8"?>\n<gpx version="1.1" creator="Claude" xmlns="http://www.topografix.com/GPX/1/1">'
       '<metadata><name>Rift 200 water and fords</name><desc>River crossings, drinking water and feed stations for The Rift 200 (Rift200_20250619). '
       'Depths are typical summer values; check on the day.</desc></metadata>\n' + '\n'.join(wpts) + '\n</gpx>\n')
open(__import__('os').path.join(HERE, 'Rift 200 water and fords.gpx'), 'w').write(gpx)
import xml.dom.minidom; xml.dom.minidom.parseString(gpx.encode()); print('gpx wpts', len(wpts))
