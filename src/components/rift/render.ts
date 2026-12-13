/**
 * Build-time rendering for the Rift water maps: the route map as SVG strings
 * (base, crossing-depth layer, drinking-water layer), the profile data and the ford rows.
 */
import type { Crossing, DepthClass, Label, RouteConfig, Verdict } from '../../data/the-rift/routes';

export const esc = (s: string | number) =>
  String(s).replace(/[&<>"']/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' })[c]!);

export const VERDICT_COLOR: Record<Verdict, string> = {
  good: 'var(--good)',
  ok: 'var(--ok)',
  caut: 'var(--caut)',
  unk: 'var(--unk)',
  avoid: 'var(--avoid)',
};
export const DEPTH_COLOR: Record<DepthClass, string> = {
  dry: 'var(--dry)',
  small: 'var(--small)',
  shallow: 'var(--shal)',
  medium: 'var(--med)',
  deep: 'var(--deep)',
  braided: 'var(--brd)',
};

const VERDICT_ORDER: Record<Verdict, number> = { unk: 0, ok: 1, avoid: 2, caut: 3, good: 4 };
const DEPTH_ORDER: Record<DepthClass, number> = { dry: 0, small: 1, shallow: 2, braided: 3, medium: 4, deep: 5 };
const DEPTH_RADIUS: Record<DepthClass, number> = { dry: 5, small: 5, shallow: 6.5, braided: 8, medium: 8.5, deep: 11 };

const label = (x: number, y: number, l: Label, fallback: string, cls = '') =>
  `<text${cls ? ` class="${cls}"` : ''} x="${x + l.dx}" y="${y + l.dy}" text-anchor="${l.anchor ?? 'start'}">${esc(l.text ?? fallback)}</text>`;

/** Tooltip markup, stored escaped in a data attribute and set as innerHTML on the client. */
const tip = (title: string, body: string) => esc(`<b>${esc(title)}</b>${body}`);

export function renderMap(cfg: RouteConfig) {
  const { data: D } = cfg;
  const fail = (what: string) => {
    throw new Error(`[${cfg.id} map] ${what} not found in the route data`);
  };

  // Route, split into polylines by surface.
  let base = '';
  let seg: string[] = [];
  let cls: string | null = null;
  const flush = () => {
    if (seg.length > 1 && cls)
      base += `<polyline points="${seg.join(' ')}" fill="none" stroke="${cfg.surfaceColors[cls] ?? 'var(--road)'}" stroke-width="${cls === 'p' ? 6 : 3.2}" stroke-linecap="round" stroke-linejoin="round"/>`;
  };
  for (const [x, y, , c] of D.route) {
    if (c !== cls) {
      flush();
      const last = seg[seg.length - 1];
      seg = last ? [last] : [];
      cls = c;
    }
    seg.push(`${x},${y}`);
  }
  flush();

  const extras = cfg.extras({
    at: (km) => D.route.reduce((a, b) => (Math.abs(b[2] - km) < Math.abs(a[2] - km) ? b : a)),
    between: (a, b) => {
      const pts = D.route.filter((r) => r[2] >= a && r[2] <= b);
      if (!pts.length) fail(`route between km ${a} and ${b}`);
      return pts;
    },
    crossing: (km) => D.cross.find((c) => c.km === km) ?? fail(`crossing at km ${km}`),
    esc,
  });
  base += extras.base ?? '';

  // Start, huts and drop bags as squares; feed stations as diamonds.
  for (const p of D.pois) {
    const [x, y] = p.xy;
    base += p.feed
      ? `<rect x="${x - 6}" y="${y - 6}" width="12" height="12" fill="var(--ink)" stroke="var(--panel)" stroke-width="2" transform="rotate(45 ${x} ${y})"><title>${esc(p.name)}, km ${p.km}</title></rect>`
      : `<rect x="${x - 5}" y="${y - 5}" width="10" height="10" fill="var(--panel)" stroke="var(--ink)" stroke-width="2"><title>${esc(p.name)}, km ${p.km}</title></rect>`;
  }
  for (const [name, l] of Object.entries(cfg.poiLabels)) {
    const p = D.pois.find((p) => p.name === name) ?? fail(`POI "${name}"`);
    base += label(p.xy[0], p.xy[1], l, name, 'poi');
  }

  // Drinking-water layer.
  let water = '';
  D.water
    .map((w, i) => [w, i] as const)
    .sort((a, b) => VERDICT_ORDER[a[0].v] - VERDICT_ORDER[b[0].v])
    .forEach(([w]) => {
      const [x, y] = w.xy;
      const vl = cfg.verdictLabels[w.v];
      water += `<g class="pt" tabindex="0" role="button" aria-label="${esc(`${w.name}, km ${w.km}, ${vl}`)}" data-tip="${tip(`${w.name} · km ${w.km}`, `${esc(vl)}<br>${esc(w.note)}<br><small>${esc(w.kind)}</small>`)}"><circle cx="${x}" cy="${y}" r="9" fill="${VERDICT_COLOR[w.v]}" stroke="var(--panel)" stroke-width="2.5"/></g>`;
    });
  for (const [name, l] of Object.entries(cfg.waterLabels)) {
    const ws = D.water.filter((w) => w.name === name);
    if (!ws.length) fail(`river "${name}"`);
    for (const w of ws) water += label(w.xy[0], w.xy[1], l, name);
  }
  water += extras.water ?? '';

  // Crossing-depth layer.
  let depth = '';
  D.cross
    .map((c, i) => [c, i] as const)
    .sort((a, b) => DEPTH_ORDER[a[0].cls] - DEPTH_ORDER[b[0].cls])
    .forEach(([c]) => {
      const [x, y] = c.xy;
      const r = DEPTH_RADIUS[c.cls];
      const dl = cfg.depthLabels[c.cls];
      const attrs = `class="pt" tabindex="0" role="button" aria-label="${esc(`${c.name}, km ${c.km}, ${dl}`)}" data-tip="${tip(`${c.name} · km ${c.km}`, `${esc(c.dt || dl)} · ${esc(c.kind)}${c.note ? `<br>${esc(c.note)}` : ''}`)}"`;
      depth +=
        c.cls === 'dry'
          ? `<g ${attrs}><rect x="${x - r}" y="${y - r}" width="${2 * r}" height="${2 * r}" rx="1.5" fill="${DEPTH_COLOR[c.cls]}" stroke="var(--panel)" stroke-width="2"/></g>`
          : `<g ${attrs}>${c.cls === 'deep' ? `<circle cx="${x}" cy="${y}" r="${r + 6}" fill="none" stroke="var(--deep)" stroke-width="2.5" opacity=".55"/>` : ''}<circle cx="${x}" cy="${y}" r="${r}" fill="${DEPTH_COLOR[c.cls]}" stroke="var(--panel)" stroke-width="2"/></g>`;
    });
  depth += extras.depth ?? '';
  for (const l of cfg.crossingLabels) {
    const c = D.cross.find((c) => c.km === l.km) ?? fail(`crossing at km ${l.km}`);
    depth += label(c.xy[0], c.xy[1], l, l.text);
  }

  const vb = { x: -cfg.pad, y: -cfg.pad, w: D.W + 2 * cfg.pad, h: D.H + 2 * cfg.pad };
  return { base, depth, water, viewBox: `${vb.x} ${vb.y} ${vb.w} ${vb.h}`, viewBoxWidth: vb.w };
}

export interface FordRow extends Crossing {
  km1: number;
  n: number;
  sameName: boolean;
}

/**
 * Crossings worth a row: wades and named structures. Small fords are counted, unnamed
 * culverts dropped. Neighbouring crossings of the same class merge: the same river
 * within 8 km, or any two within 200 m (two arms of one ford).
 */
export function fordRows(cfg: RouteConfig) {
  const rows: FordRow[] = [];
  let small = 0;
  for (const c of cfg.data.cross) {
    if (c.cls === 'small' || (c.cls === 'dry' && /^(Stream|Unnamed)/.test(c.name))) {
      if (c.cls === 'small') small++;
      continue;
    }
    const last = rows[rows.length - 1];
    if (last && c.cls === last.cls && ((last.name === c.name && c.km - last.km1 < 8) || c.km - last.km1 < 0.2)) {
      if (last.name !== c.name && !last.name.includes(c.name)) {
        last.name += ` + ${c.name}`;
        last.sameName = false;
      }
      last.km1 = c.km;
      last.n++;
      continue;
    }
    rows.push({ ...c, km1: c.km, n: 1, sameName: true });
  }
  return { rows, small };
}

/** Data the elevation profile needs on the client. */
export function profileData(cfg: RouteConfig) {
  return {
    maxK: cfg.maxK,
    elev: cfg.data.elev,
    cross: cfg.data.cross.map((c) => [c.km, c.cls]),
    water: cfg.data.water.map((w) => [w.km, w.v, w.name]),
    ...cfg.profile,
  };
}
