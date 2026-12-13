# The Rift (Island): Flussquerungen, Furttiefen und Trinkwasser

Kontextdatei für Claude Code. Sie fasst den gesamten bisherigen Chat zusammen: Ziel, Anfragen, Ergebnisse, Methodik, Datenquellen, technische Stolpersteine und offene Punkte. Sie ersetzt die kürzere `README.md` im Zip `rift-water-maps.zip`. Lege sie ins Wurzelverzeichnis des entpackten Ordners. Wenn Claude Code sie automatisch laden soll, speichere sie (zusätzlich) als `CLAUDE.md`.

Sprache: Der Nutzer schreibt Deutsch oder Englisch. Die veröffentlichten Seiten, die GPX-Dateien und der Code sind auf Englisch.

---

## 1. Hintergrund und Ziel

- Der Nutzer fährt **The Abyss (330 km)**, die Ultra-Distanz des Gravelrennens **The Rift** in Island (Start und Ziel Hvolsvöllur, Fjallabak-Hochland, um die Hekla).
- Ziel: Die Strecke so gut kennen, dass Wasserversorgung und Flussquerungen planbar sind. Welche Abschnitte sind Asphalt? Wo muss man durch tiefes Wasser? Welche Flüsse taugen als Trinkwasser?
- Dieselbe Analyse wurde zusätzlich für **The Rift 200 (200 km)** gemacht.
- Die Strecken für 2027 sind noch nicht veröffentlicht. Alles beruht auf den offiziellen Dateien von 2026.

## 2. Verlauf der Anfragen und was geliefert wurde

1. **„Are there any road sections in the rift gravel race the abyss 330km“**: Ja, aber wenige. Asphalt nur am Start und Ziel (Route 261) und kurz nach Drop Bag 1 (Brücke über Tungufljót plus Route 208). Der Rest ist Schotter, Piste, Bimsstein und schwarzer Sand.
2. **„Look for gps files of the route and cross reference with maps“**: Die GPX-Datei wurde auf Ride with GPS gefunden, mit OpenStreetMap abgeglichen, als Kartenseite gebaut und als GPX geliefert.
3. **„Look for rivers on the route and analyze which rivers are drinking water“**: Flussquerungen bestimmt und jeden benannten Fluss für Trinkwasser bewertet.
4. **„do a deeper research on the rivers … especially the non-verified rivers“**: Isländische Quellen (Fischerei- und Hydrologiegutachten, Geologie) und Satellitenbilder ausgewertet, Bewertungen angepasst.
5. **„analyze how deep each river crossing is. Mark on the map, where I will have to wade through deeper water“**: Tiefenklassen pro Querung, Kartenebene „Crossing depth“, Furten als Warnpunkte im GPX.
6. **„recheck all information, look for additional sources“**: Routendatei gegen 10 weitere Kopien geprüft (alle deckungsgleich), Asphalt mit drei Quellen bestätigt, Verpflegungs- und Kontrollpunkte von der offiziellen Seite ergänzt, eine ungenaue Formulierung korrigiert. An den Flussbewertungen war nichts zu ändern.
7. **„make the same river crossing analysis for the 200km rift gravel race as well“**: Eigene Seite „Rift 200 water map“ plus GPX.
8. **„kann ich dieses projekt in claude code verschieben?“**: Zwei Wege: im Chat-Menü „Move to project“ (Claude-Code-Projekte, Beta, wird schrittweise freigeschaltet; der Chat wird dabei archiviert) oder lokal mit dem Zip `rift-water-maps.zip` (entpacken, `claude` im Ordner starten).
9. **Diese Datei**: Zusammenfassung des ganzen Chats.

## 3. Fakten zu den Rennen (Stand 2026)

### The Abyss, 330 km

- Offizielle Datei **Rift330_20260701**, Ride with GPS Route **56488148**, 330,7 km. Zehn RWGPS-Kopien der Abyss-Datei (u. a. Rift330_final26, Rift 330, Rift330_20260107) sind deckungsgleich, kein Punkt weicht mehr als 60 m ab. „THE RIFT 2026“ (56558022) ist eine Nutzerroute und wurde verworfen.
- Start laut offizieller Seite Freitag 19:00, 70 Startplätze. Ein Pressebericht von 2026 spricht dagegen von einem Start um Mitternacht. Vor dem Rennen prüfen.
- Kontrollpunkte: CP1 km 230 (18 h Cut-off), CP2 km 268 (22 h), CP3 km 298. Gesamtlimit 26 h.
- Keine eigenen Abyss-Verpflegungsstellen. Abyss-Fahrer dürfen die Rift-200-Verpflegung nutzen. Laut Veranstalter ist aber nicht garantiert, dass sie offen oder bestückt ist. Auf der Abyss-Strecke liegen Rift-200-Stände bei etwa Abyss-km 235 (bei Drop Bag 2), 272,7 und 300,7.
- Drop Bag 1 km 138,5 (Hrífunes), Drop Bag 2 km 233,6 (Helliskvísl/Rauðfossakvísl bei Landmannahellir).
- Hütten an der Strecke: Álftavatn km 73,7, Hvanngil km 78,7, Hólaskjól km 174,2, Landmannahellir km 228,1. Ausstiegsmöglichkeit Landmannalaugar km 210,8. Wasserhähne an den Hütten wurden nicht geprüft.

### The Rift 200

