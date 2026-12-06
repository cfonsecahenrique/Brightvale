/*
 * Armisian Calendar — illustrated header for "The Armisian Calendar" note (Old Armis).
 *
 * Used from the note via:
 *   ```dataviewjs
 *   await dv.view("_system/views/armisian-calendar")
 *   ```
 * The note's frontmatter needs  cssclasses: [vh-page, vh-old-armis, vh-cal-page]
 * Styling lives in .obsidian/snippets/vault-home.css (section "Armisian Calendar").
 * The canon text stays in the note itself, below this block.
 */

const OLD_ARMIS_HOME = "Codex/Old Armis Campaign/Old Armis Home";
const PANTHEON = "_Armisian Pantheon";
const TIMELINE = "Timeline (Armis)";
const HERO_IMG = "Altars and temples"; // any image in Assets/ui/library/old-armis/, by name

// ─── The sacred week ──────────────────────────────────────────────────────────
// kind: "half" = half-holiday, "rest" = weekend
const DAYS = [
  { god: "Thalassos", dom: "Sea, storms, voyaging", text: "The week sets sail on the tide: harbour-libations, departures, the Tidemaster's sacred day.", tags: ["Half-holiday", "Spring tide"], kind: "half" },
  { god: "Kerdous", dom: "Trade, luck, travel", text: "Market day: trade, travel, messages and contracts.", tags: [] },
  { god: "Kothar", dom: "Forge, craft, fire", text: "Forge and workshop day; the Aetherweavers' working day.", tags: [] },
  { god: "Terra", dom: "Harvest, earth, seasons", text: "Field day: sowing and harvest work, calm waters.", tags: ["Neap tide"] },
  { god: "Setharis", dom: "Wisdom, writing, scribes", text: "Schools, scribes, archives and law-courts. Petitions to the oracle of Himilkos are lodged.", tags: [] },
  { god: "Elennē", dom: "Desire, love, beauty", text: "Weddings, feasts and beauty; the eve of full Delphi.", tags: [] },
  { god: "Aelun", dom: "Moon, night, dreams", text: "The night of oracles: dreams, omens, madness. The Delphi-readers' busiest night.", tags: ["Full Delphi", "Spring tide"] },
  { god: "Kythera", dom: "Mothers, childbirth, vengeance", text: "Mothers' day: births and naming rites, and vengeance owed.", tags: [] },
  { god: "Aetheon", dom: "War, soldiers, blood", text: "Muster and drill; soldiers are paid.", tags: [] },
  { god: "Korax", dom: "Ravens, secrets, margins", text: "The waning day: debts settled, secrets traded, refuse cleared. Kept at wayside shrines only.", tags: ["Neap tide"] },
  { god: "Anaru", dom: "Sky, thunder, kings, oaths", text: "No labour. Assemblies, royal courts, public feasts, oaths sworn under the open sky.", tags: ["Weekend"], kind: "rest" },
  { god: "Eanna", dom: "Death, passage, the dead", text: "The quiet day: ancestors, tombs and rest. Sailing is unlucky. Delphi's dark night is her threshold into the new week.", tags: ["Weekend", "Delphi vanishes"], kind: "rest" },
];
const ROMAN = ["I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X", "XI", "XII"];

const FEASTS = [
  { micro: "Spring · Thespis", title: "The Feast of Masks", link: "Thespis",
    text: "The youngest god has no day in the week, which is older than he is. He has the year's great theatre festival instead: work stops, whatever the weekday, and every city's theatre performs the myths." },
  { micro: "Spring · the great holiday", title: "The Opening of the Sea", link: "Thalassos",
    text: "The first fleets of the year are blessed out of harbour amid feasting and sacrifice. The great holiday of the Armisian year." },
  { micro: "Autumn", title: "The Closing of the Sea", link: "Eanna",
    text: "The sailing season ends. The year's dead-at-sea are mourned and the winter's vows are made." },
];

// ─── Helpers (same idiom as the vault-home view) ─────────────────────────────
const root = dv.container;
root.empty ? root.empty() : (root.innerHTML = "");
root.classList.add("vh-root", "vh-w-old-armis", "vh-cal");
const sourcePath = (dv.current && dv.current()?.file?.path) || "";
const NS = "http://www.w3.org/2000/svg";

