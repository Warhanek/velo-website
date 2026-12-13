/**
 * The Rift (Iceland): route data and display settings for the water and ford maps.
 *
 * abyss.json and rift200.json are the page_data.json files built by the scripts in
 * research/the-rift/ (abyss/build_data.py and rift200/build_rift.py). After a rebuild,
 * copy them here. Map x/y are pre-projected (equirectangular, 1000 units wide).
 */
import abyssJson from './abyss.json';
import rift200Json from './rift200.json';

export type RouteId = 'abyss' | 'rift200';
export type Verdict = 'good' | 'ok' | 'caut' | 'unk' | 'avoid';
export type DepthClass = 'dry' | 'small' | 'shallow' | 'medium' | 'deep' | 'braided';
type XY = [number, number];
type Anchor = 'start' | 'middle' | 'end';

export interface Water {
  km: number;
  name: string;
  v: Verdict;
  kind: string;
  note: string;
  src?: string;
  xy: XY;
  lat: number;
  lon: number;
}
export interface Crossing {
  km: number;
  lat: number;
  lon: number;
  cls: DepthClass;
  name: string;
  kind: string;
  note: string;
  src: string;
  dt: string;
  xy: XY;
}
export interface Poi {
  km: number;
  name: string;
  xy: XY;
  feed?: boolean;
}
export interface PageData {
  W: number;
  H: number;
  /** [x, y, km, surface]: p paved, g gravel/track, s black sand, c compacted */
  route: [number, number, number, string][];
  /** elevation in m, one value per km */
  elev: number[];
  water: Water[];
  pois: Poi[];
  cross: Crossing[];
}

export interface Label {
  dx: number;
  dy: number;
  anchor?: Anchor;
  text?: string;
}
export interface LegendItem {
  label: string;
  color: string;
  shape?: 'dot' | 'line' | 'square' | 'diamond' | 'outline';
}

export interface MapHelpers {
  /** route point closest to a kilometre */
  at: (km: number) => [number, number, number, string];
  /** route points within a kilometre range */
  between: (a: number, b: number) => [number, number, number, string][];
  /** crossing at an exact kilometre (as in the data) */
  crossing: (km: number) => Crossing;
  esc: (s: string | number) => string;
}

export interface RouteConfig {
  id: RouteId;
  name: string;
  data: PageData;
  maxK: number;
  pad: number;
  mapAria: string;
  surfaceColors: Record<string, string>;
  depthLabels: Record<DepthClass, string>;
  depthShort: Record<DepthClass, string>;
  verdictLabels: Record<Verdict, string>;
  poiLabels: Record<string, Label>;
  waterLabels: Record<string, Label>;
  crossingLabels: (Label & { km: number; text: string })[];
  extras: (h: MapHelpers) => { base?: string; depth?: string; water?: string };
  legendDepth: LegendItem[];
  legendWater: LegendItem[];
  profile: {
    axisEnd: number;
    steps: [narrow: number, wide: number];
    dryBands: [number, number][];
    dryLabel: [wide: string, narrow: string];
    asphalt: [number, number][];
    feeds: { km: number; title: string }[];
  };
  smallRow: { name: string; text: string };
  gpx: { href: string; label: string };
  track: { href: string; label: string };
}

const abyssData = abyssJson as unknown as PageData;
const rift200Data = rift200Json as unknown as PageData;

const VERDICT: Record<Verdict, string> = {
  good: 'Spring or snow-fed',
  ok: 'Clear-water river, filter',
  caut: 'Mixed, only if clear',
  unk: 'Not verified',
  avoid: 'Glacial, silty or geothermal, avoid',
};

const SHORT: Record<DepthClass, string> = {
  dry: 'Dry feet',
  small: 'No data',
  shallow: 'Under 30 cm',
  medium: '20–40 cm',
  deep: '40–90 cm',
  braided: 'Braided, long',
};

const L = {
  asphalt: { label: 'Asphalt', color: 'var(--pave)', shape: 'line' },
  gravel: { label: 'Gravel, track', color: 'var(--road)', shape: 'line' },
} satisfies Record<string, LegendItem>;