- Offizielle Datei **Rift200_20250619**, Ride with GPS Route **56543922**, 193,9 km, 92 % unbefestigt, für 2025 und 2026 genutzt. Deckungsgleich mit Rift200_2026 (56069345, 55966090), „The Rift 200 - 2026“ (56110277) und 52926117.
- Start 07:00, Gesamtlimit 14 h.
- Offizielle Verpflegung: km 30 (Wasser und Essen), km 58 (4 h Cut-off), km 98 (Drop Bag, 7 h Cut-off), km 136 (10,5 h Cut-off), km 166 (Wasser und Essen). Größte Lücke: 40 km (km 58 bis 98). Verpflegung 1 und 5 liegen an derselben Straße, 2 km auseinander.
- Eine Nutzerroute (56169174, „THE RIFT 2026 - With Marked Aid Stations“) hat andere AS-Punkte. Die offiziellen km-Angaben haben Vorrang.

### Gemeinsame Abschnitte (Rift-km ↔ Abyss-km)

| Rift 200 | Abyss | Abschnitt |
|---|---|---|
| 0–33 | 0–33 | Start, Route 261 und Fljótshlíð |
| 33,2–57,8 | 33–58 | F210 Richtung Laufafell (hinaus) |
| 57,8–88,8 | (nur Rift) | F225 von Laufafell nach Norden Richtung Landmannahellir |
| 88,8–160,7 | 225,5–297,5 | Landmannahellir, Hekla (Abyss = Rift + 136,7 km) |
| 161,2–193,8 | 32,8–0 | Rückweg (Abyss fährt dieselbe Straße als km 297–330) |

## 4. Ergebnisse: The Abyss

### Asphalt (rund 16 km, 5 %)

- km 0–8 und 322,7–330,7: Route 261 (Hlíðarvegur/Fljótshlíðarvegur), hin und zurück dieselbe Straße.
- km 144,6–145,5: Brücke der Route 209 über Tungufljót und 0,6 km Route 208 (Skaftártunguvegur), sechs Kilometer nach Drop Bag 1.
- km 139,1–144,6: kein Asphalt, aber Route 209 ist als *compacted* markiert, also glatter, schneller Schotter.
- Zwei kurze Brückendecks: km 138,1 Hólmsá und km 171,2 Syðri-Ófæra.
- Schwarzer Sand: Mælifellssandur, km 82–93 (11 km).
- Belege: RWGPS-Oberflächencodes und OSM stimmen überein, ein Fahrerbericht ebenso. Eine Antwort des Alþingi zu den Stammstraßen nennt 10,72 km unbefestigte Strecke auf der Route 208, passend zur Route.

### Flussquerungen

- 116 Stellen, an denen der Track ein kartiertes Gewässer kreuzt. Davon wurden die 88 zwischen km 10 und 320 klassifiziert: 33 trocken (Brücke, Steg, Durchlass), 23 kleine Bachfurten, 20 flach (unter ca. 30 cm), 5 mittel (Schienbein bis Knie, 20–40 cm), 4 tief (Knie und mehr, 40–90 cm), 3 verzweigte lange Furten mit Treibsandrisiko.
- **Tiefe Furten:** Fiská km 15 und 315,7 (35–60 cm, tiefere Löcher), **Markarfljót oben km 63,4** (50–60 cm im besten Fall, leicht 80–90 cm, starke Strömung im mittleren Arm; Radfahrer fanden ihn abends zu stark, am nächsten Morgen ging es) und **Ljósá km 63,8** (fast so tief, 300 m danach).
- **Mittel:** Bratthálskvísl km 76,2 (ca. 30 cm, 15 m breit, sehr kalt). Bláfjallakvísl km 108,6 (20–40 cm, aber die Furt liegt 30 m oberhalb des Wasserfalls Bláfjallafoss). Kirkjufellsós km 201,4 (ruhiger, breiter Tümpel; wo ein Seil gespannt ist, ist die flache Seite). Helliskvísl und Rauðfossakvísl km 233,9 (je 30–40 cm).
- **Verzweigt:** Brennivínskvísl km 94,7 nach dem Mælifellssandur. Ein Abyss-Fahrer beschreibt 2026 eine 1–2 Meilen lange Waterei durch Gletscherwasser; bei warmem Wetter flutet die Ebene schnell.
- **Achtung Strangakvísl km 180,1:** Die Streckendatei nutzt den Fußgängersteg neben der 40–60 cm tiefen Straßenfurt, der Veranstalter markiert aber bei km 179,4 „BIG CROSSING“. Beim Briefing nachfragen.
- Kaldaklofskvísl km 80,75: Die Strecke nimmt den Steg („BRIDGE LEFT“ bei km 80,2). Die Straßenfurt daneben hat 50–70 cm und große Blöcke.
- Gletscherflüsse steigen im Lauf des Tages und nach Regen.

### Trinkwasser

- 26 benannte Flüsse bewertet: 9 mit klarem Wasser (3 Quell- oder Schneewasser, 6 Klarwasser zum Filtern), 10 Gletscher-, Schlamm- oder Geothermalwasser (meiden), 2 gemischt, 5 nicht verifiziert.
- Das beste Wasser liefert das quellgespeiste **Helliskvísl-System, km 222–234**.
- **105 km ohne bestätigtes Klarwasser:** von Fiská km 15 bis Innri-Bláfellsá km 120,5. Dazwischen gibt es nur unverifizierte Bäche um Álftavatn (km 60–76) und den trüben oberen Markarfljót.
- **82 km ohne natürliches Wasser nach Drop Bag 2:** von km 233,9 bis Fiská km 315,7, über die Hekla. Hraunkvísl km 293,9 sieht auf Satellitenbildern trocken aus, Eystri-Rangá km 310 ist gletschergefärbt. Rift-200-Verpflegung bei km 272,7 und 300,7 möglich, aber nicht garantiert.