function h(tag, cls, parent, text) {
  const el = document.createElement(tag);
  if (cls) el.className = cls;
  if (text != null) el.textContent = text;
  if (parent) parent.appendChild(el);
  return el;
}
function s(tag, attrs, parent, text) {
  const el = document.createElementNS(NS, tag);
  for (const k in attrs || {}) el.setAttribute(k, attrs[k]);
  if (text != null) el.textContent = text;
  if (parent) parent.appendChild(el);
  return el;
}
function resolve(linktext) {
  return app.metadataCache.getFirstLinkpathDest(linktext, sourcePath);
}
/** Behave like an Obsidian internal link, but only when the target note exists. */
function linkify(el, target) {
  const f = resolve(target);
  if (!f) return el;
  const linktext = f.path.replace(/\.md$/, "");
  el.classList.add("vh-link");
  el.setAttribute("role", "link");
  el.tabIndex = 0;
  const open = (evt) => {
    evt.preventDefault();
    evt.stopPropagation();
    app.workspace.openLinkText(linktext, sourcePath, evt.ctrlKey || evt.metaKey);
  };
  el.addEventListener("click", open);
  el.addEventListener("keydown", (e) => (e.key === "Enter" ? open(e) : null));
  el.addEventListener("mouseover", (event) =>
    app.workspace.trigger("hover-link", { event, source: "preview", hoverParent: root, targetEl: el, linktext, sourcePath })
  );
  return el;
}
function pill(parent, label, target, cls) {
  const p = h("span", "vh-pill " + (cls || ""), parent, label);
  if (target) linkify(p, target);
  return p;
}
function artUrl(name) {
  const want = name.toLowerCase();
  const f = app.vault.getFiles().find(
    (x) => x.path.startsWith("Assets/ui/library/") && /\.(png|jpe?g|webp)$/i.test(x.path) && x.basename.toLowerCase() === want
  );
  return f ? app.vault.getResourcePath(f) : "";
}
const SPARK = `<svg viewBox="0 0 24 24"><path d="M12 0 C13 8 16 11 24 12 C16 13 13 16 12 24 C11 16 8 13 0 12 C8 11 11 8 12 0Z" fill="currentColor"/></svg>`;
function divider(parent, label, caption) {
  const d = h("div", "vh-divider", parent);
  h("span", "vh-divider-label", d, label);
  if (caption) h("span", "vh-divider-caption", d, caption);
  h("span", "vh-divider-line", d);
  const sp = h("span", "vh-svg vh-spark", d);
  sp.innerHTML = SPARK;
  return d;
}

/** A moon disc at phase f (0 = new, 0.5 = full, waxing lit on the right). */
function moon(parent, cx, cy, r, f, cls) {
  const g = s("g", { class: "vh-cal-moon " + (cls || "") }, parent);
  s("circle", { cx, cy, r, class: "vh-cal-moon-dark" }, g);
  const ph = ((f % 1) + 1) % 1;
  if (ph > 0.015 && ph < 0.985) {
    const k = Math.cos(2 * Math.PI * ph); // 1 = new, -1 = full
    const right = ph < 0.5;
    const rx = Math.abs(k) * r;
    const outer = right ? 1 : 0;
    const term = k > 0 ? (right ? 0 : 1) : right ? 1 : 0;
    s("path", {
      d: `M ${cx} ${cy - r} A ${r} ${r} 0 0 ${outer} ${cx} ${cy + r} A ${rx} ${r} 0 0 ${term} ${cx} ${cy - r} Z`,
      class: "vh-cal-moon-lit",
    }, g);
  }
  s("circle", { cx, cy, r, class: "vh-cal-moon-rim" }, g);
  return g;
}
function moonIcon(parent, f, size, cls) {
  const svgEl = s("svg", { viewBox: "-12 -12 24 24", width: size, height: size, class: "vh-cal-moonicon " + (cls || "") }, null);
  moon(svgEl, 0, 0, 10, f);
  parent.appendChild(svgEl);
  return svgEl;
}

// Cross-highlighting between the astrolabe and the day cards
const hot = { sectors: [], cards: [] };
function setHot(i, on) {
  [hot.sectors[i], hot.cards[i]].forEach((el) => el && el.classList.toggle("is-hot", on));
}

// ─── Top bar ──────────────────────────────────────────────────────────────────
const bar = h("nav", "vh-topbar", root);
pill(bar, "← Old Armis", OLD_ARMIS_HOME, "vh-pill-ghost");
h("span", "vh-topbar-age", bar, "Old Armis · The Reckoning of Days");
const nav = h("span", "vh-topbar-nav", bar);
pill(nav, "The Pantheon", PANTHEON, "vh-pill-ghost");
pill(nav, "Timeline", TIMELINE, "vh-pill-ghost");

