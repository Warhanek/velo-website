# Velo (Arbeitstitel)

Website mit Projekten und Artikeln zu Ausdauersport: Gravel und Rennrad, Triathlon, Wettkämpfe, Strecken und Trainingsmethoden. Gebaut mit [Astro](https://astro.build), veröffentlicht als Testseite auf GitHub Pages.

Erstes Projekt: **The Rift, Island** (Gravelrennen, The Abyss 330 km und The Rift 200), mit Flussquerungen, Furttiefen und Trinkwasser entlang der Strecke.

## Lokal starten

Voraussetzung: Node.js 22.23 oder neuer.

```powershell
npm install
npm run dev
```

Die Seite läuft dann unter http://localhost:4321. `npm run build` erzeugt die fertige Seite in `dist/`, `npm run preview` zeigt diesen Build an.

## Aufbau

| Pfad | Inhalt |
|---|---|
| `src/config.ts` | Name der Website (Arbeitstitel), Beschreibung, Themen, Schalter `indexable` |
| `src/content/projects/` | Projekte als MDX, eines pro Datei |
| `src/content/articles/` | Artikel als MDX; `project:` verknüpft einen Artikel mit seinem Projekt |
| `src/content.config.ts` | Felder (Frontmatter) für Projekte und Artikel |
| `src/pages/` | Seiten: Start, Projekte, Artikel, Themen, About, 404, robots.txt |
| `src/components/` | Kopf, Fuß, Karten, Kennzahlen, Downloads, Routen-Skizze |
| `src/components/rift/` | Karte, Höhenprofil und Tabellen für The Rift |
| `src/data/the-rift/` | Kartendaten (`abyss.json`, `rift200.json`) und Anzeige-Einstellungen (`routes.ts`) |
| `public/downloads/` | Dateien zum Herunterladen (GPX) |
| `research/the-rift/` | Recherche: Python-Skripte, Rohdaten, ursprüngliche Seiten und die ausführlichen Notizen (`README.md`) |

### Neuen Artikel anlegen

Neue Datei in `src/content/articles/`, zum Beispiel `mein-artikel.mdx`:

```mdx
---
title: Titel des Artikels
description: Ein bis zwei Sätze, erscheinen in Listen und als Einleitung.
pubDate: 2027-01-15
topics: [training]          # gravel, cycling, triathlon, endurance, racing, training
project: the-rift           # optional: gehört zu diesem Projekt
draft: true                 # optional: nur lokal sichtbar
---

Text in Markdown …
```

Die URL ergibt sich aus dem Dateinamen: `/articles/mein-artikel/`. Interne Links in MDX mit `link()` bauen (`import { url as link } from '../../lib/site'`), damit sie auch unter dem GitHub-Pages-Unterpfad funktionieren.

## Testseite: nicht in Suchmaschinen

Solange in `src/config.ts` `indexable: false` steht:

- trägt jede Seite `<meta name="robots" content="noindex, nofollow, …">`. Das ist der eigentliche Schutz: Google und Bing nehmen solche Seiten nicht in den Index auf.
- liefert `robots.txt` ein Verbot für alle Crawler außer Google und Bing (die müssen die Seiten lesen dürfen, um das noindex zu sehen). Achtung: Auf einer GitHub-Pages-Projektseite (`<user>.github.io/<repo>/`) liegt diese Datei nicht im Wurzelverzeichnis der Domain und wird von Crawlern ignoriert. Dort wirkt nur das noindex-Tag.
- gibt es keine Sitemap, und Kopf und Fuß zeigen „Preview“ bzw. einen Hinweis.

Wer den Link kennt, kann die Seite trotzdem öffnen. Ist das Repository öffentlich, ist auch der Quellcode auf GitHub sichtbar.

Zum Livegang `indexable: true` setzen.

## Veröffentlichen auf GitHub Pages

Der Workflow `.github/workflows/deploy.yml` baut die Seite bei jedem Push auf `main` und veröffentlicht sie. Einmalig im Repository: **Settings → Pages → Source: GitHub Actions**. Adresse und Unterpfad (`/<repo-name>`) setzt der Workflow selbst, in `astro.config.mjs` steht nichts Repo-Spezifisches.

Ein privates Repository mit GitHub Pages braucht ein kostenpflichtiges GitHub-Konto (Pro); mit dem kostenlosen Konto muss das Repository öffentlich sein. Die Seite selbst ist in beiden Fällen über ihre Adresse erreichbar.

## The Rift: Daten aktualisieren

Die Skripte in `research/the-rift/` erzeugen `page_data.json` und die GPX-Dateien (siehe `research/the-rift/README.md`, Abschnitt 9). Danach:

- `research/the-rift/abyss/page_data.json` → `src/data/the-rift/abyss.json`
- `research/the-rift/rift200/page_data.json` → `src/data/the-rift/rift200.json`
- GPX-Dateien → `public/downloads/the-rift/`

Beschriftungen und Legenden der Karten stehen in `src/data/the-rift/routes.ts`. Findet eine Beschriftung ihren Fluss oder ihre Querung nicht mehr in den Daten, bricht der Build mit einer Meldung ab.
