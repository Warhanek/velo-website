import json, math

d = json.load(open('track_simplified.json'))
p = d['poly']

def decode(p):
    i = 0; la = ln = 0; out = []
    def dec(i):
        r = s = 0
        while True:
            b = ord(p[i]) - 63; i += 1; r |= (b & 0x1f) << s; s += 5
            if b < 0x20: break
        return (~(r >> 1) if r & 1 else r >> 1), i
    while i < len(p):
        a, i = dec(i); b, i = dec(i); la += a; ln += b
        out.append((la / 1e5, ln / 1e5))
    return out

pts = decode(p)
km = []; k = 0
for x in d['kmd'].split(','):
    k += int(x); km.append(k / 10)
elev = [int(x) for x in d['elev'].split(',')]

# Surface per OSM cross-check (km ranges, see browser analysis)
PAVED = [(0, 8.0), (138.06, 138.14), (144.6, 145.5), (171.2, 171.28), (322.7, 330.7)]
COMPACT = [(139.1, 144.6)]
SAND = [(82.0, 93.2)]
def surf(k):
    if any(a <= k <= b for a, b in PAVED): return 'p'
    if any(a <= k <= b for a, b in SAND): return 's'
    if any(a <= k <= b for a, b in COMPACT): return 'c'
    return 'g'

# Projection (equirectangular around mean latitude) to a 1000-wide box
lat0 = sum(a for a, _ in pts) / len(pts)
xs = [b * math.cos(math.radians(lat0)) for _, b in pts]
ys = [-a for a, _ in pts]
minx, maxx, miny, maxy = min(xs), max(xs), min(ys), max(ys)
W = 1000; sc = W / (maxx - minx); H = (maxy - miny) * sc
def proj(lat, lon):
    return (round((lon * math.cos(math.radians(lat0)) - minx) * sc, 1), round((-lat - miny) * sc, 1))

route = [[*proj(a, b), km[i], surf(km[i])] for i, (a, b) in enumerate(pts)]