// ─── Hero ─────────────────────────────────────────────────────────────────────
const hero = h("section", "vh-hero vh-cal-hero", root);
const big = h("div", "vh-panel vh-hero-art", hero);
const heroUrl = artUrl(HERO_IMG);
if (heroUrl) big.style.backgroundImage = `url("${heroUrl}")`;
h("div", "vh-hero-numeral", big, "XII");
const vt = h("div", "vh-vertical-tag", big);
h("span", null, vt, "12 · 72 · 360");
h("span", "vh-vertical-dot", vt);
h("span", null, vt, "The Sacred Number");
const cap = h("div", "vh-hero-caption", big);
h("div", "vh-kicker", cap, "Kept by two moons, taught by Eanna");
h("h1", "vh-display", cap, "The Armisian Calendar");
h("p", "vh-hero-sub", cap, "Twelve days for the gods, kept by Delphi. Seventy-two for Aletes, counted as two months. Three hundred and sixty in the year.");

const side = h("div", "vh-hero-side", hero);

// The astrolabe: the twelve days around Delphi's phases, the planet and both moons at the centre
const astro = h("div", "vh-cal-astro", side);
const A = s("svg", { viewBox: "-200 -200 400 400", class: "vh-cal-astro-svg" }, astro);
s("circle", { cx: 0, cy: 0, r: 194, class: "vh-cal-ring-faint" }, A);
s("circle", { cx: 0, cy: 0, r: 188, class: "vh-cal-ring" }, A);
s("circle", { cx: 0, cy: 0, r: 146, class: "vh-cal-ring" }, A);
s("circle", { cx: 0, cy: 0, r: 112, class: "vh-cal-ring-faint" }, A);
const pt = (r, a) => [r * Math.sin(a), -r * Math.cos(a)];
function sectorPath(r0, r1, a0, a1) {
  const [x0, y0] = pt(r1, a0), [x1, y1] = pt(r1, a1), [x2, y2] = pt(r0, a1), [x3, y3] = pt(r0, a0);
  return `M ${x0} ${y0} A ${r1} ${r1} 0 0 1 ${x1} ${y1} L ${x2} ${y2} A ${r0} ${r0} 0 0 0 ${x3} ${y3} Z`;
}
DAYS.forEach((d, i) => {
  const step = (2 * Math.PI) / 12;
  const a0 = (i - 0.5) * step, a1 = (i + 0.5) * step, am = i * step;
  const g = s("g", { class: "vh-cal-sector" + (d.kind ? " is-" + d.kind : "") }, A);
  s("path", { d: sectorPath(146, 188, a0, a1), class: "vh-cal-sector-bg" }, g);
  if (d.kind === "half") s("path", { d: sectorPath(146, 188, a0, am), class: "vh-cal-sector-half" }, g);
  const [lx0, ly0] = pt(146, a0), [lx1, ly1] = pt(188, a0);
  s("line", { x1: lx0, y1: ly0, x2: lx1, y2: ly1, class: "vh-cal-tick" }, A);
  // Labels, kept upright
  let deg = (am * 180) / Math.PI;
  const flip = deg > 90 && deg < 270;
  const rot = flip ? deg + 180 : deg;
  const [nx, ny] = pt(176, am), [gx, gy] = pt(158, am);
  const order = flip ? [[gx, gy, "god"], [nx, ny, "num"]] : [[nx, ny, "num"], [gx, gy, "god"]];
  order.forEach(([x, y, kind]) => {
    const t = s("text", { x, y, transform: `rotate(${rot} ${x} ${y})`, class: "vh-cal-astro-" + kind, "text-anchor": "middle", "dominant-baseline": "central" }, g,
      kind === "num" ? ROMAN[i] : d.god.toUpperCase());
  });
  const [mx, my] = pt(129, am);
  moon(g, mx, my, 9, i / 12);
  g.addEventListener("mouseenter", () => setHot(i, true));
  g.addEventListener("mouseleave", () => setHot(i, false));
  linkify(g, d.god);
  hot.sectors[i] = g;
});
// Centre: the ringed planet, Delphi's orbit and Aletes' orbit, turning in step (12 : 72)
s("circle", { cx: 0, cy: 0, r: 52, class: "vh-cal-orbit" }, A);
s("circle", { cx: 0, cy: 0, r: 88, class: "vh-cal-orbit" }, A);
s("ellipse", { cx: 0, cy: 0, rx: 30, ry: 8, transform: "rotate(-18)", class: "vh-cal-planet-ring" }, A);
s("circle", { cx: 0, cy: 0, r: 15, class: "vh-cal-planet" }, A);
s("path", { d: "M -28.5 -0.6 A 30 8 0 0 0 28.5 0.6", transform: "rotate(-18)", class: "vh-cal-planet-ring vh-cal-planet-ring-front" }, A);
const delphi = s("g", { class: "vh-cal-orbiter vh-cal-orbiter-delphi" }, A);
s("circle", { cx: 0, cy: -52, r: 6.5, class: "vh-cal-moonball" }, delphi);
const second = s("g", { class: "vh-cal-orbiter vh-cal-orbiter-second" }, A);
s("circle", { cx: 0, cy: -88, r: 8.5, class: "vh-cal-moonball vh-cal-moonball-2" }, second);
s("text", { x: 0, y: 34, "text-anchor": "middle", class: "vh-cal-astro-centre" }, A, "AROS");
h("div", "vh-cal-astro-cap vh-micro", astro, "The week around Delphi · hover a day");

