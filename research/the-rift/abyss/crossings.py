"""Crossing depth classes for the Abyss route.
Structure (bridge/culvert/ford) from OpenStreetMap at each crossing; depth from road and hiking guides.
cls: dry = bridge/culvert/footbridge; small = small stream ford, no depth data; shallow = under ~30 cm;
     medium = shin to knee, ~30-50 cm; deep = knee to thigh, 50-90 cm; braided = long braided wade with quicksand
"""
X = """1.01|63.74851|-20.20711;2.47|63.74162|-20.18058;2.97|63.73972|-20.17241;3.24|63.73862|-20.1681;4.18|63.73505|-20.15043;4.69|63.73443|-20.14083;5.18|63.73369|-20.12931;5.55|63.73331|-20.12355;5.89|63.73334|-20.11532;7.67|63.73397|-20.08074;10.71|63.75474|-20.06243;12.8|63.77298|-20.05304;12.94|63.77396|-20.05234;14.2|63.78001|-20.0349;14.91|63.78267|-20.02406;15.03|63.78328|-20.02231;15.14|63.78393|-20.02121;20.73|63.82436|-20.02754;37.34|63.86063|-19.72953;48.39|63.86735|-19.5331;51.35|63.88443|-19.48842;51.76|63.88372|-19.48056;59.71|63.90278|-19.36437;60.44|63.90424|-19.35401;61.75|63.90002|-19.33019;62.95|63.894|-19.31886;63.41|63.89105|-19.31623;63.8|63.88933|-19.31228;66.39|63.88515|-19.27878;70.23|63.86582|-19.27679;73.61|63.86465|-19.22011;74.9|63.85771|-19.21431;74.97|63.85749|-19.21233;76.19|63.84953|-19.21339;79.1|63.83409|-19.20889;79.25|63.833|-19.20763;80.75|63.82582|-19.21325;94.74|63.79894|-18.95461;94.84|63.79862|-18.95288;97.77|63.8064|-18.90509;108.43|63.76117|-18.84268;108.64|63.75941|-18.84074;117.73|63.71103|-18.7222;118.17|63.70748|-18.72437;118.82|63.70169|-18.72152;120.51|63.69256|-18.73752;121.22|63.68839|-18.74657;122.75|63.67835|-18.76184;127.29|63.6571|-18.68946;135.86|63.62903|-18.54241;138.06|63.63519|-18.52021;141.47|63.66103|-18.50034;143.12|63.67571|-18.49551;144.79|63.68826|-18.49212;145.07|63.68874|-18.48749;146.16|63.69841|-18.49121;152.66|63.74453|-18.5073;155.9|63.7694|-18.49055;171.19|63.87995|-18.57517;177.95|63.92195|-18.63051;180.09|63.93893|-18.64097;180.51|63.93903|-18.64742;181.39|63.94311|-18.65315;184.7|63.96322|-18.69114;187.41|63.96688|-18.73702;187.79|63.97056|-18.73964;187.97|63.97196|-18.74135;191.54|63.98185|-18.77877;192.11|63.97705|-18.78231;192.88|63.97273|-18.79424;194.13|63.96838|-18.81515;194.25|63.96822|-18.81839;194.78|63.97099|-18.82552;195.44|63.97382|-18.8366;195.76|63.97451|-18.84316;195.83|63.97475|-18.84504;197.83|63.98091|-18.86846;198.5|63.98026|-18.87921;200.17|63.97933|-18.89629;201.36|63.9857|-18.90933;202.37|63.99068|-18.92439;204.69|63.98516|-18.96798;204.79|63.98528|-18.96976;204.91|63.98541|-18.97155;209.03|64.00929|-18.99784;222.07|64.02815|-19.15732;227.6|64.05011|-19.22359;233.9|64.04111|-19.32923;233.96|64.04066|-19.32957;234.78|64.03904|-19.3426;293.93|63.87381|-19.75537;309.98|63.82487|-20.0289;315.68|63.78327|-20.02163;315.8|63.78273|-20.02397;316.5|63.77998|-20.03342;317.77|63.77459|-20.05245;317.91|63.77373|-20.0524;319.99|63.75512|-20.06249"""
PTS = {float(k): (float(a), float(b)) for k, a, b in (s.split('|') for s in X.split(';'))}

