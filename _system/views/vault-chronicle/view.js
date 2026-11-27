/*
 * The Chronicle — one long, vertically explorable timeline of Emberdawn.
 *
 * Used from a note via:
 *   ```dataviewjs
 *   await dv.view("_system/views/vault-chronicle")
 *   ```
 * It reads the three timeline notes below LIVE, so editing their tables updates the page:
 *   - Deep History Timeline (deep time, up to the Founding)
 *   - Timeline (Armis)       (0 AF to the Apostasy)
 *   - Timeline (Brightvale)  (0 AA to the present)
 * Styling lives in .obsidian/snippets/vault-home.css (section "The Chronicle").
 */

const SOURCES = {
  deep: "Codex/Cosmology/Deep History Timeline.md",
  armis: "Codex/Old Armis Campaign/Worldbuilding/History_and_Lore/Timeline (Armis).md",
  bv: "Codex/Brightvale Campaign/Worldbuilding/History_and_Lore/Timeline.md",
};
const HOME = "Home";
const APOSTASY_AF = 5950;

// Bands, oldest first. `min` is the earliest key (years relative to the Apostasy) in the band.
const BANDS = [
  { id: "deep", world: "cosmos", numeral: "·", title: "Before Memory", caption: "eons, to 36,000 years before the Apostasy", min: -Infinity },
  { id: "ancients", world: "cosmos", numeral: "·", title: "The First Cycle", caption: "the Age of the Ancients, 36,000 – 24,000 years before the Apostasy", min: -36000 },
  { id: "ruin", world: "cosmos", numeral: "·", title: "The Second Cycle", caption: "the Falling Sky and the Demon War, 24,000 – 12,000 years before the Apostasy", min: -24000 },
  { id: "heroes", world: "cosmos", numeral: "·", title: "The Age of Heroes", caption: "from the Departure to the Founding", min: -12000 },
  { id: "armis", world: "old-armis", numeral: "I", title: "The Armisian Age", caption: "0 – 5000 AF", min: -APOSTASY_AF },
  { id: "apex", world: "shattered-crown", numeral: "II", title: "The Sundering & the Apex Wars", caption: "5000 – 5950 AF", min: 5000 - APOSTASY_AF },
  { id: "umbra", world: "brightvale", numeral: "III", title: "The Age of Umbra", caption: "0 AA to the present", min: Infinity },
];

// Deep-history rows whose "When" can't be read as a number, by event name.
const DEEP_KEYS = {
  "The Arrival": -2.0e8,
  "The Garden": -1.9e8,
  "The Garden Era": -1.0e6,
  "The Isolation": -47000,
  "The Age of Heroes": -11900,
  "The Age of Umbra": 0.5,
};
// Turning points get a larger card.
const MAJOR = /^(The Arrival|The First Star|The Dimming|The Falling Sky|The Fall of the First Civilizations|The Summoning|The Departure|The Coming of the Wanderer|The Founding|The Great Eruption|The Aetherweave Awakening|★ Campaign Start|The Sack of|The Pattisian Apotheosis|The Apex Wars|The Apostasy|The Sacrifice|Birth of the Council|The Silent Sovereignty)/;

// ─── Helpers ──────────────────────────────────────────────────────────────────
const root = dv.container;
root.empty ? root.empty() : (root.innerHTML = "");
const sourcePath = (dv.current && dv.current()?.file?.path) || "";