const ledger = h("div", "vh-panel vh-paper vh-cal-ledger", side);
h("div", "vh-micro", ledger, "The Reckoning");
const stats = h("div", "vh-stats", ledger);
[["12", "days in the sacred week, one turn of Delphi"], ["36", "days in a month"], ["72", "days in Aletes' cycle"], ["360", "days in the year"]].forEach(([n, l]) => {
  const st = h("div", "vh-stat", stats);
  h("span", "vh-stat-n", st, n);
  h("span", "vh-stat-l", st, l);
});

// ─── The sacred week ──────────────────────────────────────────────────────────
divider(root, "The Sacred Week", "twelve days, twelve gods, one turn of Delphi");
const grid = h("section", "vh-cal-days", root);
DAYS.forEach((d, i) => {
  const card = h("article", "vh-cal-day" + (d.kind ? " is-" + d.kind : ""), grid);
  const head = h("div", "vh-cal-day-head", card);
  h("span", "vh-cal-day-num", head, ROMAN[i]);
  moonIcon(head, i / 12, 26);
  const name = h("div", "vh-cal-day-god", card, d.god);
  linkify(name, d.god);
  h("div", "vh-cal-day-dom", card, d.dom);
  h("p", "vh-cal-day-text", card, d.text);
  if (d.tags.length) {
    const tags = h("div", "vh-cal-day-tags", card);
    d.tags.forEach((t) => h("span", "vh-cal-tag" + (/weekend|half/i.test(t) ? " is-strong" : ""), tags, t));
  }
  card.addEventListener("mouseenter", () => setHot(i, true));
  card.addEventListener("mouseleave", () => setHot(i, false));
  hot.cards[i] = card;
});