# Water points: km, name, verdict, kind, note, lat, lon  (crossings from OSM waterways intersected with the track)
# verdict: good = clear spring/snow-fed (still filter); ok = clear runoff, filter (livestock); unk = not verified;
#          glac = glacial / silty or geothermal, avoid; farm = farmland ditch/brook, avoid
W_PTS = [
 [15.0, 'Fiská', 'ok', 'Ford area, also km 315.7', 'Runoff river with spring character (dragá með lindáreinkennum), rising on Rauðnefsstaðafjall; grazing land around', 63.78328, -20.02231, 'Fish survey, laxakeldum.is'],
 [20.7, 'Eystri-Rangá', 'avoid', 'Bridge, also km 310.0', 'Spring-fed at source but takes glacial water from Tindfjallajökull and turns glacier-tinted in melt', 63.82436, -20.02754, 'Rangárþing eystra plan; laxakeldum.is'],
 [37.3, 'Hraunkvísl', 'unk', 'Stream, also km 293.9', 'No source on its type. On satellite imagery the channel at the km 37 crossing looks dry, so do not count on it at km 293.9 either', 63.86063, -19.72953, 'Satellite imagery (Esri)'],
 [59.7, 'Laufalækur', 'unk', '4 crossings to km 63.0, two mapped as fords', 'No source on its type. Rises around Laufafell, where geothermal outflow is reported; small stream, imagery inconclusive', 63.90278, -19.36437, 'ÍSOR (geothermal outflow at Laufafell)'],
 [63.4, 'Markarfljót (upper)', 'caut', 'Ford; the organiser marks a "BIG CROSSING" at km 62.4, between here and the Laufalækur fords', 'Not glacial yet here: still small, fed by streams from the Reykjadalir geothermal area and snowfields. Described as fairly clear downstream at Krókur, but milky turquoise on satellite imagery', 63.89105, -19.31623, 'ÍSOR; nat.is; Fréttatíminn 2015; imagery'],
 [63.8, 'Ljósá', 'avoid', 'Ford', 'Drains Ljósártungur, a geothermal area with steam vents and muddy hot springs in the Ljósá gully; milky turquoise on satellite imagery', 63.88933, -19.31228, 'Náttúrufræðistofnun 2009; ÍSOR; imagery'],
 [70.2, 'Torfakvísl', 'unk', 'Shallow ford', 'No source on its type. One of the branches running off the Torfajökull massif to Markarfljót; wide pale braided bed on imagery', 63.86582, -19.27679, 'nat.is'],
 [76.2, 'Bratthálskvísl', 'unk', 'Wade, 2.5 km after Álftavatn hut (km 73.7)', 'No source on its type. Hikers wade it shin-deep; geothermal outflow is reported around it', 63.84953, -19.21339, 'ÍSOR; Laugavegur guides'],
 [80.75, 'Kaldaklofskvísl', 'avoid', 'Footbridge (organiser: "BRIDGE LEFT", km 80.2), Hvanngil hut km 78.7', 'Glacial: rises where Torfajökull spills between its peaks and Kaldaklofsfjöll, and glacial water runs south from Kaldaklofsjökull; grey on imagery', 63.82582, -19.21325, 'Náttúrufræðistofnun 2009; fjallgongur.is; imagery'],
 [94.7, 'Brennivínskvísl', 'avoid', 'Mælifellssandur, right after the black sand', 'Spring-fed headwaters, but glacial channels from Mýrdalsjökull join it in summer. A 2026 Abyss rider describes a 1–2 mile wade here of meltwater straight off Mýrdalsjökull', 63.79894, -18.95461, 'nat.is; Rodeo Labs race report'],
 [108.6, 'Bláfjallakvísl', 'avoid', 'Crossing on F232', 'Flows from northern Mýrdalsjökull; Civil Protection reports heavy glacial water', 63.75941, -18.84074, 'almannavarnir.is'],
 [120.5, 'Innri-Bláfellsá', 'ok', 'Crossing on F232', 'Clear-water river (bergvatnsá) feeding Jökulkvísl; conductivity 64 µS/cm. First confirmed clear water since Fiská at km 15', 63.69256, -18.73752, 'Fish survey 2000 (hafogvatn.is)'],
 [121.2, 'Ytri-Bláfellsá', 'avoid', 'Bridge', 'Glacial river joining Hólmsá', 63.68839, -18.74657, 'nattsa.is'],
 [122.8, 'Jökulkvísl', 'avoid', 'Bridge', 'Glacial river from Mýrdalsjökull', 63.67835, -18.76184, 'nattsa.is; hafogvatn.is'],
 [135.9, 'Leirá', 'avoid', 'Crossing on F232', 'Dark-brown glacial torrent from the Sandfell glaciers of Mýrdalsjökull; prone to glacial floods', 63.62903, -18.54241, 'Fish survey 2000; nattsa.is'],
 [138.1, 'Hólmsá', 'avoid', 'Bridge at Hrífunes, Drop bag 1 at km 138.5', 'Glacial at its core with runoff and spring water; clear only above the Jökulkvísl confluence', 63.63519, -18.52021, 'Fish surveys 2000 and 2012'],
 [143.1, 'Kálfá', 'caut', 'Road bridge, farmland', 'Small low-flow brook joining Tungufljót at the farm Flaga; no type given. Dark water on imagery, but it drains farmland', 63.67571, -18.49551, 'Fish survey 2012; imagery'],
 [144.8, 'Tungufljót', 'ok', 'Bridge', 'Pure runoff river (hrein dragá), clear-water; conductivity 53–89 µS/cm. Farmland around and you cross on a bridge', 63.68826, -18.49212, 'Fish surveys 2000 and 2012'],
 [171.2, 'Syðri-Ófæra', 'ok', 'Bridge', 'Clear-water runoff river (bergvatnsá, dragá); conductivity 51–68 µS/cm', 63.87995, -18.57517, 'Katla Geopark; fish survey 2012; Landsvirkjun 2022'],
 [180.1, 'Strangakvísl', 'ok', 'Ford; the organiser marks a "BIG CROSSING" at km 179.4, just before. Hólaskjól hut km 174.2', 'Clear-water runoff river with spring influence (dragá með lindaráhrifum); conductivity 56–67 µS/cm; dark water on imagery', 63.93893, -18.64097, 'Fish survey 2012; Landsvirkjun 2022; imagery'],
 [191.5, 'Jökuldalakvísl', 'unk', 'Several branches to km 198.5', 'No source on its type. Spreads wide and shallow over sandy bars with quicksand in places; dark water on imagery at km 194', 63.98185, -18.77877, 'icelandroadguide.com; fish survey 1999; imagery'],
 [201.4, 'Kirkjufellsós', 'ok', 'Crossing on F208', 'Listed among the small clear-water (bergvatn) streams entering Tungnaá; outflow of the lake Kirkjufellsvatn', 63.9857, -18.90933, 'Fish survey 1999 (hafogvatn.is)'],
 [209.0, 'Jökulgilskvísl', 'avoid', 'Bridge near Landmannalaugar', 'Meltwater from Torfajökull glacier patches plus Landmannalaugar hot-spring water (conductivity 96–111 µS/cm); river water there tastes strongly of iron', 64.00929, -18.99784, 'nat.is; fish survey 1999; cozycampers.is'],
 [222.1, 'Klukkugilskvísl', 'good', 'Braided crossing on F225', 'Headwater of Helliskvísl: cold springs and snow-patch meltwater', 64.02815, -19.15732, 'nat.is'],
 [227.6, 'Helliskvísl', 'good', 'At Landmannahellir hut (km 228.1)', 'Cold springs and snow-patch meltwater; once glacial, ran clear by about 1940', 64.05011, -19.22359, 'nat.is; Náttúrufræðingurinn 1953'],
 [233.9, 'Helliskvísl + Rauðfossakvísl', 'good', 'Two fords at Drop bag 2 (km 233.6)', 'Same spring-fed system. Last reliable water for 82 km: fill everything here', 64.04111, -19.32923, 'is.wikipedia; fos.is'],
]