## 5. Ergebnisse: The Rift 200

- 54 Gewässerquerungen: 36 Brücken oder Durchlässe, 13 kleine oder saisonale Bäche, **5 echte Furten**.
  - **Fiská km 15 und 178,9:** Nabe bis Knie, 35–60 cm. Die meisten fahren durch. Ein Fahrer schrieb 2021 „hubs deep“, etwa 15 Pedaltritte breit.
  - **Rauðfossakvísl km 82,5** (F225, Einfahrt in die 15-km-Schleife um Landmannahellir): knietief, 40–50 cm. Ein Fahrer ging 2021 zu Fuß. Der Veranstalter hat ein Video zur Querung veröffentlicht.
  - **Helliskvísl + Rauðfossakvísl km 97,2** (Ausfahrt aus der Schleife, zwei Arme 50 m auseinander, direkt vor dem Drop Bag): schienbeintief, 20–40 cm. Derselbe Fahrer fuhr 2021 bei etwa 20 cm durch; ein Fahrer kam 2026 nach schneller Durchfahrt komplett nass heraus.
- Keine der Furten führt Gletscherwasser. Die Pegel steigen nach Regen und Schneeschmelze, aber kaum im Tagesverlauf.
- Die Rift-eigene Strecke km 58–89 hat außer der Rauðfossakvísl nur kleine, teils saisonale Bäche, eine Brücke (km 86,9) und zwei Durchlässe.
- Trinkwasser: Die Verpflegung trägt. Das beste Naturwasser liegt zwischen km 82 und 97 (Rauðfossakvísl entspringt der klaren Quelle Rauðauga; das rote Bachbett ist Eisenfärbung, nicht das Wasser). Danach 82 km ohne natürliches Wasser (km 97 bis 178,9), überbrückt durch die Verpflegung bei km 136 und 166.
- Asphalt: nur Route 261, km 0–8 und 185,9–193,9, rund 16 km.
- Tipp eines Fahrers von 2022: trockene Socken und Schuhe in den Drop Bag, danach kommt nur noch eine Querung (Fiská, 15 km vor dem Ziel).
- Vorbehalt: Die Berichte von 2021 betreffen eine frühere Streckenversion. Schleife und beide Fiská-Querungen waren gleich, aber welche Durchfahrt an der Schleife knietief ist, kann von der Linie abhängen.

## 6. Datentabellen

Die Spalten „Begründung“, „Hinweis“ und „Quelle“ sind auf Englisch, so wie auf den Seiten. Tiefenklassen: `dry` trocken, `small` kleiner Bach ohne Daten, `shallow` unter ca. 30 cm, `medium` 20–40 cm, `deep` 40–90 cm (Rift 200: 35–60 cm), `braided` lange verzweigte Furt.

### Abyss: benannte Flüsse, bewertet für Trinkwasser