// ─── The months: a waxing and a waning month make one cycle of Aletes ─
divider(root, "The Months", "a waxing and a waning month: one turn of Aletes");
const month = h("section", "vh-panel vh-cal-month", root);
const NDAYS = 72, L = 112, CW = 15, W = L + NDAYS * CW + 8;
const M = s("svg", { viewBox: `0 0 ${W} 330`, class: "vh-cal-month-svg", preserveAspectRatio: "xMidYMid meet" }, month);
const colX = (d) => L + (d - 1) * CW; // left edge of day d (1..72)
for (let d = 1; d <= NDAYS; d++) {
  const wd = ((d - 1) % 12) + 1;
  if (wd >= 11) s("rect", { x: colX(d), y: 40, width: CW, height: 282, class: "vh-cal-col-rest" }, M);
  if (wd === 1) s("rect", { x: colX(d), y: 40, width: CW / 2, height: 282, class: "vh-cal-col-half" }, M);
}
[["Waxing month", 1], ["Waning month", 37]].forEach(([t, d]) =>
  s("text", { x: colX(d) + 18 * CW, y: 14, "text-anchor": "middle", class: "vh-cal-m-month" }, M, t)
);
for (let k = 0; k < 6; k++) {
  s("text", { x: colX(k * 12 + 1) + 6 * CW, y: 32, "text-anchor": "middle", class: "vh-cal-m-week" }, M, "Week " + ROMAN[k % 3]);
  if (k) s("line", { x1: colX(k * 12 + 1), y1: k === 3 ? 2 : 22, x2: colX(k * 12 + 1), y2: 322, class: k === 3 ? "vh-cal-m-sep is-month" : "vh-cal-m-sep" }, M);
}
[["Day", 56], ["Delphi", 84], ["Aletes", 112], ["Tidal range", 250]].forEach(([t, y]) =>
  s("text", { x: 0, y, class: "vh-cal-m-label", "dominant-baseline": "central" }, M, t)
);
for (let d = 1; d <= NDAYS; d++) {
  const cx = colX(d) + CW / 2, md = ((d - 1) % 36) + 1;
  if ((md - 1) % 6 === 0)
    s("text", { x: cx, y: 56, "text-anchor": "middle", "dominant-baseline": "central", class: "vh-cal-m-day" + (md === 1 ? " is-great" : "") }, M, String(md));
  moon(M, cx, 84, 6, (d - 1) / 12);
  moon(M, cx, 112, 5, (d - 1) / 72, "vh-cal-moon-2");
}
// Tidal range: sun + Delphi + Aletes (relative pulls 0.56 : 1.67 : 0.06 for Aros at 0.85 Earth masses).
// Range ∝ |S + D·e^{2i·e1} + O·e^{2i·e2}|, elongations measured from the night of two dark moons.
const PULL = { sun: 0.557, delphi: 1.666, second: 0.062 };
const amp = (t) => {
  const e1 = (2 * Math.PI * t) / 12, e2 = (2 * Math.PI * t) / 72;
  const re = PULL.sun + PULL.delphi * Math.cos(2 * e1) + PULL.second * Math.cos(2 * e2);
  const im = PULL.delphi * Math.sin(2 * e1) + PULL.second * Math.sin(2 * e2);
  return Math.hypot(re, im);
};
const base = 318, crest = 150, aMax = PULL.sun + PULL.delphi + PULL.second;
const ty = (a) => base - (a / aMax) * (base - crest);
const tx = (t) => colX(1) + CW / 2 + t * CW;
let line = "";
for (let t = -0.5; t <= NDAYS - 0.5 + 1e-6; t += 0.125) line += `${line ? "L" : "M"} ${tx(t).toFixed(1)} ${ty(amp(t)).toFixed(1)} `;
const defs = s("defs", {}, M);
const grad = s("linearGradient", { id: "vh-cal-tide-grad", x1: 0, y1: 0, x2: 0, y2: 1 }, defs);
s("stop", { offset: "0%", "stop-color": "#3fb6b0", "stop-opacity": ".55" }, grad);
s("stop", { offset: "100%", "stop-color": "#3fb6b0", "stop-opacity": "0" }, grad);
s("path", { d: `${line} L ${tx(NDAYS - 0.5)} ${base} L ${tx(-0.5)} ${base} Z`, fill: "url(#vh-cal-tide-grad)" }, M);
s("path", { d: line, class: "vh-cal-tide-line" }, M);
s("line", { x1: tx(-0.5), y1: base, x2: tx(NDAYS - 0.5), y2: base, class: "vh-cal-m-base" }, M);
// Earth's spring tide for scale
const ey = ty(1.46);
s("line", { x1: tx(-0.5), y1: ey, x2: tx(NDAYS - 0.5), y2: ey, class: "vh-cal-earth-line" }, M);
s("text", { x: 0, y: ey, "dominant-baseline": "central", class: "vh-cal-m-label vh-cal-m-earth" }, M, "Earth's springs");
const legend = h("div", "vh-cal-month-legend", month);
[["vh-cal-key-rest", "Weekend (Anaru, Eanna)"], ["vh-cal-key-half", "Thalassos's half-holiday"], ["vh-cal-key-month", "Month boundary: Aletes full"]].forEach(([c, t]) => {
  const k = h("span", "vh-cal-key", legend);
  h("span", "vh-cal-key-swatch " + c, k);
  h("span", null, k, t);
});
h("p", "vh-cal-month-note", month,
  "Delphi drives the sea: spring tides on Thalassos's and Aelun's days, neaps on Terra's and Korax's, the same every week, and well above Earth's. The curve is the height of that swing, not the hour-by-hour tide. Aletes is too small and far to move the water; it keeps the months, not the tides.");

// ─── Feasts outside the week ──────────────────────────────────────────────────
divider(root, "Feasts of the Year", "for the god without a day, and for the sea");
const feasts = h("section", "vh-cal-feasts", root);
FEASTS.forEach((f, i) => {
  const c = h("article", "vh-cal-feast", feasts);
  h("span", "vh-cal-feast-num", c, ROMAN[i]);
  h("div", "vh-micro", c, f.micro);
  h("h3", "vh-cal-feast-title", c, f.title);
  h("p", "vh-cal-feast-text", c, f.text);
  const p = h("div", "vh-pills", c);
  if (resolve(f.link)) pill(p, f.link, f.link, "vh-pill-ghost");
});

// Hand-off to the written canon below
const foot = h("div", "vh-footer vh-cal-foot", root);
const sp1 = h("span", "vh-svg vh-spark", foot); sp1.innerHTML = SPARK;
h("span", "vh-footer-text", foot, "The canon, the tides and the politics of the week follow.");
const sp2 = h("span", "vh-svg vh-spark", foot); sp2.innerHTML = SPARK;