out = {
    'W': W, 'H': round(H, 1),
    'route': route,
    'elev': elev,
    'water': [dict(km=a, name=b, v=c, kind=dd, note=e, xy=proj(f, g), lat=f, lon=g, src=h) for a, b, c, dd, e, f, g, h in W_PTS],
    'pois': [
        dict(km=0, name='Start / finish Hvolsvöllur', xy=proj(63.75095, -20.22452)),
        dict(km=73.7, name='Álftavatn hut', xy=proj(63.86383, -19.21985)),
        dict(km=78.7, name='Hvanngil hut', xy=proj(63.83529, -19.21324)),
        dict(km=138.5, name='Drop bag 1', xy=proj(63.63822, -18.51568)),
        dict(km=174.2, name='Hólaskjól hut', xy=proj(63.90334, -18.6012)),
        dict(km=210.8, name='Landmannalaugar bail-out', xy=proj(64.0037, -19.02505)),
        dict(km=228.1, name='Landmannahellir hut', xy=proj(64.05282, -19.23039)),
        dict(km=233.6, name='Drop bag 2', xy=proj(64.0424, -19.32387)),
    ],
}

# all OSM waterway crossings (km) for the gap analysis, from the Overpass intersection
ALL = [1.01,2.47,2.97,3.24,4.18,4.69,5.18,5.55,5.89,7.67,10.71,12.8,12.94,14.2,14.91,15.03,15.14,20.73,37.34,48.39,51.35,51.76,59.71,60.44,61.75,62.95,63.41,63.8,66.39,70.23,73.61,74.9,74.97,76.19,79.1,79.25,80.75,94.74,94.84,97.77,108.43,108.64,117.73,118.17,118.82,120.51,121.22,122.75,127.29,135.86,138.06,141.47,143.12,144.79,145.07,146.16,152.66,155.9,171.19,177.95,180.09,180.51,181.39,184.7,187.41,187.79,187.97,191.54,192.11,192.88,194.13,194.25,194.78,195.44,195.76,195.83,197.83,198.5,200.17,201.36,202.37,204.69,204.79,204.91,209.03,222.07,222.08,222.1,227.6,227.62,233.9,233.91,233.92,233.95,233.96,233.97,234.78,293.93,309.98,315.56,315.68,315.8,316.5,317.77,317.91,319.99,323.04,324.82,325.15,325.52,326.02,326.52,327.47,327.74,328.24,329.69]
gaps = sorted(((b - a, a, b) for a, b in zip(ALL, ALL[1:])), reverse=True)[:4]
out['all_crossings'] = ALL
out['gaps'] = [[round(g, 1), a, b] for g, a, b in gaps]
print('crossings', len(ALL), 'gaps', out['gaps'])
print('paved total', round(sum(b - a for a, b in PAVED), 2))
from crossings import crossings
out['cross'] = [dict(c, xy=proj(c['lat'], c['lon'])) for c in crossings()]
from collections import Counter
print('crossing classes', Counter(c['cls'] for c in out['cross']))
json.dump(out, open('page_data.json', 'w'), separators=(',', ':'), ensure_ascii=False)
print('W,H', W, out['H'], 'bytes', len(json.dumps(out, separators=(',', ':'), ensure_ascii=False)))