const abyss: RouteConfig = {
  id: 'abyss',
  name: 'The Abyss 330',
  data: abyssData,
  maxK: 330.7,
  pad: 30,
  mapAria: 'Map of the Abyss route with surface, river crossings and water points',
  surfaceColors: { p: 'var(--pave)', g: 'var(--road)', s: 'var(--sand)', c: 'var(--road)' },
  depthLabels: {
    dry: 'Bridge, footbridge or culvert',
    small: 'Small stream ford, no depth data',
    shallow: 'Shallow, under about 30 cm',
    medium: 'Shin to knee, about 20–40 cm',
    deep: 'Deep: knee or more, 40–90 cm',
    braided: 'Long braided wade, quicksand risk',
  },
  depthShort: SHORT,
  verdictLabels: VERDICT,
  poiLabels: {
    'Start / finish Hvolsvöllur': { dx: -6, dy: 40 },
    'Drop bag 1': { dx: -14, dy: -12, anchor: 'end' },
    'Drop bag 2': { dx: -12, dy: -10, anchor: 'end' },
    'Hólaskjól hut': { dx: 10, dy: -8 },
  },
  waterLabels: {
    'Markarfljót (upper)': { dx: 16, dy: -4, text: 'Markarfljót + Ljósá' },
    Strangakvísl: { dx: 12, dy: 14 },
    'Innri-Bláfellsá': { dx: 14, dy: 4 },
    Fiská: { dx: 12, dy: 16 },
    Brennivínskvísl: { dx: 0, dy: 24, anchor: 'middle' },
    Bláfjallakvísl: { dx: -14, dy: 4, anchor: 'end' },
    Leirá: { dx: -16, dy: 12, anchor: 'end' },
    Kirkjufellsós: { dx: 0, dy: -16, anchor: 'middle' },
    Jökulgilskvísl: { dx: 10, dy: -14 },
    Helliskvísl: { dx: 0, dy: -16, anchor: 'middle' },
    'Eystri-Rangá': { dx: 12, dy: -10 },
  },
  crossingLabels: [
    { km: 15.03, text: 'Fiská (×2)', dx: 14, dy: 18 },
    { km: 63.41, text: 'Markarfljót + Ljósá', dx: 18, dy: -6 },
    { km: 76.19, text: 'Bratthálskvísl', dx: -14, dy: 14, anchor: 'end' },
    { km: 80.75, text: 'Kaldaklofskvísl footbridge', dx: -14, dy: 8, anchor: 'end' },
    { km: 94.74, text: 'Mælifellssandur wade', dx: 0, dy: 26, anchor: 'middle' },
    { km: 108.64, text: 'Bláfjallakvísl, above waterfall', dx: -16, dy: 6, anchor: 'end' },
    { km: 180.09, text: 'Strangakvísl footbridge', dx: -14, dy: 6, anchor: 'end' },
    { km: 195.83, text: 'Jökuldalakvísl ×11', dx: 0, dy: 26, anchor: 'middle' },
    { km: 201.36, text: 'Kirkjufellsós', dx: 0, dy: -18, anchor: 'middle' },
    { km: 233.9, text: 'Helliskvísl + Rauðfossakvísl', dx: -16, dy: 22, anchor: 'end' },
  ],
  extras: ({ between }) => {
    const hekla = between(235, 294);
    const [x, y] = hekla[Math.floor(hekla.length / 2)];
    return { base: `<text x="${x - 12}" y="${y + 34}" text-anchor="end">Hekla: 59 km, no mapped water</text>` };
  },
  legendDepth: [
    L.asphalt,
    { label: 'Deep: knee or more, 40–90 cm', color: 'var(--deep)' },
    { label: 'Shin to knee, 20–40 cm', color: 'var(--med)' },
    { label: 'Long braided wade, quicksand', color: 'var(--brd)' },
    { label: 'Shallow, under 30 cm', color: 'var(--shal)' },
    { label: 'Small stream ford, no data', color: 'var(--small)' },
    { label: 'Bridge, footbridge or culvert', color: 'var(--dry)', shape: 'square' },
    { label: 'Start, hut or drop bag', color: 'var(--ink)', shape: 'outline' },
  ],
  legendWater: [
    L.asphalt,
    L.gravel,
    { label: 'Black sand', color: 'var(--sand)', shape: 'line' },
    { label: 'Spring or snow-fed', color: 'var(--good)' },
    { label: 'Clear-water river, filter', color: 'var(--ok)' },
    { label: 'Mixed, only if it runs clear', color: 'var(--caut)' },
    { label: 'Not verified', color: 'var(--unk)' },
    { label: 'Glacial, silty or geothermal, avoid', color: 'var(--avoid)' },
    { label: 'Start, hut or drop bag', color: 'var(--ink)', shape: 'outline' },
  ],
  profile: {
    axisEnd: 330,
    steps: [100, 50],
    dryBands: [
      [15, 120.5],
      [233.9, 315.7],
    ],
    dryLabel: ['no reliable water', 'no reliable water'],
    asphalt: [
      [0, 8],
      [144.6, 145.5],
      [322.7, 330.7],
    ],
    feeds: [
      { km: 272.7, title: 'Rift 200 feed km 272.7, not guaranteed for Abyss riders' },
      { km: 300.7, title: 'Rift 200 feed km 300.7, not guaranteed for Abyss riders' },
    ],
  },
  smallRow: {
    name: 'Small stream fords',
    text: 'Unnamed or minor streams mapped as fords or crossings; usually ankle to shin deep in summer',
  },
  gpx: { href: 'downloads/the-rift/abyss-330-water-waypoints.gpx', label: 'Abyss 330 water and ford waypoints (GPX, 44 points)' },
  track: { href: 'https://ridewithgps.com/routes/56488148', label: 'Rift330_20260701 on Ride with GPS' },
};