function h(tag, cls, parent, text) {
  const el = document.createElement(tag);
  if (cls) el.className = cls;
  if (text != null) el.textContent = text;
  if (parent) parent.appendChild(el);
  return el;
}
function linkify(el, target) {
  const linktext = target.replace(/\.md$/, "");
  el.classList.add("vh-link");
  el.setAttribute("data-href", linktext);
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
const esc = (s) => s.replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;");
/** Plain text of a table cell (for dates, names, search). */
function plain(md) {
  return md
    .replace(/\[\[([^\]|]+)\|([^\]]+)\]\]/g, "$2")
    .replace(/\[\[([^\]]+)\]\]/g, (_, t) => t.split("/").pop())
    .replace(/\*\*|__|\*|_/g, "")
    .trim();
}
/** A tiny inline-markdown renderer: wikilinks, bold, italics. */
function inline(md, parent) {
  const links = [];
  let s = md.replace(/\[\[([^\]]+)\]\]/g, (_, inner) => {
    const [target, alias] = inner.split("|");
    links.push(target.trim());
    return `\u0000${links.length - 1}\u0001${esc(alias ?? target.split("/").pop())}\u0002`;
  });
  s = esc(s)
    .replace(/\*\*(.+?)\*\*/g, "<b>$1</b>")
    .replace(/(^|[^*\w])\*(?!\s)(.+?)\*(?!\w)/g, "$1<i>$2</i>")
    .replace(/\u0000(\d+)\u0001(.*?)\u0002/g, (_, i, label) => `<span class="vh-tl-wl" data-i="${i}">${label}</span>`);
  parent.innerHTML = s;
  parent.querySelectorAll(".vh-tl-wl").forEach((el) => linkify(el, links[+el.dataset.i]));
  return parent;
}
function fmtSpan(years) {
  if (years >= 1e6) return `${+(years / 1e6).toFixed(1)} million years`;
  if (years >= 10000) return `${Math.round(years / 1000).toLocaleString("en-GB")},000 years`;
  if (years >= 1000) return `${(Math.round(years / 100) * 100).toLocaleString("en-GB")} years`;
  return `${Math.round(years)} years`;
}

// ─── Reading the timeline tables ──────────────────────────────────────────────
async function readTable(path) {
  const file = app.vault.getAbstractFileByPath(path);
  if (!file) return { rows: [], text: "" };
  const text = await app.vault.cachedRead(file);
  const lines = text.split(/\r?\n/);
  const rows = [];
  let inTable = false, seenSep = false;
  for (const line of lines) {
    const t = line.trim();
    if (!t.startsWith("|")) {
      if (inTable) break;
      continue;
    }
    inTable = true;
    if (/^\|\s*:?-{2,}/.test(t)) { seenSep = true; continue; }
    if (!seenSep) continue; // header row
    const cells = t.replace(/^\|/, "").replace(/\|\s*$/, "").split(/(?<!\\)\|/).map((c) => c.replace(/\\\|/g, "|").trim());
    rows.push(cells);
  }
  return { rows, text };
}

function deepKey(when, name) {
  const fixed = Object.keys(DEEP_KEYS).find((k) => name === k || name.startsWith(k + " ("));
  if (fixed) return { key: DEEP_KEYS[fixed], exact: false };
  const n = (re) => { const m = when.match(re); return m ? parseFloat(m[1].replace(/,/g, "")) : null; };
  let v;
  if ((v = n(/([\d.,]+)\s*million/)) != null) return { key: -v * 1e6, exact: true };
  if ((v = n(/([\d,]+)\s*YAC/)) != null) return { key: v - 12000, exact: true };
  if ((v = n(/([\d,]+)\s*(?:–|-)\s*[\d,]+\s*years ago/)) != null) return { key: -v, exact: true };
  if ((v = n(/([\d,]+)\s*years ago/)) != null) return { key: -v, exact: true };
  if ((v = n(/([\d,]+)\s*AF/)) != null) return { key: v - APOSTASY_AF, exact: true };
  return null;
}

