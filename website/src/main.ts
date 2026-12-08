import "./base.css";
import "./site.css";
import { loadData, type StudyData } from "./data";
import { readPrefs, writePrefs } from "./prefs";
import { downloadJson } from "./export";
import { Playback, reducedMotion } from "./playback";

type Unit = "edge" | "per_butterfly";
interface UnitVals { F1: number; F2: number; F3: number; F4: number; mu: number; sigma: number; r_s: number }
interface Snapshot {
  N_b: number; edges: number; butterflies: number; butterfly_edges: number;
  edge: UnitVals; per_butterfly: UnitVals;
  null: Record<Unit, { mean: number; sd: number; n: number }>;
  pearson_strength: number; D_edge: number; D_per_butterfly: number;
}
interface Summary { margin: number; null_perms: number; verdict: string }

const PREFS_KEY = "streaming-butterflies-prefs";
const status = document.querySelector<HTMLElement>("#status")!;
const errorBox = document.querySelector<HTMLElement>("#error")!;
const app = document.querySelector<HTMLElement>("#app")!;
const $ = <T extends HTMLElement>(s: string) => document.querySelector<T>(s)!;

const int = (n: number) => n.toLocaleString("en-US");
const f4 = (n: number) => n.toFixed(4);
const diff = (s: Snapshot, u: Unit) => (u === "edge" ? s.D_edge : s.D_per_butterfly);
const unitName = (u: Unit) => (u === "edge" ? "each butterfly edge once" : "weighted by butterfly count");

function pairs(el: HTMLElement, rows: [string, string][]): void {
  el.replaceChildren(...rows.flatMap(([k, v]) => {
    const dt = document.createElement("dt"); dt.textContent = k;
    const dd = document.createElement("dd"); dd.textContent = v;
    return [dt, dd];
  }));
}

function render(data: StudyData): void {
  const snaps = data.snapshots as Snapshot[];
  const summary = data.summary as Summary;
  const prefs = readPrefs(PREFS_KEY, { unit: "edge" as string, nb: snaps[snaps.length - 1].N_b as number });
  let unit: Unit = prefs.unit === "per_butterfly" ? "per_butterfly" : "edge";
  let idx = Math.max(0, snaps.findIndex((s) => s.N_b === prefs.nb));
  if (snaps[idx]?.N_b !== prefs.nb) idx = snaps.length - 1;
  let cmpIdx = idx === 0 ? 1 : 0;

  const hero = snaps[snaps.length - 1];
  pairs($("#hero-stub"), [
    ["Bursts read", int(hero.N_b)],
    ["Edges", int(hero.edges)],
    ["Butterflies", int(hero.butterflies)],
    ["Observed r_s", f4(hero.edge.r_s)],
    ["Null mean r_s", f4(hero.null.edge.mean)],
    ["Observed minus null", f4(hero.D_edge)],
  ]);

  const list = $("#snap-list");
  const buttons = snaps.map((s, i) => {
    const li = document.createElement("li");
    const b = document.createElement("button");
    b.type = "button"; b.dataset.nb = String(s.N_b);
    b.textContent = `${int(s.N_b)} bursts, ${int(s.edges)} edges`;
    b.addEventListener("click", () => select(i));
    li.append(b); list.append(li);
    return b;
  });

  const cmp = $<HTMLSelectElement>("#cmp");
  function fillCompare(): void {
    cmp.replaceChildren(...snaps.map((s, i) => {
      const o = document.createElement("option");
      o.value = String(i); o.textContent = `${int(s.N_b)} bursts`; o.disabled = i === idx; o.selected = i === cmpIdx;
      return o;
    }));
  }

  function update(): void {
    const s = snaps[idx];
    const v = s[unit];
    const nul = s.null[unit];
    const d = diff(s, unit);
    buttons.forEach((b, i) => b.setAttribute("aria-pressed", String(i === idx)));
    $("#ev-nb").textContent = int(s.N_b);
    pairs($("#ev"), [
      ["Counting unit", unitName(unit)],
      ["Edges", int(s.edges)],
      ["Edges in a butterfly", int(s.butterfly_edges)],
      ["Butterflies", int(s.butterflies)],
      ["Mean strength gap", v.mu.toFixed(1)],
      ["Gap standard deviation", v.sigma.toFixed(1)],
      ["Share of gaps at most the mean", f4(v.F1)],
      ["Observed r_s", f4(v.r_s)],
      [`Null mean r_s (${nul.n} shuffles)`, f4(nul.mean)],
      ["Null standard deviation", f4(nul.sd)],
      ["Observed minus null", f4(d)],
      ["Pearson of paired strengths", s.pearson_strength.toFixed(3)],
    ]);
    $("#ev-verdict").textContent = Math.abs(d) < summary.margin
      ? `Within the ${summary.margin} margin of the null at this snapshot.`
      : `Outside the ${summary.margin} margin of the null at this snapshot.`;
    if (cmpIdx === idx) cmpIdx = idx === 0 ? 1 : 0;
    fillCompare();
    const c = snaps[cmpIdx];
    const dc = diff(c, unit);
    $("#cmp-out").textContent = `${int(c.N_b)} bursts: observed r_s ${f4(c[unit].r_s)}, null mean ${f4(c.null[unit].mean)}, difference ${f4(dc)}. Change from the selected snapshot: r_s ${f4(c[unit].r_s - v.r_s)}, difference ${f4(dc - d)}.`;
    drawChart(snaps, unit, idx);
    writePrefs(PREFS_KEY, { unit, nb: s.N_b });
  }

  function select(i: number): void { idx = i; update(); }
  cmp.addEventListener("change", () => { cmpIdx = Number(cmp.value); update(); });
  document.querySelectorAll<HTMLInputElement>("input[name=unit]").forEach((r) => {
    r.checked = r.value === unit;
    r.addEventListener("change", () => { if (r.checked) { unit = r.value as Unit; update(); } });
  });

  const playBtn = $<HTMLButtonElement>("#play");
  const pauseBtn = $<HTMLButtonElement>("#pause");
  const playState = $("#playstate");
  const pb = new Playback(snaps.length, 900, (i) => select(i), (st) => { playState.textContent = st; pauseBtn.disabled = st !== "playing"; });
  pauseBtn.disabled = true;
  if (reducedMotion.matches) { playBtn.hidden = true; pauseBtn.hidden = true; playState.textContent = "showing the last snapshot"; }
  playBtn.addEventListener("click", () => { pb.reset(); pb.play(); });
  pauseBtn.addEventListener("click", () => pb.pause());

  $("#export").addEventListener("click", () => {
    const s = snaps[idx];
    const c = snaps[cmpIdx];
    const row = (x: Snapshot) => ({ N_b: x.N_b, edges: x.edges, butterflies: x.butterflies, r_s: x[unit].r_s, null_mean: x.null[unit].mean, null_sd: x.null[unit].sd, difference: diff(x, unit) });
    downloadJson(`butterfly-snapshot-${s.N_b}.json`, { unit, selected: row(s), compared: row(c), margin: summary.margin, within_margin: Math.abs(diff(s, unit)) < summary.margin, source: "results/extension/extension.json" }, data, ["C1", "C2", "C3", "C4", "C5"]);
  });

  update();
}