const rift200: RouteConfig = {
  id: 'rift200',
  name: 'The Rift 200',
  data: rift200Data,
  maxK: 193.9,
  pad: 34,
  mapAria: 'Map of the Rift 200 route with river crossings, water points and feed stations',
  surfaceColors: { p: 'var(--pave)', g: 'var(--road)' },
  depthLabels: {
    dry: 'Bridge or culvert',
    small: 'Small or seasonal stream, no depth data',
    shallow: 'Shallow, under about 30 cm',
    medium: 'Shin-deep, about 20–40 cm',
    deep: 'Deep: hub to knee, 35–60 cm',
    braided: 'Long braided wade',
  },
  depthShort: { ...SHORT, deep: '35–60 cm' },
  verdictLabels: { ...VERDICT, avoid: 'Glacial-tinted, avoid' },
  poiLabels: {
    'Start / finish Hvolsvöllur': { dx: -4, dy: -18 },
    'Feed 1 · water + nutrition': { dx: 12, dy: 24, text: 'Feed 1 km 30' },
    'Feed 5 · water + nutrition': { dx: -12, dy: -14, anchor: 'end', text: 'Feed 5 km 166' },
    'Feed 2 · 4 h cut-off': { dx: 16, dy: 6, text: 'Feed 2 km 58' },
    'Feed 3 · drop bag, 7 h cut-off': { dx: -18, dy: 8, anchor: 'end', text: 'Feed 3 + drop bag km 98' },
    'Feed 4 · 10.5 h cut-off': { dx: 0, dy: -16, anchor: 'middle', text: 'Feed 4 km 136' },
    'Landmannahellir hut': { dx: 6, dy: -12, anchor: 'end' },
  },
  waterLabels: {
    Fiská: { dx: 14, dy: 16 },
    'Eystri-Rangá': { dx: 14, dy: 4 },
    Hraunkvísl: { dx: 0, dy: -16, anchor: 'middle' },
  },
  crossingLabels: [{ km: 15.04, text: 'Fiská ×2, km 15 and 178.9', dx: 16, dy: 18 }],
  extras: ({ at, crossing, esc }) => {
    const [hx, hy] = at(145);
    const [x, y] = crossing(82.55).xy;
    const callout = (t1: string, t2: string) =>
      `<line x1="${x + 8}" y1="${y + 10}" x2="${x + 70}" y2="${y + 84}" stroke="var(--mute)" stroke-width="1.5"/>` +
      `<text x="1030" y="${y + 104}" text-anchor="end">${esc(t1)}</text>` +
      `<text x="1030" y="${y + 122}" text-anchor="end">${esc(t2)}</text>`;
    return {
      base: `<text x="${hx - 24}" y="${hy + 4}" text-anchor="end">Hekla: no natural water, km 98–157</text>`,
      water: callout('Spring-fed Helliskvísl system,', 'best water, km 82–97'),
      depth: callout('Rauðfossakvísl km 82.5: deep', 'Helliskvísl + Rauðfossakvísl km 97: shin'),
    };
  },
  legendDepth: [
    L.asphalt,
    { label: 'Deep: hub to knee, 35–60 cm', color: 'var(--deep)' },
    { label: 'Shin-deep, 20–40 cm', color: 'var(--med)' },
    { label: 'Small or seasonal stream', color: 'var(--small)' },
    { label: 'Bridge or culvert', color: 'var(--dry)', shape: 'square' },
    { label: 'Official feed station', color: 'var(--ink)', shape: 'diamond' },
    { label: 'Start or hut', color: 'var(--ink)', shape: 'outline' },
  ],
  legendWater: [
    L.asphalt,
    L.gravel,
    { label: 'Spring or snow-fed', color: 'var(--good)' },
    { label: 'Clear-water river, filter', color: 'var(--ok)' },
    { label: 'Not verified', color: 'var(--unk)' },
    { label: 'Glacial-tinted, avoid', color: 'var(--avoid)' },
    { label: 'Official feed station', color: 'var(--ink)', shape: 'diamond' },
    { label: 'Start or hut', color: 'var(--ink)', shape: 'outline' },
  ],
  profile: {
    axisEnd: 193.9,
    steps: [50, 25],
    dryBands: [
      [15, 82.5],
      [97.2, 178.9],
    ],
    dryLabel: ['no confirmed clear water', 'no clear water'],
    asphalt: [
      [0, 8],
      [185.9, 193.9],
    ],
    feeds: rift200Data.pois.filter((p) => p.feed).map((p) => ({ km: p.km, title: `${p.name}, km ${p.km}` })),
  },
  smallRow: {
    name: 'Small and seasonal stream fords',
    text: "Unnamed or minor streams mapped as fords or track crossings, including Fiská's side arm and Vatnsdalslækur next to both Fiská fords; usually ankle-deep or dry in summer",
  },
  gpx: { href: 'downloads/the-rift/rift-200-water-and-fords.gpx', label: 'Rift 200 water and ford waypoints (GPX, 17 points)' },
  track: { href: 'https://ridewithgps.com/routes/56543922', label: 'Rift200_20250619 on Ride with GPS' },
};

export const ROUTES: Record<RouteId, RouteConfig> = { abyss, rift200 };