| km | Fluss | Bewertung | Begründung | Querung | Quelle |
|---|---|---|---|---|---|
| 15.0 | Fiská | Klarwasser, filtern | Runoff river with spring character (dragá með lindáreinkennum), rising on Rauðnefsstaðafjall; grazing land around | Ford area, also km 315.7 | Fish survey, laxakeldum.is |
| 20.7 | Eystri-Rangá | Gletscher/trüb/geothermal, meiden | Spring-fed at source but takes glacial water from Tindfjallajökull and turns glacier-tinted in melt | Bridge, also km 310.0 | Rangárþing eystra plan; laxakeldum.is |
| 37.3 | Hraunkvísl | nicht verifiziert | No source on its type. On satellite imagery the channel at the km 37 crossing looks dry, so do not count on it at km 293.9 either | Stream, also km 293.9 | Satellite imagery (Esri) |
| 59.7 | Laufalækur | nicht verifiziert | No source on its type. Rises around Laufafell, where geothermal outflow is reported; small stream, imagery inconclusive | 4 crossings to km 63.0, two mapped as fords | ÍSOR (geothermal outflow at Laufafell) |
| 63.4 | Markarfljót (upper) | gemischt, nur wenn klar | Not glacial yet here: still small, fed by streams from the Reykjadalir geothermal area and snowfields. Described as fairly clear downstream at Krókur, but milky turquoise on satellite imagery | Ford; the organiser marks a "BIG CROSSING" at km 62.4, between here and the Laufalækur fords | ÍSOR; nat.is; Fréttatíminn 2015; imagery |
| 63.8 | Ljósá | Gletscher/trüb/geothermal, meiden | Drains Ljósártungur, a geothermal area with steam vents and muddy hot springs in the Ljósá gully; milky turquoise on satellite imagery | Ford | Náttúrufræðistofnun 2009; ÍSOR; imagery |
| 70.2 | Torfakvísl | nicht verifiziert | No source on its type. One of the branches running off the Torfajökull massif to Markarfljót; wide pale braided bed on imagery | Shallow ford | nat.is |
| 76.2 | Bratthálskvísl | nicht verifiziert | No source on its type. Hikers wade it shin-deep; geothermal outflow is reported around it | Wade, 2.5 km after Álftavatn hut (km 73.7) | ÍSOR; Laugavegur guides |
| 80.75 | Kaldaklofskvísl | Gletscher/trüb/geothermal, meiden | Glacial: rises where Torfajökull spills between its peaks and Kaldaklofsfjöll, and glacial water runs south from Kaldaklofsjökull; grey on imagery | Footbridge (organiser: "BRIDGE LEFT", km 80.2), Hvanngil hut km 78.7 | Náttúrufræðistofnun 2009; fjallgongur.is; imagery |
| 94.7 | Brennivínskvísl | Gletscher/trüb/geothermal, meiden | Spring-fed headwaters, but glacial channels from Mýrdalsjökull join it in summer. A 2026 Abyss rider describes a 1–2 mile wade here of meltwater straight off Mýrdalsjökull | Mælifellssandur, right after the black sand | nat.is; Rodeo Labs race report |
| 108.6 | Bláfjallakvísl | Gletscher/trüb/geothermal, meiden | Flows from northern Mýrdalsjökull; Civil Protection reports heavy glacial water | Crossing on F232 | almannavarnir.is |
| 120.5 | Innri-Bláfellsá | Klarwasser, filtern | Clear-water river (bergvatnsá) feeding Jökulkvísl; conductivity 64 µS/cm. First confirmed clear water since Fiská at km 15 | Crossing on F232 | Fish survey 2000 (hafogvatn.is) |
| 121.2 | Ytri-Bláfellsá | Gletscher/trüb/geothermal, meiden | Glacial river joining Hólmsá | Bridge | nattsa.is |
| 122.8 | Jökulkvísl | Gletscher/trüb/geothermal, meiden | Glacial river from Mýrdalsjökull | Bridge | nattsa.is; hafogvatn.is |
| 135.9 | Leirá | Gletscher/trüb/geothermal, meiden | Dark-brown glacial torrent from the Sandfell glaciers of Mýrdalsjökull; prone to glacial floods | Crossing on F232 | Fish survey 2000; nattsa.is |
| 138.1 | Hólmsá | Gletscher/trüb/geothermal, meiden | Glacial at its core with runoff and spring water; clear only above the Jökulkvísl confluence | Bridge at Hrífunes, Drop bag 1 at km 138.5 | Fish surveys 2000 and 2012 |
| 143.1 | Kálfá | gemischt, nur wenn klar | Small low-flow brook joining Tungufljót at the farm Flaga; no type given. Dark water on imagery, but it drains farmland | Road bridge, farmland | Fish survey 2012; imagery |
| 144.8 | Tungufljót | Klarwasser, filtern | Pure runoff river (hrein dragá), clear-water; conductivity 53–89 µS/cm. Farmland around and you cross on a bridge | Bridge | Fish surveys 2000 and 2012 |
| 171.2 | Syðri-Ófæra | Klarwasser, filtern | Clear-water runoff river (bergvatnsá, dragá); conductivity 51–68 µS/cm | Bridge | Katla Geopark; fish survey 2012; Landsvirkjun 2022 |
| 180.1 | Strangakvísl | Klarwasser, filtern | Clear-water runoff river with spring influence (dragá með lindaráhrifum); conductivity 56–67 µS/cm; dark water on imagery | Ford; the organiser marks a "BIG CROSSING" at km 179.4, just before. Hólaskjól hut km 174.2 | Fish survey 2012; Landsvirkjun 2022; imagery |
| 191.5 | Jökuldalakvísl | nicht verifiziert | No source on its type. Spreads wide and shallow over sandy bars with quicksand in places; dark water on imagery at km 194 | Several branches to km 198.5 | icelandroadguide.com; fish survey 1999; imagery |
| 201.4 | Kirkjufellsós | Klarwasser, filtern | Listed among the small clear-water (bergvatn) streams entering Tungnaá; outflow of the lake Kirkjufellsvatn | Crossing on F208 | Fish survey 1999 (hafogvatn.is) |
| 209.0 | Jökulgilskvísl | Gletscher/trüb/geothermal, meiden | Meltwater from Torfajökull glacier patches plus Landmannalaugar hot-spring water (conductivity 96–111 µS/cm); river water there tastes strongly of iron | Bridge near Landmannalaugar | nat.is; fish survey 1999; cozycampers.is |
| 222.1 | Klukkugilskvísl | Quell-/Schneewasser | Headwater of Helliskvísl: cold springs and snow-patch meltwater | Braided crossing on F225 | nat.is |
| 227.6 | Helliskvísl | Quell-/Schneewasser | Cold springs and snow-patch meltwater; once glacial, ran clear by about 1940 | At Landmannahellir hut (km 228.1) | nat.is; Náttúrufræðingurinn 1953 |
| 233.9 | Helliskvísl + Rauðfossakvísl | Quell-/Schneewasser | Same spring-fed system. Last reliable water for 82 km: fill everything here | Two fords at Drop bag 2 (km 233.6) | is.wikipedia; fos.is |

### Abyss: relevante Querungen (ohne kleine Bachfurten und namenlose Durchlässe)