async function collect() {
  const events = [];
  // Deep time — everything before the Founding, plus the opening of the Age of Umbra.
  const deep = await readTable(SOURCES.deep);
  let i = 0;
  const deepRows = deep.rows.map(([when = "", event = "", summary = ""]) => {
    const name = plain(event);
    const k = deepKey(plain(when), name) || { key: NaN, exact: false };
    return { src: "deep", when: plain(when), era: "", event, name, summary, key: k.key, exact: k.exact, order: i++ };
  });
  deepRows
    .filter((e) => !isNaN(e.key) && (e.key < -APOSTASY_AF || e.name.startsWith("The Age of Umbra")))
    .sort((a, b) => a.key - b.key || a.order - b.order)
    .forEach((e) => events.push(e));
  const umbraOpen = events.findIndex((e) => e.name.startsWith("The Age of Umbra"));
  const umbraRow = umbraOpen >= 0 ? events.splice(umbraOpen, 1)[0] : null;

  // The Armisian calendar — kept in the note's own order.
  const armis = await readTable(SOURCES.armis);
  let last = -APOSTASY_AF;
  armis.rows.forEach(([year = "", era = "", event = "", notes = ""]) => {
    const y = plain(year);
    if (/\bYA\b/.test(y)) return; // already told in deep time
    const m = y.match(/(\d[\d,]*)/);
    const exact = !!m && /^(c\.\s*|~)?\d/.test(y);
    const key = m ? parseFloat(m[1].replace(/,/g, "")) - APOSTASY_AF : last;
    last = key;
    const when = !m ? y : /→$/.test(y) ? y.replace(/\s*→$/, " AF →") : `${y} AF`;
    events.push({ src: "armis", when, era: plain(era), event, name: plain(event), summary: notes, key, exact });
  });

  // After the Apostasy.
  const bv = await readTable(SOURCES.bv);
  if (umbraRow) events.push({ ...umbraRow, band: "umbra" });
  let lastAA = 0;
  bv.rows.forEach(([year = "", era = "", event = "", sig = ""]) => {
    const y = plain(year);
    const name = plain(event);
    if (name === "The Apostasy") return; // already the hinge of the Armisian timeline
    const m = y.match(/(\d+)/);
    const key = m ? +m[1] : lastAA;
    lastAA = key;
    events.push({ src: "bv", when: m ? `${y} AA` : y, era: plain(era), event, name, summary: sig, key, exact: !!m, band: "umbra" });
  });
  const now = (bv.text.match(/current year is \*\*(\d+)\s*AA/) || [])[1];

  // Assign bands. The list is already in order, so a band never moves backwards, and an
  // undated row ("recent", "before 5000") stays in the band of the row before it.
  let bandIdx = 0;
  events.forEach((e) => {
    if (e.band) return;
    let idx = 0;
    BANDS.forEach((band, j) => { if (band.min !== Infinity && e.key >= band.min) idx = j; });
    if (e.exact || e.src === "deep") bandIdx = Math.max(bandIdx, idx);
    e.band = BANDS[bandIdx].id;
  });
  return { events, now };
}