# km -> (cls, name, kind, note, source). Unlisted km in 10-320 default to dry road culvert or small ford (see below).
C = {
 14.91: ('small', 'Vatnsdalslækur', 'Ford', 'Farm brook', 'OSM ford'),
 15.03: ('deep', 'Fiská', 'Ford', 'Organisers warn of deep water in spots: look for the shallowest line, sometimes via an island. Riders in 2021 called the first big crossing "hubs deep"', 'Organiser (komoot); 2021 race reports'),
 15.14: ('small', 'Fiská side stream', 'Ford', 'Small arm next to Fiská', 'OSM ford'),
 20.73: ('dry', 'Eystri-Rangá', 'Bridge', 'Road bridge on 2655', 'OSM bridge'),
 37.34: ('dry', 'Hraunkvísl', 'Culvert', 'Culvert under F210; looked dry on imagery', 'OSM culvert'),
 48.39: ('small', 'Stream', 'Ford', 'F210 west: small to medium fords, "nothing too alarming" in average conditions', 'OSM ford; epiciceland.net'),
 51.35: ('small', 'Unnamed river', 'Ford', 'Two fords of the same small river', 'OSM ford; epiciceland.net'),
 51.76: ('small', 'Unnamed river', 'Ford', 'Second ford of the same river', 'OSM ford'),
 59.71: ('shallow', 'Laufalækur', 'Ford', 'Usually not very deep; the road crosses it several times and then runs in the stream bed for a stretch', 'OSM ford; synnatschke.de; themeeg.nl'),
 60.44: ('shallow', 'Laufalækur', 'Ford', 'Second crossing', 'OSM ford'),
 61.75: ('shallow', 'Laufalækur', 'Road in stream bed', 'OSM maps the road itself as a ford here; organiser marks a "BIG CROSSING" at km 62.4', 'OSM ford way'),
 62.95: ('shallow', 'Laufalækur', 'Road in stream bed', 'Last Laufalækur crossing before Markarfljót', 'OSM ford way'),
 63.41: ('deep', 'Markarfljót (upper)', 'Ford, several arms', '50-60 cm at best, easily 80-90 cm, with strong current in the middle arm. Spread over several arms at the widest point it can be ~20 cm each. Cyclists found it too strong to wade in the evening and fine next morning', 'synnatschke.de; islandtour08.de; islandreise.info; themeeg.nl'),
 63.8: ('deep', 'Ljósá', 'Ford', 'Almost as deep as Markarfljót, 300 m after it', 'synnatschke.de; OSM ford'),
 66.39: ('small', 'Unnamed river', 'Ford', '', 'OSM ford'),
 70.23: ('shallow', 'Torfakvísl', 'Ford', 'Waded on a shallow ford by hikers; light-to-medium for 4x4s', 'Fréttatíminn 2015; islandtour08.de'),
 73.61: ('small', 'Stream at Álftavatn', 'Ford', 'Next to Álftavatn hut (km 73.7)', 'OSM ford'),
 74.9: ('shallow', 'Álftavatn outlet', 'Ford', 'Lake outlet; hikers cross it on a plank', 'OSM ford; Skurka'),
 74.97: ('shallow', 'Álftavatn outlet', 'Ford', 'Second arm', 'OSM ford'),
 76.19: ('medium', 'Bratthálskvísl', 'Ford', 'About shin-deep and 15 m wide in early August, very cold', 'Skurka; Laugavegur guides'),
 79.1: ('small', 'Stream at Hvanngil', 'Ford', 'Hvanngil hut km 78.7', 'OSM ford'),
 79.25: ('small', 'Stream at Hvanngil', 'Ford', '', 'OSM ford'),
 80.75: ('dry', 'Kaldaklofskvísl', 'Footbridge', 'The course takes the footbridge ("BRIDGE LEFT" at km 80.2). The road ford beside it is 50-70 cm with big boulders', 'Organiser POI; synnatschke.de; epiciceland.net'),
 94.74: ('braided', 'Brennivínskvísl', 'Ford, braided', 'Mælifellssandur: a 2026 Abyss rider describes a 1-2 mile wade of glacial meltwater after the sand. Some days only trickles, but warm weather floods the plain within minutes; quicksand when wet', 'Rodeo Labs report; island-forum.com; synnatschke.de'),
 94.84: ('braided', 'Brennivínskvísl', 'Ford, braided', 'Second arm', 'OSM ford'),
 97.77: ('braided', 'Meltwater channel', 'Ford, intermittent', 'Seasonal channel on Mælifellssandur', 'OSM ford'),
 108.43: ('small', 'Stream before Bláfjallakvísl', 'Ford', '', 'OSM ford'),
 108.64: ('medium', 'Bláfjallakvísl', 'Ford above a waterfall', 'About 20-40 cm and mostly harmless, but the ford sits on the lip of Bláfjallafoss, 30 m upstream of the drop: do not get swept', 'synnatschke.de; OSM waterfall node'),
 117.73: ('small', 'Unnamed river', 'Ford', '', 'OSM ford'),
 118.17: ('small', 'Stream', 'Ford', '', 'OSM ford'),
 118.82: ('small', 'Stream', 'Ford', '', 'OSM ford'),
 120.51: ('shallow', 'Innri-Bláfellsá', 'Ford', 'Small arm a car can drive through; F232 has only one notable ford (Bláfjallakvísl)', 'nordbilder.com; epiciceland.net'),
 121.22: ('dry', 'Ytri-Bláfellsá', 'Bridge', '', 'OSM bridge'),
 122.75: ('dry', 'Jökulkvísl', 'Bridge', '', 'OSM bridge'),
 127.29: ('small', 'Stream', 'Ford', '', 'OSM ford'),
 135.86: ('dry', 'Leirá', 'Bridge', '', 'OSM bridge; anywhereweroam.com'),
 138.06: ('dry', 'Hólmsá', 'Bridge', 'Hrífunes, Drop bag 1 at km 138.5', 'OSM bridge'),
 143.12: ('dry', 'Kálfá', 'Bridge', '', 'OSM bridge'),
 144.79: ('dry', 'Tungufljót', 'Bridge', '', 'OSM bridge'),
 171.19: ('dry', 'Syðri-Ófæra', 'Bridge', '', 'OSM bridge'),
 177.95: ('small', 'Stream', 'Crossing', 'No ford or bridge mapped', 'OSM'),
 180.09: ('dry', 'Strangakvísl', 'Footbridge', 'The course file uses the hikers\' footbridge next to the 40-60 cm road ford, yet the organiser marks a "BIG CROSSING" at km 179.4: ask at the briefing', 'OSM boardwalk bridge; epiciceland.net; organiser POI'),
 181.39: ('small', 'Stream', 'Ford', '', 'OSM ford'),
 184.7: ('small', 'Stream', 'Ford', '', 'OSM ford'),
 187.79: ('small', 'Stream', 'Ford', '', 'OSM ford'),
 187.97: ('small', 'Stream', 'Ford', '', 'OSM ford'),
 191.54: ('shallow', 'Jökuldalakvísl', 'Ford', 'Wide and shallow over sandy bars, quicksand in places. F208 fords here are usually under 30 cm, up to about 40 cm after rain', 'icelandroadguide.com; iceland-dream.com; synnatschke.de'),
 192.11: ('shallow', 'Jökuldalakvísl', 'Ford', 'Branch', 'OSM ford'),
 192.88: ('shallow', 'Jökuldalakvísl', 'Ford', 'Branch', 'OSM ford'),
 194.13: ('shallow', 'Jökuldalakvísl', 'Ford', 'Branch', 'OSM ford'),
 194.25: ('shallow', 'Jökuldalakvísl', 'Ford', 'Branch', 'OSM ford'),
 194.78: ('shallow', 'Jökuldalakvísl', 'Ford', 'Branch', 'OSM ford'),
 195.44: ('shallow', 'Jökuldalakvísl', 'Crossing', 'Branch', 'OSM'),
 195.76: ('shallow', 'Jökuldalakvísl', 'Ford', 'Branch', 'OSM ford'),
 195.83: ('shallow', 'Jökuldalakvísl', 'Ford', 'Branch', 'OSM ford'),
 197.83: ('shallow', 'Jökuldalakvísl', 'Ford', 'Branch', 'OSM ford'),
 198.5: ('shallow', 'Jökuldalakvísl', 'Ford', 'Last branch', 'OSM ford'),
 200.17: ('small', 'Unnamed river', 'Ford', '', 'OSM ford'),
 201.36: ('medium', 'Kirkjufellsós', 'Ford', 'Wide, calm pool; where a rope is strung it marks the shallow side. Cars get stuck after heavy rain (rescue in July 2024)', 'depuertoenpuerto.com; mbl.is'),
 202.37: ('small', 'Stream', 'Ford', '', 'OSM ford'),
 209.03: ('dry', 'Jökulgilskvísl', 'Bridge', 'Bridge since 1966', 'nat.is'),
 222.07: ('shallow', 'Dómadalur stream', 'Ford', 'Very little water in the bed', 'nordbilder.com; OSM ford'),
 227.6: ('dry', 'Helliskvísl', 'Culvert', 'The old ford east of Landmannahellir got a culvert in 2023', 'fos.is; OSM culvert'),
 233.9: ('medium', 'Helliskvísl', 'Ford', 'About 30-40 cm; wider than Rauðfossakvísl and deeper with snowmelt', 'touren-wegweiser.de; nordbilder.com'),
 233.96: ('medium', 'Rauðfossakvísl', 'Ford', 'About 30-40 cm; uneven and sandy, deeper in places', 'touren-wegweiser.de; synnatschke.de'),
 293.93: ('small', 'Hraunkvísl', 'Crossing', 'Small stream on the Hekla track; may be dry', 'OSM'),
 309.98: ('dry', 'Eystri-Rangá', 'Bridge', 'Same bridge as km 20.7', 'OSM bridge'),
 315.68: ('deep', 'Fiská', 'Ford', 'Second crossing of Fiská, same warnings as km 15', 'Organiser (komoot)'),
 315.8: ('small', 'Vatnsdalslækur', 'Ford', 'Farm brook', 'OSM ford'),
}

def crossings():
    out = []
    for k, (a, b) in sorted(PTS.items()):
        if k < 10 or k > 320:
            continue  # culverts and ditches under the asphalt Route 261
        if k in C:
            cls, name, kind, note, src = C[k]
        else:
            cls, name, kind, note, src = ('dry', 'Stream', 'Culvert or road crossing', 'No ford mapped in OpenStreetMap, likely a culvert', 'OSM')
        dt = {15.03: '35-60 cm, deeper holes', 315.68: '35-60 cm, deeper holes', 63.41: '50-90 cm', 63.8: '50-90 cm',
              76.19: 'About 30 cm, 15 m wide', 108.64: '20-40 cm', 201.36: 'Calm, wide pool', 233.9: '30-40 cm', 233.96: '30-40 cm'}.get(k, '')
        out.append(dict(km=k, lat=a, lon=b, cls=cls, name=name, kind=kind, note=note, src=src, dt=dt.replace('-', '–')))
    return out