| km | Querung | Klasse | Tiefe | Hinweis | Bauwerk | Quelle |
|---|---|---|---|---|---|---|
| 15.03 | Fiská | deep | 35–60 cm, deeper holes | Organisers warn of deep water in spots: look for the shallowest line, sometimes via an island. Riders in 2021 called the first big crossing "hubs deep" | Ford | Organiser (komoot); 2021 race reports |
| 20.73 | Eystri-Rangá | dry |  | Road bridge on 2655 | Bridge | OSM bridge |
| 37.34 | Hraunkvísl | dry |  | Culvert under F210; looked dry on imagery | Culvert | OSM culvert |
| 59.71 | Laufalækur | shallow |  | Usually not very deep; the road crosses it several times and then runs in the stream bed for a stretch | Ford | OSM ford; synnatschke.de; themeeg.nl |
| 60.44 | Laufalækur | shallow |  | Second crossing | Ford | OSM ford |
| 61.75 | Laufalækur | shallow |  | OSM maps the road itself as a ford here; organiser marks a "BIG CROSSING" at km 62.4 | Road in stream bed | OSM ford way |
| 62.95 | Laufalækur | shallow |  | Last Laufalækur crossing before Markarfljót | Road in stream bed | OSM ford way |
| 63.41 | Markarfljót (upper) | deep | 50–90 cm | 50-60 cm at best, easily 80-90 cm, with strong current in the middle arm. Spread over several arms at the widest point it can be ~20 cm each. Cyclists found it too strong to wade in the evening and fine next morning | Ford, several arms | synnatschke.de; islandtour08.de; islandreise.info; themeeg.nl |
| 63.8 | Ljósá | deep | 50–90 cm | Almost as deep as Markarfljót, 300 m after it | Ford | synnatschke.de; OSM ford |
| 70.23 | Torfakvísl | shallow |  | Waded on a shallow ford by hikers; light-to-medium for 4x4s | Ford | Fréttatíminn 2015; islandtour08.de |
| 74.9 | Álftavatn outlet | shallow |  | Lake outlet; hikers cross it on a plank | Ford | OSM ford; Skurka |
| 74.97 | Álftavatn outlet | shallow |  | Second arm | Ford | OSM ford |
| 76.19 | Bratthálskvísl | medium | About 30 cm, 15 m wide | About shin-deep and 15 m wide in early August, very cold | Ford | Skurka; Laugavegur guides |
| 80.75 | Kaldaklofskvísl | dry |  | The course takes the footbridge ("BRIDGE LEFT" at km 80.2). The road ford beside it is 50-70 cm with big boulders | Footbridge | Organiser POI; synnatschke.de; epiciceland.net |
| 94.74 | Brennivínskvísl | braided |  | Mælifellssandur: a 2026 Abyss rider describes a 1-2 mile wade of glacial meltwater after the sand. Some days only trickles, but warm weather floods the plain within minutes; quicksand when wet | Ford, braided | Rodeo Labs report; island-forum.com; synnatschke.de |
| 94.84 | Brennivínskvísl | braided |  | Second arm | Ford, braided | OSM ford |
| 97.77 | Meltwater channel | braided |  | Seasonal channel on Mælifellssandur | Ford, intermittent | OSM ford |
| 108.64 | Bláfjallakvísl | medium | 20–40 cm | About 20-40 cm and mostly harmless, but the ford sits on the lip of Bláfjallafoss, 30 m upstream of the drop: do not get swept | Ford above a waterfall | synnatschke.de; OSM waterfall node |
| 120.51 | Innri-Bláfellsá | shallow |  | Small arm a car can drive through; F232 has only one notable ford (Bláfjallakvísl) | Ford | nordbilder.com; epiciceland.net |
| 121.22 | Ytri-Bláfellsá | dry |  |  | Bridge | OSM bridge |
| 122.75 | Jökulkvísl | dry |  |  | Bridge | OSM bridge |
| 135.86 | Leirá | dry |  |  | Bridge | OSM bridge; anywhereweroam.com |
| 138.06 | Hólmsá | dry |  | Hrífunes, Drop bag 1 at km 138.5 | Bridge | OSM bridge |
| 143.12 | Kálfá | dry |  |  | Bridge | OSM bridge |
| 144.79 | Tungufljót | dry |  |  | Bridge | OSM bridge |
| 171.19 | Syðri-Ófæra | dry |  |  | Bridge | OSM bridge |
| 180.09 | Strangakvísl | dry |  | The course file uses the hikers' footbridge next to the 40-60 cm road ford, yet the organiser marks a "BIG CROSSING" at km 179.4: ask at the briefing | Footbridge | OSM boardwalk bridge; epiciceland.net; organiser POI |
| 191.54 | Jökuldalakvísl | shallow |  | Wide and shallow over sandy bars, quicksand in places. F208 fords here are usually under 30 cm, up to about 40 cm after rain | Ford | icelandroadguide.com; iceland-dream.com; synnatschke.de |
| 192.11 | Jökuldalakvísl | shallow |  | Branch | Ford | OSM ford |
| 192.88 | Jökuldalakvísl | shallow |  | Branch | Ford | OSM ford |
| 194.13 | Jökuldalakvísl | shallow |  | Branch | Ford | OSM ford |
| 194.25 | Jökuldalakvísl | shallow |  | Branch | Ford | OSM ford |
| 194.78 | Jökuldalakvísl | shallow |  | Branch | Ford | OSM ford |
| 195.44 | Jökuldalakvísl | shallow |  | Branch | Crossing | OSM |
| 195.76 | Jökuldalakvísl | shallow |  | Branch | Ford | OSM ford |
| 195.83 | Jökuldalakvísl | shallow |  | Branch | Ford | OSM ford |
| 197.83 | Jökuldalakvísl | shallow |  | Branch | Ford | OSM ford |
| 198.5 | Jökuldalakvísl | shallow |  | Last branch | Ford | OSM ford |
| 201.36 | Kirkjufellsós | medium | Calm, wide pool | Wide, calm pool; where a rope is strung it marks the shallow side. Cars get stuck after heavy rain (rescue in July 2024) | Ford | depuertoenpuerto.com; mbl.is |
| 209.03 | Jökulgilskvísl | dry |  | Bridge since 1966 | Bridge | nat.is |
| 222.07 | Dómadalur stream | shallow |  | Very little water in the bed | Ford | nordbilder.com; OSM ford |
| 227.6 | Helliskvísl | dry |  | The old ford east of Landmannahellir got a culvert in 2023 | Culvert | fos.is; OSM culvert |
| 233.9 | Helliskvísl | medium | 30–40 cm | About 30-40 cm; wider than Rauðfossakvísl and deeper with snowmelt | Ford | touren-wegweiser.de; nordbilder.com |
| 233.96 | Rauðfossakvísl | medium | 30–40 cm | About 30-40 cm; uneven and sandy, deeper in places | Ford | touren-wegweiser.de; synnatschke.de |
| 309.98 | Eystri-Rangá | dry |  | Same bridge as km 20.7 | Bridge | OSM bridge |
| 315.68 | Fiská | deep | 35–60 cm, deeper holes | Second crossing of Fiská, same warnings as km 15 | Ford | Organiser (komoot) |