// ─── Rendering ────────────────────────────────────────────────────────────────
async function render() {
  root.classList.add("vh-root", "vh-chronicle");
  const { events, now } = await collect();

  // Header
  const head = h("header", "vh-tl-head", root);
  h("div", "vh-micro", head, "The Codex of Emberdawn");
  h("h1", "vh-display vh-tl-title", head, "The Chronicle");
  h("p", "vh-tl-sub", head, "Everything that happened, oldest first: from the gods' arrival, through the Armisian Age, to the Vale under the Beacon. Scroll down through time.");
  const tools = h("div", "vh-tl-tools", head);
  const search = h("input", "vh-tl-search", tools);
  search.type = "search";
  search.placeholder = "Find an event, a god, a city…";
  const count = h("span", "vh-tl-count", tools, `${events.length} events`);
  const back = h("span", "vh-pill vh-pill-ghost", tools, "← Home");
  linkify(back, HOME);

  const layout = h("div", "vh-tl-layout", root);

  // Side rail: one stop per band, highlights as you scroll.
  const rail = h("nav", "vh-tl-rail", layout);
  const railStops = {};
  const body = h("div", "vh-tl-body", layout);
  const sections = {};
  BANDS.forEach((b) => {
    const list = events.filter((e) => e.band === b.id);
    if (!list.length) return;
    const stop = h("div", `vh-tl-stop vh-w-${b.world}`, rail);
    h("span", "vh-tl-stop-dot", stop);
    h("span", "vh-tl-stop-label", stop, b.title);
    railStops[b.id] = stop;

    const sec = h("section", `vh-tl-band vh-w-${b.world}`, body);
    sec.dataset.band = b.id;
    sections[b.id] = sec;
    stop.addEventListener("click", () => sec.scrollIntoView({ behavior: "smooth", block: "start" }));
    const bh = h("div", "vh-tl-band-head", sec);
    h("span", "vh-tl-band-num", bh, b.numeral);
    const bt = h("div", "vh-tl-band-text", bh);
    h("h2", "vh-tl-band-title", bt, b.title);
    h("div", "vh-tl-band-cap", bt, b.caption);

    const spine = h("div", "vh-tl-spine", sec);
    let prev = null;
    list.forEach((e, idx) => {
      // Proportional pause between events: longer gaps, more breathing room.
      if (prev && prev.exact && e.exact && e.key > prev.key) {
        const diff = e.key - prev.key;
        const threshold = b.id === "umbra" ? 40 : 300;
        if (diff >= threshold) {
          const gap = h("div", "vh-tl-gap", spine);
          gap.style.height = `${Math.round(24 + 22 * Math.log10(diff))}px`;
          h("span", "vh-tl-gap-label", gap, `≈ ${fmtSpan(diff)} pass`);
        }
      }
      const item = h("div", "vh-tl-item" + (MAJOR.test(e.name) ? " vh-tl-major" : "") + (idx % 2 ? " vh-tl-right" : " vh-tl-left"), spine);
      item.dataset.search = `${e.when} ${e.era} ${e.name} ${plain(e.summary)}`.toLowerCase();
      h("span", "vh-tl-node", item);
      const card = h("article", "vh-tl-card", item);
      const meta = h("div", "vh-tl-meta", card);
      h("span", "vh-tl-date", meta, e.when || "—");
      if (e.era && e.era !== "—") h("span", "vh-tl-era", meta, e.era);
      const title = h("h3", "vh-tl-event", card);
      inline(e.event.replace(/^\*\*(.*)\*\*$/, "$1"), title);
      if (!/\[\[/.test(e.event)) linkify(title, SOURCES[e.src]);
      if (e.summary) inline(e.summary, h("p", "vh-tl-text", card));
      prev = e;
    });
    if (b.id === "umbra" && now) {
      const here = h("div", "vh-tl-item vh-tl-now", spine);
      h("span", "vh-tl-node", here);
      const card = h("article", "vh-tl-card", here);
      h("span", "vh-tl-date", h("div", "vh-tl-meta", card), `${now} AA`);
      h("h3", "vh-tl-event", card, "Now");
      h("p", "vh-tl-text", card, "The Beacon dims. The Venturers go out into the Wastes.");
    }
  });

  // Active band on the rail.
  const io = new IntersectionObserver((entries) => {
    entries.forEach((en) => {
      if (!en.isIntersecting) return;
      Object.values(railStops).forEach((s) => s.classList.remove("is-active"));
      railStops[en.target.dataset.band]?.classList.add("is-active");
    });
  }, { rootMargin: "-35% 0px -60% 0px" });
  Object.values(sections).forEach((s) => io.observe(s));

  // Reveal cards as they scroll into view.
  const reveal = new IntersectionObserver((entries) => {
    entries.forEach((en) => en.isIntersecting && en.target.classList.add("is-seen"));
  }, { rootMargin: "0px 0px -8% 0px" });
  root.querySelectorAll(".vh-tl-item").forEach((el) => reveal.observe(el));

  // Filtering.
  search.addEventListener("input", () => {
    const q = search.value.trim().toLowerCase();
    let shown = 0;
    root.querySelectorAll(".vh-tl-item").forEach((el) => {
      const hit = !q || (el.dataset.search || "").includes(q);
      el.classList.toggle("is-hidden", !hit);
      if (hit && !el.classList.contains("vh-tl-now")) shown++;
    });
    root.querySelectorAll(".vh-tl-gap").forEach((el) => el.classList.toggle("is-hidden", !!q));
    Object.values(sections).forEach((s) => s.classList.toggle("is-hidden", !!q && !s.querySelector(".vh-tl-item:not(.is-hidden)")));
    count.textContent = q ? `${shown} of ${events.length} events` : `${events.length} events`;
  });

  // Footer: where the dates come from.
  const foot = h("footer", "vh-tl-foot", root);
  h("div", "vh-micro", foot, "Kept in these notes");
  const pills = h("div", "vh-pills", foot);
  [["Deep History", SOURCES.deep], ["Timeline (Armis)", SOURCES.armis], ["The Chronicled Years", SOURCES.bv]].forEach(([l, t]) => {
    const p = h("span", "vh-pill", pills, l);
    linkify(p, t);
  });
  const top = h("span", "vh-pill vh-pill-ghost vh-link", pills, "Back to the top");
  top.addEventListener("click", () => root.scrollIntoView({ behavior: "smooth", block: "start" }));
}

await render();