# GPX of waypoints to overlay on the official route
from xml.sax.saxutils import escape
labels = {'good': 'Spring/snow-fed, best (filter)', 'ok': 'Clear-water river (filter)', 'caut': 'Mixed - only if it runs clear, filter',
          'unk': 'Not verified - check colour, filter', 'avoid': 'Glacial, silty or geothermal - avoid'}
wpts = []
for w in out['water']:
    wpts.append(f'  <wpt lat="{w["lat"]}" lon="{w["lon"]}"><name>{escape(w["name"])} km {w["km"]}</name><desc>{escape(labels[w["v"]] + ". " + w["note"] + ". " + w["kind"])}</desc><sym>Water Source</sym></wpt>')
for w in [(63.74095, -20.177334, 'Asphalt ends (out) / starts (back) km 8 / 322.7'), (63.68815, -18.49443, 'Asphalt km 144.6-145.5 (Rte 209/208)'),
          (63.82201, -19.18593, 'Mælifellssandur sand km 82-93')]:
    wpts.append(f'  <wpt lat="{w[0]}" lon="{w[1]}"><name>{escape(w[2])}</name><sym>Flag, Blue</sym></wpt>')
DL = {'deep': 'DEEP FORD (knee to thigh, 50-90 cm)', 'medium': 'Ford, shin to knee (30-50 cm)', 'braided': 'Long braided wade, quicksand'}
for c in out['cross']:
    if c['cls'] in DL:
        wpts.append(f'  <wpt lat="{c["lat"]}" lon="{c["lon"]}"><name>{escape(("DEEP " if c["cls"]=="deep" else "") + c["name"] + " ford km " + str(c["km"]))}</name><desc>{escape(DL[c["cls"]] + ". " + c["note"])}</desc><sym>Danger Area</sym></wpt>')
wpts.append('  <wpt lat="64.03904" lon="-19.3426"><name>Last reliable water km 233.9</name><desc>No natural water until Fiska at km 315.7 (82 km): Hekla section has no mapped streams, Hraunkvisl may be dry, Eystri-Ranga is glacier-tinted. Rift 200 feeds at km 272.7 and 300.7 are on the route but not guaranteed open or stocked for Abyss riders</desc><sym>Danger Area</sym></wpt>')
for _k, _la, _lo in [(272.7, 63.97325, -19.54577), (300.7, 63.83886, -19.84852)]:
    wpts.append(f'  <wpt lat="{_la}" lon="{_lo}"><name>Rift 200 feed km {_k} (not guaranteed)</name><desc>Rift 200 feed station on the Abyss route. The organiser says Abyss riders may use Rift 200 feeds but they are not guaranteed to be open or stocked</desc><sym>Food Source</sym></wpt>')
gpx = ('<?xml version="1.0" encoding="UTF-8"?>\n<gpx version="1.1" creator="Claude" xmlns="http://www.topografix.com/GPX/1/1">\n'
       '  <metadata><name>Rift Abyss 330 - water and surface waypoints</name><desc>Overlay for route Rift330_20260701. River classes from public sources; always filter.</desc></metadata>\n'
       + '\n'.join(wpts) + '\n</gpx>\n')
open('Rift Abyss water waypoints.gpx', 'w').write(gpx)
print('gpx wpts', len(wpts))