### Rift 200: benannte Flüsse, bewertet für Trinkwasser

| km | Fluss | Bewertung | Begründung | Querung | Quelle |
|---|---|---|---|---|---|
| 15.0 | Fiská | Klarwasser, filtern | Runoff river with spring character (dragá með lindáreinkennum), rising on Rauðnefsstaðafjall; grazing land around | Ford, also km 178.9 | Fish survey, laxakeldum.is |
| 20.7 | Eystri-Rangá | Gletscher/trüb/geothermal, meiden | Spring-fed at source but takes glacial water from Tindfjallajökull and turns glacier-tinted in melt | Bridge, also km 173.1 | Rangárþing eystra plan; laxakeldum.is |
| 37.2 | Hraunkvísl | nicht verifiziert | No source on its type. On satellite imagery the channel looks dry, so do not count on it at km 157 either | Culvert, also km 157.2 | Satellite imagery (Esri) |
| 82.55 | Rauðfossakvísl | Quell-/Schneewasser | Rises 6 km upstream from Rauðauga, a clear cold spring; the red riverbed is iron staining, not the water | Ford on F225 | Náttúrufræðistofnun 2022; hiticeland.com |
| 88.04 | Klukkugilskvísl | Quell-/Schneewasser | Headwater of Helliskvísl: cold springs and snow-patch meltwater | Culvert on F225 | nat.is |
| 90.87 | Helliskvísl | Quell-/Schneewasser | Cold springs and snow-patch meltwater; once glacial, ran clear by about 1940 | At Landmannahellir hut (km 92) | nat.is; Náttúrufræðingurinn 1953 |
| 97.2 | Helliskvísl + Rauðfossakvísl | Quell-/Schneewasser | Same spring-fed system. Last natural water you can count on until Fiská at km 178.9: the feeds at km 136 and 166 bridge the gap | Two fords at the drop bag (km 98) | is.wikipedia; fos.is |

### Rift 200: relevante Querungen (ohne kleine Bachfurten und namenlose Durchlässe)

| km | Querung | Klasse | Tiefe | Hinweis | Bauwerk | Quelle |
|---|---|---|---|---|---|---|
| 15.04 | Fiská | deep | Hub to knee, 35–60 cm | Ridden by most: a 2021 rider called it "hubs deep" and about 15 pedal strokes wide. The organiser warns of deep water in spots and says to pick the shallowest line. Runoff river, so it rises after rain | Ford, crossed twice (km 15 and 178.9) | Organiser (Komoot); 2021 race reports |
| 20.7 | Eystri-Rangá | dry |  | Road bridge on 2655 | Bridge | OSM bridge |
| 37.24 | Hraunkvísl | dry |  | Culvert under F210; looked dry on imagery | Culvert | OSM culvert |
| 82.55 | Rauðfossakvísl | deep | Knee-deep, about 40–50 cm | The outbound ford before the 15 km loop round Landmannahellir. A 2021 rider could not find a line and walked it knee-deep; the organiser lists it as a major crossing and published a video on how to cross it. Spring-fed, so the level is steady through the day | Ford on F225, into the loop | Organiser (Komoot, YouTube); 2021 race reports; OSM ford |
| 88.04 | Klukkugilskvísl | dry |  | Culvert under F225, 3 km before Landmannahellir | Culvert | OSM culvert |
| 90.87 | Helliskvísl | dry |  | The old ford east of Landmannahellir got a culvert in 2023 | Culvert | fos.is; OSM culvert |
| 97.17 | Helliskvísl | medium | Shin-deep, about 20–40 cm | Two arms 50 m apart (Helliskvísl, then Rauðfossakvísl) at the drop bag. The same 2021 rider rode this pass at about 20 cm; a 2026 rider rode it at speed and came out soaked. Both arms are spring-fed | Ford, out of the loop | Organiser (Komoot); 2021 and 2026 race reports; OSM ford |
| 97.22 | Rauðfossakvísl | medium | Shin-deep, about 20–40 cm | Second arm of the drop-bag crossing; the drop bag is right after it | Ford, out of the loop | OSM ford |
| 173.19 | Eystri-Rangá | dry |  | Road bridge on 2655 | Bridge | OSM bridge |
| 178.86 | Fiská | deep | Hub to knee, 35–60 cm | Ridden by most: a 2021 rider called it "hubs deep" and about 15 pedal strokes wide. The organiser warns of deep water in spots and says to pick the shallowest line. Runoff river, so it rises after rain | Ford, crossed twice (km 15 and 178.9) | Organiser (Komoot); 2021 race reports |

## 7. Methodik

### Strecke

- Ride with GPS liefert die Route als JSON unter `https://ridewithgps.com/routes/<id>.json`. Trackpunkte: `x` Länge, `y` Breite, `e` Höhe, `d` Distanz in m, `S` Oberfläche (unter 50 = befestigt, 1 = Asphalt; 56/57/59/62/68 = unbefestigt). Dazu `points_of_interest` und `course_points`.
- Suche: `/find/search.json?search[keywords]=…&search[models]=routes&search[start_location]=Hvolsvollur, Iceland&search[start_distance]=…`.
- Für die Seiten wurde der Track vereinfacht (Abyss 811 Punkte, Rift 944) und als Polyline (Genauigkeit 1e5) mit km-Deltas (0,1 km) und Höhe je km gespeichert. Prüfsummen: Abyss n=811, sumLa=5180486759, sumLn=-1561628842; Rift n=944, sumLa=6034249385, sumLn=-1855353249.

