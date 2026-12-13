# CLAUDE.md

Astro-Website (Astro 7, MDX, statisch) zu Ausdauersport: Projekte und Artikel. Details zu Aufbau, Testseiten-Modus und Deploy stehen in `README.md`.

## Wichtig

- Sprache: Die Seite, der Code und die GPX-Dateien sind auf Englisch. Der Nutzer schreibt Deutsch oder Englisch.
- Der Name der Website steht noch nicht fest: `SITE.name` in `src/config.ts` ist ein Arbeitstitel.
- Testseite: `SITE.indexable` bleibt `false`, bis der Nutzer den Livegang ausdrücklich will. Keine Sitemap, kein Canonical, solange das gilt.
- GitHub: Das Repository liegt auf dem persönlichen Konto des Nutzers (`Warhanek/velo-website`), nicht in einer Firmen-Organisation. Keine Firmenkonten oder -organisationen verwenden.
- Interne Links immer über `url()` aus `src/lib/site.ts` (in MDX als `import { url as link }`, weil MDX selbst `url` exportiert). Die Seite läuft auf GitHub Pages unter einem Unterpfad.
- Inhalte: neue Artikel in `src/content/articles/`, neue Projekte in `src/content/projects/`. Felder siehe `src/content.config.ts`.

## The Rift

- Ausführliche Recherche-Notizen (Ziel, Fakten, Methodik, offene Punkte): `research/the-rift/README.md`.
- Kartendaten: `src/data/the-rift/*.json` sind Kopien der `page_data.json` aus `research/the-rift/`. Anzeige-Einstellungen in `src/data/the-rift/routes.ts`, Rendering in `src/components/rift/render.ts`.
- Karte und Tabellen werden beim Build als HTML/SVG erzeugt; im Browser laufen nur Ebenen-Umschalter, Tooltips und Höhenprofil.

## Prüfen

- `npm run build` muss ohne Fehler durchlaufen.
- Mit Unterpfad testen: `$env:SITE_URL='https://example.github.io'; $env:BASE_PATH='/velo-website'; npm run build` und prüfen, dass keine Links ohne `/velo-website` in `dist/` stehen.
- Darstellung bei 1280 px und 375 px Breite prüfen (Karte scrollt mobil seitlich, Tabellen werden gestapelt).