function drawChart(snaps: Snapshot[], unit: Unit, sel: number): void {
  const svg = document.querySelector<SVGSVGElement>("#chart")!;
  const W = 720, H = 300, L = 64, R = 24, T = 20, B = 48;
  const ys = snaps.flatMap((s) => [s[unit].r_s, s.null[unit].mean - 2 * s.null[unit].sd, s.null[unit].mean + 2 * s.null[unit].sd]);
  const lo = Math.floor(Math.min(...ys) * 100) / 100, hi = Math.ceil(Math.max(...ys) * 100) / 100;
  const x0 = snaps[0].N_b, x1 = snaps[snaps.length - 1].N_b;
  const x = (n: number) => L + ((n - x0) / (x1 - x0)) * (W - L - R);
  const y = (v: number) => T + (1 - (v - lo) / (hi - lo)) * (H - T - B);
  const ns = "http://www.w3.org/2000/svg";
  const el = (tag: string, attrs: Record<string, string | number>, text?: string) => {
    const e = document.createElementNS(ns, tag);
    for (const [k, v] of Object.entries(attrs)) e.setAttribute(k, String(v));
    if (text) e.textContent = text;
    return e;
  };
  const keep = [...svg.querySelectorAll("title, desc")];
  svg.replaceChildren(...keep);
  for (let v = lo; v <= hi + 1e-9; v += 0.01) {
    svg.append(el("line", { x1: L, x2: W - R, y1: y(v), y2: y(v), class: "grid" }));
    svg.append(el("text", { x: L - 8, y: y(v) + 4, "text-anchor": "end", class: "tick" }, v.toFixed(2)));
  }
  snaps.forEach((s, i) => {
    const m = s.null[unit].mean, sd = s.null[unit].sd, cx = x(s.N_b);
    svg.append(el("rect", { x: cx - 6, y: y(m + 2 * sd), width: 12, height: Math.max(1, y(m - 2 * sd) - y(m + 2 * sd)), class: "band" }));
    svg.append(el("line", { x1: cx - 9, x2: cx + 9, y1: y(m), y2: y(m), class: "nullmean" }));
    const g = el("use", { href: "#fly", x: cx - 8, y: y(s[unit].r_s) - 7, width: 16, height: 14, class: i === sel ? "obs sel" : "obs" });
    svg.append(g);
    if (i % 3 === 0 || i === snaps.length - 1) svg.append(el("text", { x: cx, y: H - B + 20, "text-anchor": "middle", class: "tick" }, `${(s.N_b / 1000).toFixed(1)}k`));
  });
  svg.append(el("text", { x: (L + W - R) / 2, y: H - 8, "text-anchor": "middle", class: "axis" }, "Bursts read (thousands)"));
  svg.append(el("text", { x: 14, y: T + (H - T - B) / 2, "text-anchor": "middle", class: "axis", transform: `rotate(-90 14 ${T + (H - T - B) / 2})` }, "r_s"));
  $("#chart-desc").textContent = `Observed r_s and null mean for ${snaps.length} snapshots, ${unitName(unit)}.`;
}

async function start(): Promise<void> {
  status.hidden = false;
  status.setAttribute("aria-busy", "true");
  status.textContent = "Loading saved results";
  errorBox.hidden = true;
  try {
    const data = await loadData();
    if (!Array.isArray(data.snapshots) || (data.snapshots as unknown[]).length < 2) throw new Error("unexpected data shape");
    render(data);
    app.hidden = false;
    app.setAttribute("data-ready", "");
    status.setAttribute("aria-busy", "false");
    status.textContent = "Saved results loaded";
    status.classList.add("done");
  } catch {
    status.setAttribute("aria-busy", "false");
    status.textContent = "";
    errorBox.hidden = false;
  }
}

document.querySelector("#retry")!.addEventListener("click", () => void start());
void start();