### Querungen

- OpenStreetMap über Overpass (`overpass-api.de`, `overpass.private.coffee`, `maps.mail.ru/osm/tools/overpass`). Abgefragt wurden `waterway`, `natural=water`, `ford`, `bridge` und `tunnel=culvert`.
- Querung = Schnitt eines Tracksegments mit einer Gewässergeometrie. Das Bauwerk ist der Furt-, Brücken- oder Durchlass-Tag im Umkreis von 60 m.
- Große `around`-Abfragen entlang der ganzen Strecke liefen oft in 502 oder Timeouts. Funktioniert haben kleine Kreise um einzelne Punkte, Bounding-Box-Abfragen für Teilstücke, Wiederholungen über mehrere Endpunkte mit Pausen und asynchrones Abfragen mit Polling.
- Abyss-Querungen ohne Furt-Tag gelten als Durchlass („No ford mapped in OpenStreetMap, likely a culvert“).
- Für den Rift 200 wurden die Abyss-Querungen auf den Rift-Track projiziert (Abstand unter 60 m, beide Richtungen der Hin- und Rückstraße). Die Rift-eigene Strecke km 56–99 wurde neu abgefragt.

### Flusstypen und Trinkwasser

- Isländische Typologie: *jökulá* (Gletscherfluss), *lindá* (Quellfluss), *dragá* (Abflussfluss aus Regen und Schnee), *bergvatn* (Klarwasser). Leitfähigkeit in µS/cm aus Fischereigutachten (hafogvatn.is) als Hinweis auf Herkunft.
- Bewertung: `good` Quell- oder Schneewasser, `ok` Klarwasser (filtern), `caut` gemischt (nur wenn klar), `unk` nicht verifiziert, `avoid` Gletscher, Schlamm oder Geothermal.
- Satellitenbilder: Esri World Imagery Export-Endpunkt (`server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/export?bbox=…&bboxSR=4326&imageSR=3857&size=640,480&format=jpg&f=image`), in 2×2-Rastern. Farbe ist nur ein schwacher Hinweis: Bláfjallakvísl wirkt in einer schattigen Schlucht dunkel, obwohl sie ein Gletscherfluss ist.
- Offizielle Gewässer-IDs (Veðurstofa ArcGIS `SurfaceWaterBodyLine_IS_20220322`), zum Beispiel Laufalækur IS103-872-R, Markarfljót 3 IS103-821-R, Ljósá IS103-604-R, Bratthálskvísl IS103-694-R, Helliskvísl IS103-853-R, Rauðfossakvísl IS103-860-R. Dieser Dienst hat kein Typfeld. `swbs_v2028_changes_isn93` hat eines, enthält aber nur 53 geänderte Objekte. Der EEA-WISE-Dienst (discodata) antwortete mit 503, daher konnte die offizielle Typisierung (RG = Gletscherfluss, ≥ 8 % Gletscheranteil) nicht abgeglichen werden.

### Tiefen

- Organisator (Komoot-Touren, YouTube-Video, POIs in der Streckendatei), Rennberichte 2021, 2022 und 2026, Wander- und 4x4-Führer (Laugavegur-Guides, synnatschke.de, islandtour08.de, nordbilder.com, touren-wegweiser.de, epiciceland.net, icelandroadguide.com u. a.).

## 8. Technik und Stolpersteine

- **Netz:** In der Cloud-Arbeitsumgebung des Chats sperrte die Shell OSM, Ride with GPS, Strava, Geofabrik, EEA usw. Alle Abrufe liefen daher per JavaScript im eingebauten Browser. Lokal in Claude Code sollten Python-Skripte diese Dienste direkt abfragen können.
- archive.org verlangt eine Bestätigung und wurde nicht genutzt. Strava-Aktivitäten sind ohne Login nicht lesbar. Die Download-Links auf der offiziellen Seite waren leer; die Route wurde über die RWGPS-Suche gefunden.
- **Seiten:** handgebautes HTML mit Inline-SVG (äquirektangulare Projektion auf 1000 Einheiten Breite). Kartenkacheln und externe Bilder werden von der Artefakt-CSP blockiert. Hell/Dunkel-Farben über CSS-Variablen; Tabellen mit der Klasse `.stack` werden auf Mobilgeräten gestapelt. Die Beschriftungsgröße skaliert über die Variable `--fs` (ResizeObserver). Kartenebenen „Crossing depth“ und „Drinking water“ per Umschalter, Tooltips per Hover, Fokus oder Klick.
- **Prüfung:** `rift200/tools/screenshot.py` (Playwright mit `/usr/bin/google-chrome`) rendert bei 1200 und 400 px, prüft horizontales Überlaufen und JavaScript-Fehler. Letzter Lauf: keine Fehler, kein Überlauf auf beiden Seiten.
- Behobene Fehler: Beschriftungen überlappten; der Markarfljót-Punkt lag unter Ljósá; die Furttabelle fasste eine Brücke und eine Furt gleichen Namens zusammen; das Höhenprofil zeichnete bei Breite 0 negative Rechtecke (jetzt abgefangen).

## 9. Dateien im Zip `rift-water-maps.zip`

| Datei | Inhalt |
|---|---|
| `abyss/track_simplified.json` | Abyss-Track: 811 Punkte als Polyline, km-Deltas, Höhe je km |
| `abyss/rift_track.json` | Rift-200-Track: 944 Punkte, gleiches Format |
| `abyss/crossings.py` | Alle Abyss-Querungen (`X`: km, Breite, Länge) und je Querung Tiefenklasse, Name, Bauwerk, Hinweis, Quelle (`C`) |
| `abyss/build_data.py` | Erzeugt `page_data.json` (Oberflächen, 26 Flüsse, Hütten, Drop Bags) und `Rift Abyss water waypoints.gpx` (44 Wegpunkte) |
| `abyss/rift_common.py` | Dekodiert den Rift-Track und projiziert Punkte darauf |
| `abyss/index.html` | Abyss-Seite; die Daten stehen inline als `const D = …` (Kopie von `page_data.json`, nach Änderungen von Hand ersetzen) |
| `rift200/build_rift.py` | Rift-200-Daten und `Rift 200 water and fords.gpx` (17 Wegpunkte); km 56–99 aus der OSM-Abfrage fest eingetragen |
| `rift200/template.html`, `css.txt`, `rift_script.js` | Seitenbausteine; `assemble.py` setzt sie mit `page_data.json` zu `index.html` zusammen |
| `rift200/tools/screenshot.py` | Playwright-Check: `python3 screenshot.py file:///…/index.html präfix` |

Neu bauen:

```
cd rift200 && python3 build_rift.py && python3 assemble.py
cd ../abyss && python3 build_data.py   # danach page_data.json als const D in index.html einsetzen
```

Beispielabfrage Overpass (Rift-eigene Strecke):

```
[out:json][timeout:60];
(way["waterway"](63.90,-19.47,64.05,-19.21);
 node["ford"](63.90,-19.47,64.05,-19.21);way["ford"](63.90,-19.47,64.05,-19.21);
 way["bridge"](63.90,-19.47,64.05,-19.21);way["tunnel"="culvert"](63.90,-19.47,64.05,-19.21););
out geom;
```

## 10. Veröffentlichte Seiten (claude.ai-Artefakte, privat)

| Titel | Link | Slug | Version |
|---|---|---|---|
| Abyss 330 water map | https://claude.ai/artifact/2s3K61Sx32pKcWwushBov8 | 0f15c07b-12fb-428d-b179-0a1e52d8c8d1 | 1797158405-ae22 |
| Rift 200 water map | https://claude.ai/artifact/1VNJ42sQdDnxSWecPXXArz | 03f5f2ce-0f77-46e3-ad64-37c3e2d60027 | 1797158406-30ad |

Zum Aktualisieren braucht man die aktuelle Version als Basis. Die Seiten sind privat, bis der Nutzer sie teilt.

## 11. Offene Punkte und mögliche nächste Schritte

- Sobald die Strecken für 2027 veröffentlicht sind: neue Dateien laden, mit den 2026er-Tracks vergleichen, Analyse für geänderte Abschnitte wiederholen.
- Nicht verifizierte Flüsse (Abyss): Hraunkvísl, Laufalækur, Torfakvísl, Bratthálskvísl, Jökuldalakvísl.
- Offizielle isländische Gewässertypisierung abgleichen, sobald der EEA-WISE-Dienst wieder läuft.
- Wasser an Hütten und Verpflegungsstellen prüfen (Álftavatn, Hvanngil, Hólaskjól, Landmannahellir).
- Strangakvísl km 180,1 (Abyss): Steg oder Furt? Beim Briefing klären.
- Abyss-Startzeit klären (19:00 laut offizieller Seite, Mitternacht laut einem Bericht von 2026).
- Kleine Unstimmigkeit in den Abyss-Daten: Die Querung bei km 222,07 heißt in `crossings.py` „Dómadalur stream“, in der Trinkwassertabelle steht dort Klukkugilskvísl. Prüfen und vereinheitlichen.
- Vor dem Rennen aktuelle Pegel und Straßenzustand prüfen (Vorschläge, nicht geprüft: Straßenkarte umferdin.is, Pegeldaten von vedur.is).

## 12. Wichtigste Quellen

- Offizielle Seite: therift.bike (u. a. /the-new-course: Abyss-Kontrollpunkte, Limits, Rift-200-Verpflegung)
- Routen: ridewithgps.com/routes/56488148 (Abyss), ridewithgps.com/routes/56543922 (Rift 200)
- Organisator auf Komoot: komoot.com/tour/62471038 und komoot.com/tour/74838013 (Furten-Highlights, Fiská „deep water in spots“, Drop Bag)
- Organisator-Video: „The Rift - River Crossing 2 - Rauðfossakvísl“ (YouTube)
- Rennberichte: bicycle.spinergy.com (2021), nofcksgivengravel.com (2021), TrainerRoad-Forum (2022), us.huntbikewheels.com „NYC x The Rift 2026“, rodeo-labs.com (Abyss 2026), cyclingnews.com (2026)
- Iceland Monitor (mbl.is, Dezember 2025): neue Abyss-Strecke mit Markarfljót-Furt
- Náttúrufræðistofnun, Memo 2022 zu Rauðfossar und Rauðauga (utgafa.ni.is); hiticeland.com (Rauðfossakvísl als Quellfluss)
- Fischerei- und Hydrologiegutachten (hafogvatn.is), nat.is, ÍSOR, Landsvirkjun 2022, Katla Geopark, almannavarnir.is
- OpenStreetMap über Overpass; Esri World Imagery; Veðurstofa Íslands ArcGIS-Dienste
