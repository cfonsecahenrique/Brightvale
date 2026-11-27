/*
 * Vault Home — dashboard renderer for the vault Home and each campaign Home.
 *
 * Used from a note via:
 *   ```dataviewjs
 *   await dv.view("_system/views/vault-home", { page: "home" })
 *   ```
 *   ```dataviewjs
 *   await dv.view("_system/views/vault-home", { page: "world", world: "old-armis" })
 *   ```
 * Styling lives in .obsidian/snippets/vault-home.css (enable it under Appearance → CSS snippets).
 *
 * ILLUSTRATIONS — images are found BY NAME. For any note (a city, a pantheon, a guild…) the
 * dashboard looks, in order, for:
 *   1. a `cover:` (or `image:` / `banner:`) property in the note's frontmatter, e.g. cover: "[[Lyx.jpg]]"
 *   2. the first image embedded in the note
 *   3. an image file named like the note anywhere under Assets/ui/library/ or Assets/images/
 *      (e.g. "Pattis.png" → Pattis, "hearthlands 2.jpg" → Halfling Hearthlands, "Armisian Pantheon.jpg")
 *   4. for places, a settlement map named "<place> map" (Assets/images/maps/)
 * To add an illustration, just drop a well-named file into Assets/ui/library/<world>/.
 * The card/chapter art below is also given by image name (file name without extension).
 */

const UI = "Assets/ui";

// ─── World configuration (chronological order) ────────────────────────────────
const WORLDS = [
  {
    key: "old-armis",
    numeral: "I",
    name: "Old Armis",
    title: "An Age of Azure and Gold",
    tagline: "The Armisian Empire at its zenith: sea-lanes, aetherweavers, and an island that fights back.",
    era: "4850 AF",
    eraLabel: "The Golden Age",
    root: "Codex/Old Armis Campaign",
    home: "Codex/Old Armis Campaign/Old Armis Home",
    images: { hero: "old armis center", medallion: "Old Armis 2", card: "Old Armis" },
    atlas: { image: "Assets/ui/maps/World Map.jpg", note: "Codex/Old Armis Campaign/Worldbuilding/Locations/Geography/The Known World", caption: "The Known World at the height of the Empire" },
    pitch:
      "It is the 4850th year since the Founding, and the world has never been brighter. From the white harbours of the Central Sea the banners of Armis fly over the greatest civilisation the world has known, and its fleets are sailing west.",
    actions: [
      ["Player Introduction", "Codex/Old Armis Campaign/Introduction"],
      ["GM Overview", "Codex/Old Armis Campaign/Worldbuilding/Overview"],
      ["Timeline", "Codex/Old Armis Campaign/Worldbuilding/History_and_Lore/Timeline (Armis)"],
    ],
    sections: [
      { label: "Locations", sub: "Cities, seas & legendary sites", folder: "Worldbuilding/Locations", img: "Armisian Cities", view: "locations", order: ["Regions", "Cities", "Adamantis", "Geography", "Legendary Sites"] },
      { label: "Religions", sub: "Pantheons & mythology", folder: "Worldbuilding/Religions_and_Mythology", img: "Altars and temples", view: "pantheons" },
      { label: "Factions", sub: "Powers & orders", folder: "Worldbuilding/Factions_and_Organizations", img: "Armisian Marines" },
      { label: "History & Lore", sub: "The making of an empire", folder: "Worldbuilding/History_and_Lore", img: "Armisian Empire cities" },
      { label: "Characters", sub: "Peoples & personalities", folder: "Worldbuilding/Characters", img: "Human Heroes" },
      { label: "Bestiary", sub: "Dragons & wonders", folder: "Worldbuilding/Bestiary", img: "ziramat dragon", view: "bestiary" },
      { label: "Mysteries", sub: "Themes & secrets", folder: "Worldbuilding/Mysteries_and_Themes", img: "desert ruins" },
      { label: "Items", sub: "Relics & artefacts", folder: "Worldbuilding/Items", img: "Aetherweavers" },
      { label: "Campaign Arcs", sub: "Hooks & GM notes", folder: "Worldbuilding/Quests_and_Campaigns", img: "adamantis" },
      { label: "Chronicles", sub: "Short fiction", folder: "Short_Stories", img: "Hannor" },
    ],
    quests: { folder: "Quests", columns: ["Tier_1", "Tier_2", "Tier_3", "Tier_4"] },
    // [label, note, fallback image name] — the note's own image wins when one exists
    features: [
      ["The Armisian Empire", "Codex/Old Armis Campaign/Worldbuilding/History_and_Lore/The Armisian Empire", "old armis illustration"],
      ["Adamantis", "Codex/Old Armis Campaign/Worldbuilding/Locations/Adamantis/Adamantis", "adamantis"],
      ["Pattis", "Codex/Old Armis Campaign/Worldbuilding/Locations/Cities/Pattis", "pattis"],
      ["Ziramat", "Codex/Old Armis Campaign/Worldbuilding/Locations/Regions/Ziramat", "Ziramat"],
    ],
  },
  {
    key: "shattered-crown",
    numeral: "II",
    name: "The Shattered Crown",
    title: "The Shattered Crown",
    tagline: "The Empire is gone. In the Aldari Realm, a broken circlet remembers who should rule.",
    era: "5600 – 5950 AF",
    eraLabel: "The Apex Wars",
    root: "Codex/The Shattered Crown Campaign",
    home: "Codex/The Shattered Crown Campaign/Shattered Crown Home",
    images: { hero: "shattered crown", medallion: "Ruins of the Empire 1", card: "shattered crown2" },
    atlas: { image: "Assets/ui/maps/World Map.jpg", note: "Codex/Old Armis Campaign/Worldbuilding/Locations/Regions/The Aldari Peninsula", caption: "The old imperial world the Aldari inherited" },
    pitch:
      "The Aldari have taken back their homeland and founded a new realm at Ezaro, but the old imperial world has not settled into peace. On the northern frontier, the quiet village of Thornfield is pulled into a struggle over a lost crown.",
    actions: [
      ["Player Introduction", "Codex/The Shattered Crown Campaign/Introduction"],
      ["GM Overview", "Codex/The Shattered Crown Campaign/Worldbuilding/Overview"],
      ["Timeline", "Codex/Old Armis Campaign/Worldbuilding/History_and_Lore/Timeline (Armis)"],
    ],
    sections: [
      { label: "Locations", sub: "Towns of the Aldari Realm", folder: "Worldbuilding/Locations", img: "aldari towns", view: "locations" },
      { label: "The Quest Arc", sub: "From Thornfield to the keep", folder: "Quests", img: "Shattered Keep" },
      { label: "Overview", sub: "The realm after the Sundering", link: "Codex/The Shattered Crown Campaign/Worldbuilding/Overview", img: "aldar-wallia pass" },
      { label: "Aldari Kingdoms", sub: "Shared lore from Old Armis", link: "Codex/Old Armis Campaign/Worldbuilding/History_and_Lore/The Aldari Kingdoms", img: "northern aldari town" },
    ],
    quests: { folder: "Quests", columns: ["The Shattered Crown"], split: (name) => (name.startsWith("bounty_") ? "Bounties" : "The Main Arc") },
    features: [
      ["Ezaro", "Codex/The Shattered Crown Campaign/Worldbuilding/Locations/Cities/Ezaro", "ezaro"],
      ["The Shattered Keep", "Codex/The Shattered Crown Campaign/Quests/The Shattered Crown/the_shattered_keep", "Shattered Keep"],
      ["Thornfield", "Codex/The Shattered Crown Campaign/Quests/The Shattered Crown/the_raid_on_thornfield", "aldari villages"],
      ["The Aldari Kingdoms", "Codex/Old Armis Campaign/Worldbuilding/History_and_Lore/The Aldari Kingdoms", "northern aldari town"],
    ],
  },
  {
    key: "brightvale",
    numeral: "III",
    name: "Brightvale",
    title: "Brightvale",
    tagline: "After the Apostasy, one valley endures beneath a dimming Beacon. Beyond its walls, the Umbra.",
    era: "400 AA",
    eraLabel: "After the Apostasy",
    root: "Codex/Brightvale Campaign",
    home: "Codex/Brightvale Campaign/Brightvale Home",
    images: { hero: "Gemini_Generated_Image_suxukisuxukisuxu", medallion: "brigthvale - medsen", card: "Brightvale" },
    atlas: { image: "Assets/images/maps/BRIGHTVALE_MAP.jpg", note: "Codex/Brightvale Campaign/Worldbuilding/Locations/Brightvale/Network", caption: "The Vale, its roads, and the edge of the Wastes" },
    pitch:
      "A crimson veil choked the sky and the Umbra swallowed the world. Humanity and its allies now cling to the plateau of Brightvale, sheltered by the holy fire of the Beacon, and send venturers out into the Wastes.",
    actions: [
      ["GM Overview", "Codex/Brightvale Campaign/Worldbuilding/Overview"],
      ["Timeline", "Codex/Brightvale Campaign/Worldbuilding/History_and_Lore/Timeline"],
      ["Player Primer", "Codex/Brightvale Campaign/WestmarchesWebsite/introduction"],
    ],
    sections: [
      { label: "Locations", sub: "The Vale & the Wastes", folder: "Worldbuilding/Locations", img: "vale", view: "locations", order: ["Brightvale/Towns & Cities", "Brightvale/Villages", "Brightvale", "The Wastes"] },
      { label: "Factions", sub: "Council, Houses & Guilds", folder: "Worldbuilding/Factions_and_Organizations", img: "beacon caretakers" },
      { label: "Bestiary", sub: "Revenants & Umbra-touched", folder: "Worldbuilding/Bestiary", img: "umbra monsters (3)", view: "bestiary" },
      { label: "History & Lore", sub: "The Chronicled Years", folder: "Worldbuilding/History_and_Lore", img: "century of blood (2)" },
      { label: "Characters", sub: "Ancestries & NPCs", folder: "Worldbuilding/Characters", img: "explorers" },
      { label: "Mysteries", sub: "Major & minor secrets", folder: "Worldbuilding/Mysteries_and_Themes", img: "ruins of temple of the goddess" },
      { label: "Items", sub: "Relics of the Vale", folder: "Worldbuilding/Items", img: "Gemini_Generated_Image_cycy5ccycy5ccycy" },
      { label: "Rules", sub: "Daggerheart & Humanity", folder: "Worldbuilding/Rules_and_Mechanics", img: "venturer's trail" },
      { label: "Expeditions", sub: "Campaign frameworks", folder: "Worldbuilding/Quests_and_Campaigns", img: "wastes 1" },
      { label: "Chronicles", sub: "Expedition reports", folder: "Short_Stories", img: "Gemini_Generated_Image_nluaconluaconlua" },
    ],
    quests: { folder: "Quests", columns: ["Tier_1", "Tier_2", "Tier_3", "Tier_4"] },
    features: [
      ["The Beacon", "Codex/Brightvale Campaign/Worldbuilding/Mysteries_and_Themes/Major/The Beacon", "@home/beacon"],
      ["The Umbra", "Codex/Brightvale Campaign/Worldbuilding/History_and_Lore/Umbra", "umbra monsters"],
      ["The Council of Seven", "Codex/Brightvale Campaign/Worldbuilding/Factions_and_Organizations/The Council of Seven", "medsen 2"],
      ["Medsen", "Codex/Brightvale Campaign/Worldbuilding/Locations/Brightvale/Towns & Cities/Medsen", "medsen"],
    ],
  },
];

const HOME = "Home";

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
function svg(markup, parent, cls) {
  const wrap = h("span", "vh-svg " + (cls || ""), parent);
  wrap.innerHTML = markup;
  return wrap;
}
function res(path) {
  return app.vault.adapter.getResourcePath(path);
}
/** Art by image name (see the ILLUSTRATIONS note at the top). "@home/beacon" = a fixed file in Assets/ui. */
function art(world, key) {
  if (key.startsWith("@")) return res(`${UI}/${key.slice(1)}.jpg`);
  const f = findImageFile(key, world);
  return f ? fileUrl(f) : "";
}
function bg(el, url) {
  el.style.backgroundImage = `url("${url}")`;
  return el;
}
function exists(path) {
  return !!app.vault.getAbstractFileByPath(path.endsWith(".md") ? path : path + ".md");
}
/** Make any element behave like an Obsidian internal link (click, ctrl-click, hover preview). */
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
function pages(folder) {
  try {
    return dv.pages(`"${folder}"`).array();
  } catch (e) {
    return [];
  }
}
function pretty(name) {
  name = name.replace(/^_+/, "");
  if (/[A-Z ]/.test(name)) return name.replace(/_/g, " ");
  const small = new Set(["of", "the", "a", "an", "and", "in", "on", "at", "to", "for", "by"]);
  return name
    .split("_")
    .map((w, i) => (i > 0 && small.has(w) ? w : w.charAt(0).toUpperCase() + w.slice(1)))
    .join(" ")
    .replace(/\bEmber(\d)/g, "Ember $1");
}
function noteTitle(p) {
  return p.title ? String(p.title) : pretty(p.file.name);
}
function ms(p) {
  const t = p.file.mtime;
  return t && t.toMillis ? t.toMillis() : +t || 0;
}
function ago(p) {
  const t = p.file.mtime;
  if (t && t.toRelative) return t.toRelative();
  return "";
}
function worldOf(path) {
  return WORLDS.find((w) => path.startsWith(w.root + "/"));
}

// ─── Illustration resolver (find images by name) ─────────────────────────────
const LIB_ROOTS = [`${UI}/library/`, "Assets/images/"];
const IMG_EXT = /\.(png|jpe?g|webp|gif|avif)$/i;
function norm(s) {
  return String(s)
    .normalize("NFD").replace(/[̀-ͯ]/g, "")
    .toLowerCase()
    .replace(/^_+/, "")
    .replace(/['’`]/g, "")
    .replace(/[^a-z0-9]+/g, " ")
    .trim();
}
const stripVariant = (k) => k.replace(/\s+\d+$/, "").replace(/^the\s+/, "").trim(); // "medsen 2" → "medsen"
let IMG_INDEX = null;
function imageIndex() {
  if (IMG_INDEX) return IMG_INDEX;
  IMG_INDEX = app.vault
    .getFiles()
    .filter((f) => IMG_EXT.test(f.path) && LIB_ROOTS.some((r) => f.path.startsWith(r)))
    .map((f) => {
      const key = norm(f.basename);
      const isMap = /\/maps\//i.test(f.path) || / map$/.test(key);
      const world = (f.path.match(/library\/([^/]+)\//) || [])[1] || null;
      return { f, key, base: stripVariant(key.replace(/ map$/, "")), isMap, world, variant: /\s\d+$/.test(key) };
    });
  return IMG_INDEX;
}
function rankImg(world) {
  // prefer this world's library folder, then the vault's own Assets/images, then other worlds; originals before " 2" variants
  return (a, b) =>
    (b.world === world) - (a.world === world) ||
    (a.world === null && !a.isMap ? -1 : 0) - (b.world === null && !b.isMap ? -1 : 0) ||
    a.variant - b.variant;
}
/** Exact lookup of a named image ("pattis", "medsen 2"). Returns a TFile or null. */
function findImageFile(name, world) {
  const k = norm(name);
  const hits = imageIndex().filter((e) => !e.isMap && e.key === k);
  return hits.sort(rankImg(world))[0]?.f || null;
}
/** Fuzzy lookup for a note title: exact, then the image name's words all inside the note title. */
function matchImageFile(title, world, wantMap) {
  const k = stripVariant(norm(title));
  if (!k) return null;
  const words = new Set(k.split(" "));
  const pool = imageIndex().filter((e) => !!wantMap === e.isMap);
  const exact = pool.filter((e) => e.base === k || e.key === k);
  if (exact.length) return exact.sort(rankImg(world))[0].f;
  const near = pool.filter((e) => {
    const ew = e.base.split(" ");
    if (e.base.length < 4) return false;
    // "hearthlands" ⊂ "halfling hearthlands"; "lissipo" ≈ "lissipos"
    return ew.every((w) => words.has(w)) || (ew.length === 1 && words.size === 1 && (k.startsWith(e.base) || e.base.startsWith(k)) && Math.abs(k.length - e.base.length) <= 2);
  });
  if (near.length) return near.sort((a, b) => b.base.length - a.base.length || rankImg(world)(a, b))[0].f;
  // demonyms: "Athregalian cities" → Athregal (single-word names of 6+ letters only, so "Armis" ≠ "Armisian …")
  if (words.size === 1 && k.length >= 6) {
    const dem = pool.filter((e) => e.base.startsWith(k) && /^[a-z]+(n|an|ian|ese|ite)?\b/.test(e.base) && e.base.split(" ")[0].length - k.length <= 3);
    const placey = (e) => (/\b(city|cities|town|towns|village|villages|coast|mountains?|stronghold|temple|ruins|harbou?r|keep|castle)\b/.test(e.key) ? 0 : 1);
    if (dem.length) return dem.sort((a, b) => placey(a) - placey(b) || rankImg(world)(a, b))[0].f;
  }
  return null;
}
function fileUrl(f) {
  return f ? app.vault.getResourcePath(f) : null;
}
/** The illustration for a note: frontmatter cover → first embedded image → library match. */
function noteImageFile(file, world) {
  const cache = app.metadataCache.getFileCache?.(file) || {};
  const fm = cache.frontmatter || {};
  const raw = fm.cover || fm.image || fm.banner;
  if (raw) {
    const link = String(Array.isArray(raw) ? raw[0] : raw).replace(/^!?\[\[|\]\]$/g, "").split("|")[0];
    const dest = app.metadataCache.getFirstLinkpathDest?.(link, file.path) || app.vault.getAbstractFileByPath(link);
    if (dest && IMG_EXT.test(dest.path || "")) return dest;
  }
  for (const e of cache.embeds || []) {
    const dest = app.metadataCache.getFirstLinkpathDest?.(e.link.split("|")[0], file.path);
    // embedded maps become the "Map" badge, not the illustration
    if (dest && IMG_EXT.test(dest.path) && !/\/maps\/|\bmap\b/i.test(dest.path)) return dest;
  }
  return matchImageFile(file.basename, world, false);
}
function noteMapFile(file, world) {
  return matchImageFile(file.basename, world, true);
}

// Geometric line ornaments (moodboard: thin rings, dots, sparkles)
const SPARK = `<svg viewBox="0 0 24 24"><path d="M12 0 C13 8 16 11 24 12 C16 13 13 16 12 24 C11 16 8 13 0 12 C8 11 11 8 12 0Z" fill="currentColor"/></svg>`;
const RINGS = `<svg viewBox="0 0 200 200" fill="none" stroke="currentColor" stroke-width=".6">
  <circle cx="100" cy="100" r="96"/><circle cx="100" cy="100" r="70" stroke-dasharray="1 3"/>
  <circle cx="100" cy="100" r="44"/><line x1="100" y1="0" x2="100" y2="200" stroke-dasharray="2 4"/>
  <line x1="0" y1="100" x2="200" y2="100" stroke-dasharray="2 4"/>
  <circle cx="100" cy="4" r="2.5" fill="currentColor"/><circle cx="100" cy="196" r="2.5" fill="currentColor"/>
  <circle cx="4" cy="100" r="2.5" fill="currentColor"/><circle cx="196" cy="100" r="2.5" fill="currentColor"/>
  <circle cx="100" cy="30" r="1.8" fill="currentColor"/><circle cx="170" cy="100" r="1.8" fill="currentColor"/></svg>`;
const ORRERY = `<svg viewBox="0 0 240 240" fill="none" stroke="currentColor" stroke-width=".7">
  <circle cx="120" cy="120" r="16" fill="currentColor" fill-opacity=".18"/>
  <ellipse cx="120" cy="120" rx="34" ry="9" transform="rotate(-18 120 120)"/>
  <ellipse cx="120" cy="120" rx="44" ry="12" transform="rotate(-18 120 120)" stroke-dasharray="1 2.5"/>
  <circle cx="120" cy="120" r="66"/><circle cx="120" cy="120" r="92" stroke-dasharray="2 4"/>
  <circle cx="120" cy="120" r="114"/>
  <circle cx="173" cy="81" r="6" fill="currentColor" fill-opacity=".35"/>
  <circle cx="36" cy="150" r="4" fill="currentColor"/>
  <circle cx="198" cy="190" r="3" fill="currentColor"/>
  <circle cx="120" cy="6" r="2.5" fill="currentColor"/>
  <path d="M120 54 L120 30 M120 186 L120 210" stroke-dasharray="1 3"/></svg>`;
const ROSETTE = `<svg viewBox="0 0 100 100" fill="none" stroke="currentColor" stroke-width=".8">
  ${Array.from({ length: 12 }, (_, i) => `<ellipse cx="50" cy="27" rx="7" ry="22" transform="rotate(${i * 30} 50 50)"/>`).join("")}
  <circle cx="50" cy="50" r="9"/><circle cx="50" cy="50" r="48"/></svg>`;

/** Editorial section header: large title, quiet caption, hairline running to the edge. */
function divider(parent, label, caption) {
  const d = h("div", "vh-divider", parent);
  h("span", "vh-divider-label", d, label);
  if (caption) h("span", "vh-divider-caption", d, caption);
  h("span", "vh-divider-line", d);
  svg(SPARK, d, "vh-spark");
  return d;
}
function pill(parent, label, target, cls) {
  const p = h("span", "vh-pill " + (cls || ""), parent, label);
  if (target) linkify(p, target);
  return p;
}

// ─── Shared blocks ────────────────────────────────────────────────────────────
function recentList(parent, folder, limit, showWorld) {
  const list = pages(folder)
    .filter((p) => !/Home$/.test(p.file.name))
    .sort((a, b) => ms(b) - ms(a))
    .slice(0, limit);
  const ul = h("ol", "vh-recent", parent);
  list.forEach((p, i) => {
    const li = h("li", "vh-recent-item", ul);
    const w = worldOf(p.file.path);
    if (showWorld) li.dataset.world = w ? w.key : "cosmos";
    h("span", "vh-recent-idx", li, String(i + 1).padStart(2, "0"));
    const body = h("span", "vh-recent-body", li);
    h("span", "vh-recent-title", body, noteTitle(p));
    h("span", "vh-recent-meta", body, (showWorld ? (w ? w.name : "Cosmology") + " · " : "") + ago(p));
    linkify(li, p.file.path);
  });
  if (!list.length) h("li", "vh-empty", ul, "Nothing inscribed yet.");
}

// ─── Statistics ───────────────────────────────────────────────────────────────
const IMG_RE = /\.(png|jpe?g|webp|gif|svg|avif|bmp)$/i;
const STUB_WORDS = 150;
const WEEKS = 12;

function countWords(text) {
  const body = text
    .replace(/^---\n[\s\S]*?\n---\n?/, "") // frontmatter
    .replace(/```[\s\S]*?```/g, " ") // code / dataview blocks
    .replace(/<[^>]+>/g, " ") // html tags
    .replace(/!\[\[[^\]]*\]\]/g, " ") // embeds
    .replace(/\[\[([^\]|]*\|)?([^\]]*)\]\]/g, "$2") // [[link|alias]] → alias
    .replace(/[#>*_`~|\-=]+/g, " ");
  const m = body.match(/[\p{L}\p{N}][\p{L}\p{N}'’-]*/gu);
  return m ? m.length : 0;
}
function fmtNum(n) {
  if (n >= 1e6) return (n / 1e6).toFixed(1) + "M";
  if (n >= 1e4) return Math.round(n / 1e3) + "k";
  return n.toLocaleString("en-US");
}
function fmtSize(b) {
  if (b >= 1024 ** 3) return (b / 1024 ** 3).toFixed(1) + " GB";
  if (b >= 1024 ** 2) return (b / 1024 ** 2).toFixed(1) + " MB";
  return Math.max(1, Math.round(b / 1024)) + " KB";
}
function rel(msTime) {
  const d = (Date.now() - msTime) / 1000;
  const units = [["year", 31536000], ["month", 2592000], ["week", 604800], ["day", 86400], ["hour", 3600], ["minute", 60]];
  for (const [u, s] of units) if (d >= s) { const n = Math.floor(d / s); return `${n} ${u}${n > 1 ? "s" : ""} ago`; }
  return "just now";
}
function fmtDate(msTime) {
  return new Date(msTime).toLocaleDateString("en-GB", { day: "numeric", month: "short", year: "numeric" });
}

const statsCache = new Map();
/** Gather statistics for every file under `folder` (live from the vault & link cache). */
function collectStats(folder) {
  if (statsCache.has(folder)) return statsCache.get(folder);
  const inFolder = (p) => p.startsWith(folder + "/");
  const all = app.vault.getFiles().filter((f) => inFolder(f.path));
  const md = all.filter((f) => f.extension === "md");
  const resolved = app.metadataCache.resolvedLinks || {};
  const unresolved = app.metadataCache.unresolvedLinks || {};

  let links = 0;
  const inbound = new Map();
  for (const [src, dests] of Object.entries(resolved)) {
    for (const [dst, n] of Object.entries(dests)) {
      if (inFolder(src)) links += n;
      if (src !== dst) inbound.set(dst, (inbound.get(dst) || 0) + n);
    }
  }
  const missing = new Set();
  const wanted = new Map(); // unresolved target → { n: mentions, src: first referencing note }
  md.forEach((f) =>
    Object.entries(unresolved[f.path] || {}).forEach(([k, n]) => {
      missing.add(k);
      const e = wanted.get(k) || { name: k, n: 0, src: f.path, from: new Set() };
      e.n += n;
      e.from.add(f.path);
      wanted.set(k, e);
    })
  );
  const hubs = md
    .map((f) => [f, inbound.get(f.path) || 0])
    .sort((a, b) => b[1] - a[1])
    .slice(0, 3);

  const weeks = Array(WEEKS).fill(0);
  const now = Date.now();
  md.forEach((f) => {
    const i = Math.floor((now - f.stat.mtime) / 6048e5);
    if (i < WEEKS) weeks[WEEKS - 1 - i]++;
  });

  const content = md.filter((f) => !/(^|\/)([^/]+ )?Home\.md$/.test(f.path)); // ignore the dashboards themselves
  const base = {
    notes: md.length,
    size: all.reduce((s, f) => s + (f.stat?.size || 0), 0),
    images: all.filter((f) => IMG_RE.test(f.path)).length,
    folders: new Set(md.map((f) => f.parent?.path ?? f.path.slice(0, f.path.lastIndexOf("/")))).size,
    lastAdded: [...content].sort((a, b) => b.stat.ctime - a.stat.ctime)[0],
    lastModified: [...content].sort((a, b) => b.stat.mtime - a.stat.mtime)[0],
    links,
    missing: missing.size,
    orphans: md.filter((f) => !inbound.get(f.path)).length,
    hubs,
    weeks,
    wanted: [...wanted.values()].sort((a, b) => b.from.size - a.from.size || b.n - a.n),
    content,
  };
  // word counts, excerpts and quotes need file contents → async
  const promise = Promise.all(md.map((f) => app.vault.cachedRead(f).catch(() => ""))).then((texts) => {
    const counts = texts.map(countWords);
    const words = counts.reduce((a, b) => a + b, 0);
    let longest = null;
    counts.forEach((n, i) => { if (!longest || n > longest[1]) longest = [md[i], n]; });
    const isContent = (f) => content.includes(f) && !f.basename.startsWith("_") && f.basename !== "README";
    const stubList = md
      .map((f, i) => [f, counts[i]])
      .filter(([f, n]) => n < STUB_WORDS && isContent(f))
      .sort((a, b) => a[1] - b[1]);
    const quotes = [];
    texts.forEach((t, i) => {
      if (!isContent(md[i])) return;
      t.split("\n").forEach((line) => {
        const m = line.match(/^>\s*\*?["“]?([^>\[\]!].{50,220}?)["”]?\*?\s*$/);
        if (!m || /^\s*>\s*\[!/.test(line)) return;
        const text = m[1].replace(/\[\[([^\]|]*\|)?([^\]]*)\]\]/g, "$2").replace(/[*_]/g, "").trim();
        // skip GM/meta annotations ("Label: …", sync notes, links, todo markers)
        if (!/^[A-Z"“'‘]/.test(text) || /^[^.!?"“]{2,40}:/.test(text) || /\b(GM|TODO|TBD|Synced|http|templates\/)\b/i.test(text)) return;
        quotes.push({ text, file: md[i] });
      });
    });
    const excerpts = new Map();
    texts.forEach((t, i) => {
      const para = t
        .replace(/^---\n[\s\S]*?\n---\n?/, "")
        .split(/\n\s*\n/)
        .map((p) => p.trim())
        .find((p) => p.length > 120 && !/^(#|>|\||-|\*\s|```|!\[|<)/.test(p));
      if (para) excerpts.set(md[i].path, para.replace(/\[\[([^\]|]*\|)?([^\]]*)\]\]/g, "$2").replace(/[*_]{1,2}/g, "").slice(0, 260));
    });
    return {
      ...base, words, longest, quotes, excerpts,
      stubs: counts.filter((n) => n < STUB_WORDS).length,
      stubList,
      avg: md.length ? Math.round(words / md.length) : 0,
    };
  });
  const out = { base, full: promise };
  statsCache.set(folder, out);
  return out;
}

function fileLink(parent, cls, f, meta) {
  const row = h("div", cls, parent);
  if (!f) { h("span", "vh-empty", row, "—"); return row; }
  h("span", "vh-filelink-name", row, pretty(f.basename ?? f.name.replace(/\.md$/, "")));
  if (meta) h("span", "vh-filelink-meta", row, meta);
  linkify(row, f.path);
  return row;
}
function sparkline(parent, weeks, label) {
  const wrap = h("div", "vh-spark-wrap", parent);
  const head = h("div", "vh-spark-head", wrap);
  h("span", "vh-micro", head, label || "Activity");
  h("span", "vh-spark-total", head, `${weeks.reduce((a, b) => a + b, 0)} edits · ${WEEKS} wks`);
  const bars = h("div", "vh-spark-bars", wrap);
  const max = Math.max(1, ...weeks);
  weeks.forEach((n, i) => {
    const b = h("span", "vh-spark-bar", bars);
    b.style.height = `${Math.max(4, (n / max) * 100)}%`;
    if (!n) b.classList.add("is-zero");
    b.title = `${n} note${n === 1 ? "" : "s"} modified, ${WEEKS - 1 - i === 0 ? "this week" : WEEKS - 1 - i + " weeks ago"}`;
  });
  return wrap;
}
/** A value cell that may be filled later, once word counts resolve. */
function cell(parent, label, value, hint) {
  const c = h("div", "vh-cell", parent);
  const v = h("span", "vh-cell-n", c, value);
  h("span", "vh-cell-l", c, label);
  if (hint) c.title = hint;
  return v;
}

function renderArchive(parent) {
  const grid = h("section", "vh-archive", parent);
  WORLDS.forEach((w) => {
    const { base, full } = collectStats(w.root);
    const card = h("article", "vh-archive-card", grid);
    card.dataset.world = w.key;

    const head = h("div", "vh-archive-head", card);
    h("span", "vh-archive-num", head, w.numeral);
    const ht = h("div", "vh-archive-title", head);
    h("div", "vh-archive-name", ht, w.name);
    h("div", "vh-archive-sub", ht, base.lastModified ? `Last touched ${rel(base.lastModified.stat.mtime)}` : "Untouched");
    linkify(head, w.home);

    const big = h("div", "vh-archive-big", card);
    cell(big, "notes", fmtNum(base.notes));
    const words = cell(big, "words", "…");
    cell(big, "on disk", fmtSize(base.size));

    sparkline(card, base.weeks);

    const grid2 = h("div", "vh-archive-grid", card);
    const reading = cell(grid2, "hours to read", "…", "At 230 words per minute");
    const avg = cell(grid2, "words / note", "…");
    cell(grid2, "links woven", fmtNum(base.links), "Resolved wikilinks from notes in this world");
    cell(grid2, "unwritten pages", fmtNum(base.missing), "Distinct wikilink targets that have no note yet");
    const stubs = cell(grid2, "stubs", "…", `Notes under ${STUB_WORDS} words`);
    cell(grid2, "orphans", fmtNum(base.orphans), "Notes nothing links to");
    cell(grid2, "images", fmtNum(base.images));
    cell(grid2, "folders", fmtNum(base.folders));

    const files = h("div", "vh-archive-files", card);
    h("div", "vh-micro", files, "Last added");
    fileLink(files, "vh-filelink", base.lastAdded, base.lastAdded && fmtDate(base.lastAdded.stat.ctime));
    h("div", "vh-micro", files, "Last modified");
    fileLink(files, "vh-filelink", base.lastModified, base.lastModified && rel(base.lastModified.stat.mtime));
    h("div", "vh-micro", files, "Most linked");
    base.hubs.filter(([, n]) => n).forEach(([f, n]) => fileLink(files, "vh-filelink vh-filelink-sm", f, `${n} links in`));
    h("div", "vh-micro", files, "Longest note");
    const longestSlot = h("div", null, files);

    full.then((s) => {
      words.textContent = fmtNum(s.words);
      reading.textContent = (s.words / 230 / 60).toFixed(1);
      avg.textContent = fmtNum(s.avg);
      stubs.textContent = fmtNum(s.stubs);
      if (s.longest) fileLink(longestSlot, "vh-filelink vh-filelink-sm", s.longest[0], `${fmtNum(s.longest[1])} words`);
    });
  });
}

function renderStrip(parent, w) {
  const { base, full } = collectStats(w.root);
  const strip = h("section", "vh-strip", parent);
  const nums = h("div", "vh-strip-nums", strip);
  cell(nums, "notes", fmtNum(base.notes));
  const words = cell(nums, "words", "…");
  cell(nums, "on disk", fmtSize(base.size));
  cell(nums, "unwritten", fmtNum(base.missing), "Distinct wikilink targets that have no note yet");
  const stubs = cell(nums, "stubs", "…", `Notes under ${STUB_WORDS} words`);
  cell(nums, "orphans", fmtNum(base.orphans), "Notes nothing links to");
  const files = h("div", "vh-strip-files", strip);
  h("div", "vh-micro", files, "Last added");
  fileLink(files, "vh-filelink", base.lastAdded, base.lastAdded && fmtDate(base.lastAdded.stat.ctime));
  h("div", "vh-micro", files, "Last modified");
  fileLink(files, "vh-filelink", base.lastModified, base.lastModified && rel(base.lastModified.stat.mtime));
  sparkline(strip, base.weeks);
  full.then((s) => {
    words.textContent = fmtNum(s.words);
    stubs.textContent = fmtNum(s.stubs);
  });
}

// ─── Greeting, clock, search ──────────────────────────────────────────────────
function partOfDay() {
  const hr = new Date().getHours();
  return hr < 5 ? "Good night" : hr < 12 ? "Good morning" : hr < 18 ? "Good afternoon" : "Good evening";
}
function clock(parent) {
  const c = h("div", "vh-clock", parent);
  const t = h("div", "vh-clock-time", c);
  const d = h("div", "vh-clock-date", c);
  const tick = () => {
    const now = new Date();
    t.textContent = now.toLocaleTimeString("en-GB", { hour: "2-digit", minute: "2-digit" });
    d.textContent = now.toLocaleDateString("en-GB", { weekday: "short", day: "numeric", month: "short" });
  };
  tick();
  const id = setInterval(() => (root.isConnected ? tick() : clearInterval(id)), 20000);
  return c;
}
const PARK_NOTE = "Random Notes.md";
function searchBox(parent) {
  const wrap = h("div", "vh-search", parent);
  const row = h("div", "vh-search-row", wrap);
  const input = h("input", "vh-search-input", row);
  input.type = "text";
  input.placeholder = "Find a note, or park a thought…";
  input.spellcheck = false;
  const park = h("span", "vh-pill vh-search-park", row, "Park");
  park.title = `Append to ${PARK_NOTE}`;
  const list = h("div", "vh-search-results", wrap);
  const files = app.vault.getMarkdownFiles ? app.vault.getMarkdownFiles() : app.vault.getFiles().filter((f) => f.extension === "md");
  let hits = [];
  const draw = () => {
    const q = input.value.trim().toLowerCase();
    list.innerHTML = "";
    if (!q) { wrap.classList.remove("has-results"); return; }
    hits = files
      .map((f) => {
        const n = f.basename.toLowerCase();
        const score = n === q ? 0 : n.startsWith(q) ? 1 : n.includes(q) ? 2 : f.path.toLowerCase().includes(q) ? 3 : 9;
        return [f, score];
      })
      .filter(([, s]) => s < 9)
      .sort((a, b) => a[1] - b[1] || a[0].basename.length - b[0].basename.length)
      .slice(0, 7)
      .map(([f]) => f);
    hits.forEach((f, i) => {
      const r = h("div", "vh-search-hit" + (i === 0 ? " is-first" : ""), list);
      const w = worldOf(f.path);
      if (w) r.dataset.world = w.key;
      h("span", "vh-search-hit-name", r, pretty(f.basename));
      h("span", "vh-search-hit-meta", r, w ? w.name : f.path.split("/")[0]);
      linkify(r, f.path);
    });
    if (!hits.length) h("div", "vh-search-none", list, "No such page yet. Press Park to keep the thought.");
    wrap.classList.add("has-results");
  };
  const doPark = async () => {
    const text = input.value.trim();
    if (!text) return;
    const f = app.vault.getAbstractFileByPath(PARK_NOTE);
    const line = `\n- ${text} *(parked ${new Date().toLocaleDateString("en-GB")})*`;
    try {
      if (f) await app.vault.append(f, line);
      else await app.vault.create(PARK_NOTE, line.trimStart());
      input.value = "";
      draw();
      input.placeholder = `Parked in ${PARK_NOTE.replace(/\.md$/, "")} ✦`;
    } catch (e) {
      input.placeholder = "Could not park that thought.";
    }
  };
  input.addEventListener("input", draw);
  input.addEventListener("keydown", (e) => {
    if (e.key === "Enter" && e.shiftKey) { e.preventDefault(); doPark(); }
    else if (e.key === "Enter" && hits[0]) { e.preventDefault(); app.workspace.openLinkText(hits[0].path, sourcePath, e.ctrlKey || e.metaKey); }
    else if (e.key === "Escape") { input.value = ""; draw(); }
  });
  park.addEventListener("click", doPark);
  return wrap;
}

// ─── Needs you · Look back · Footer ───────────────────────────────────────────
function dailyPick(arr, salt) {
  if (!arr.length) return null;
  const day = Math.floor(Date.now() / 864e5);
  return arr[(day * 31 + salt) % arr.length];
}
function actionRow(parent, actions) {
  const r = h("div", "vh-actions", parent);
  actions.forEach(([label, fn, solid]) => {
    const b = h("span", "vh-pill vh-pill-sm" + (solid ? " vh-pill-solid" : ""), r, label);
    b.classList.add("vh-link");
    b.addEventListener("click", (e) => { e.stopPropagation(); fn(e); });
  });
  return r;
}

function renderNeeds(parent, folder) {
  const { base, full } = collectStats(folder);
  const sec = h("section", "vh-needs", parent);

  const want = h("article", "vh-panel vh-need vh-need-wanted", sec);
  h("div", "vh-micro", want, "Most-wanted pages");
  h("h3", "vh-need-title", want, base.wanted.length ? `${base.wanted.length} links point to pages that don't exist yet` : "Every link has a page. Well kept.");
  const wl = h("div", "vh-need-list", want);
  base.wanted.slice(0, 6).forEach((e) => {
    const row = h("div", "vh-need-row", wl);
    const txt = h("div", "vh-need-row-text", row);
    h("span", "vh-need-row-name", txt, e.name.split("/").pop());
    h("span", "vh-need-row-meta", txt, `${e.from.size} note${e.from.size > 1 ? "s" : ""} · ${e.n} mention${e.n > 1 ? "s" : ""}`);
    actionRow(row, [
      ["Write it", (ev) => app.workspace.openLinkText(e.name, e.src, ev.ctrlKey || ev.metaKey), true],
      ["See where", (ev) => app.workspace.openLinkText(e.src, sourcePath, ev.ctrlKey || ev.metaKey)],
    ]);
  });

  const knot = h("div", "vh-need-knot", sec);
  svg(SPARK, knot, "vh-spark");
  const knotN = h("span", "vh-need-knot-n", knot, "…");
  h("span", "vh-need-knot-l", knot, "open threads");

  const thin = h("article", "vh-panel vh-need vh-need-thin", sec);
  h("div", "vh-micro", thin, "Thin pages");
  const thinTitle = h("h3", "vh-need-title", thin, "Counting words…");
  const tl = h("div", "vh-need-list", thin);
  full.then((s) => {
    knotN.textContent = fmtNum(s.wanted.length + s.stubList.length);
    thinTitle.textContent = s.stubList.length ? `${s.stubList.length} notes under ${STUB_WORDS} words, waiting to be fleshed out` : "No stubs. Every page has weight.";
    s.stubList.slice(0, 6).forEach(([f, n]) => {
      const row = h("div", "vh-need-row", tl);
      const txt = h("div", "vh-need-row-text", row);
      h("span", "vh-need-row-name", txt, pretty(f.basename));
      const w = worldOf(f.path);
      h("span", "vh-need-row-meta", txt, `${n} words${w && folder === "Codex" ? " · " + w.name : ""}`);
      actionRow(row, [["Expand", (ev) => app.workspace.openLinkText(f.path, sourcePath, ev.ctrlKey || ev.metaKey), true]]);
    });
  });
}

function renderLookBack(parent, folder, artUrl) {
  const { full } = collectStats(folder);
  const sec = h("section", "vh-lookback", parent);

  const redis = h("article", "vh-panel vh-paper vh-rediscover", sec);
  h("div", "vh-micro", redis, "Rediscover");
  const rTitle = h("h3", "vh-card-title", redis, "…");
  const rMeta = h("div", "vh-rediscover-meta", redis);
  const rText = h("p", "vh-rediscover-text", redis);
  const rActs = h("div", "vh-actions", redis);

  const arch = h("article", "vh-lookback-arch", sec);
  bg(h("div", "vh-lookback-arch-img", arch), artUrl);
  svg(RINGS, arch, "vh-lookback-rings");
  const archSpark = h("div", "vh-lookback-medal", arch);
  svg(SPARK, archSpark, "vh-spark");

  const quote = h("article", "vh-panel vh-quote", sec);
  h("div", "vh-micro", quote, "From the Codex");
  const qText = h("blockquote", "vh-quote-text", quote);
  const qSrc = h("div", "vh-quote-src", quote);
  const qActs = h("div", "vh-actions", quote);

  full.then((s) => {
    // oldest-touched notes that have a readable paragraph
    const pool = s.content
      .filter((f) => s.excerpts.has(f.path) && !f.basename.startsWith("_"))
      .sort((a, b) => a.stat.mtime - b.stat.mtime)
      .slice(0, 25);
    let ri = pool.length ? pool.indexOf(dailyPick(pool, 7)) : -1;
    const showR = () => {
      const f = pool[ri];
      if (!f) { rTitle.textContent = "Nothing to rediscover yet"; return; }
      rTitle.textContent = pretty(f.basename);
      const w = worldOf(f.path);
      rMeta.textContent = `${w ? w.name : "Cosmology"} · untouched since ${fmtDate(f.stat.mtime)}`;
      rText.textContent = s.excerpts.get(f.path) + "…";
    };
    showR();
    actionRow(rActs, [
      ["Open note", (ev) => pool[ri] && app.workspace.openLinkText(pool[ri].path, sourcePath, ev.ctrlKey || ev.metaKey), true],
      ["Another", () => { ri = (ri + 1) % Math.max(1, pool.length); showR(); }],
    ]);

    let qi = s.quotes.length ? s.quotes.indexOf(dailyPick(s.quotes, 3)) : -1;
    const showQ = () => {
      const q = s.quotes[qi];
      if (!q) { qText.textContent = "Some things must still be written."; qSrc.textContent = ""; return; }
      qText.textContent = `“${q.text}”`;
      qSrc.textContent = pretty(q.file.basename);
    };
    showQ();
    actionRow(qActs, [
      ["Source", (ev) => s.quotes[qi] && app.workspace.openLinkText(s.quotes[qi].file.path, sourcePath, ev.ctrlKey || ev.metaKey)],
      ["Another", () => { qi = (qi + 1) % Math.max(1, s.quotes.length); showQ(); }],
    ]);
  });
}

function footer(parent) {
  const f = h("footer", "vh-footer", parent);
  svg(SPARK, f, "vh-spark");
  h("span", "vh-footer-text", f, "That's everything for now.");
  const top = h("span", "vh-pill vh-pill-ghost vh-link", f, "Back to the top");
  top.addEventListener("click", () => root.scrollIntoView({ behavior: "smooth", block: "start" }));
}

// ─── VAULT HOME ───────────────────────────────────────────────────────────────
function renderHome() {
  root.classList.add("vh-root", "vh-w-home");

  divider(root, "Welcome Back", new Date().toLocaleDateString("en-GB", { weekday: "long", day: "numeric", month: "long" })).classList.add("vh-divider-top");

  // Hero collage
  const hero = h("section", "vh-hero vh-hero-home", root);
  const big = bg(h("div", "vh-panel vh-hero-art", hero), res(`${UI}/home/hero-eclipse.jpg`));
  svg(RINGS, big, "vh-hero-rings");
  h("div", "vh-hero-index", big, "0 · 1 · 2");
  const cap = h("div", "vh-hero-caption", big);
  h("div", "vh-kicker", cap, `${partOfDay()}. Welcome back to the Codex of`);
  h("h1", "vh-display", cap, "Emberdawn");
  h("p", "vh-hero-sub", cap, "One world, remembered in three ages: between what was and what will be.");
  searchBox(cap);

  const side = h("div", "vh-hero-side", hero);
  const medal = h("div", "vh-medallion vh-link-card vh-medallion-clock", side);
  bg(h("div", "vh-medallion-img", medal), res(`${UI}/home/world-map.jpg`));
  svg(RINGS, medal, "vh-medallion-rings");
  clock(medal);
  h("span", "vh-medallion-tag", medal, "The Known World");
  linkify(medal, "Codex/Cosmology/World Geography");

  const paper = h("div", "vh-panel vh-paper vh-ledger", side);
  h("div", "vh-micro", paper, "The Ledger");
  const stats = h("div", "vh-stats", paper);
  const codex = collectStats("Codex");
  const stat = (n, l) => {
    const s = h("div", "vh-stat", stats);
    const v = h("span", "vh-stat-n", s, n);
    h("span", "vh-stat-l", s, l);
    return v;
  };
  stat(fmtNum(codex.base.notes), "notes in the Codex");
  const totalWords = stat("…", "words written");
  stat(fmtSize(codex.base.size), "on disk");
  stat(fmtNum(codex.base.missing), "pages yet unwritten");
  stat(fmtNum(codex.base.images), "images");
  codex.full.then((s) => (totalWords.textContent = fmtNum(s.words)));
  const acts = h("div", "vh-pills", paper);
  pill(acts, "Cosmology", "Codex/Cosmology/_Cosmology Index");
  pill(acts, "The Chronicle", "The Chronicle", "vh-pill-solid");
  pill(acts, "Deep History", "Codex/Cosmology/Deep History Timeline");
  pill(acts, "Ground Rules", "Codex/Cosmology/Ground Rules");

  // The three ages
  const agesDiv = divider(root, "The Three Ages", "in the order they happened");
  pill(agesDiv, "Walk the Chronicle →", "The Chronicle", "vh-pill-sm");
  const rail = h("div", "vh-rail", root);
  WORLDS.forEach((w) => {
    const stop = h("div", "vh-rail-stop", rail);
    stop.dataset.world = w.key;
    h("span", "vh-rail-dot", stop);
    h("span", "vh-rail-era", stop, w.era);
  });
  const ages = h("section", "vh-ages", root);
  WORLDS.forEach((w) => {
    const card = h("article", "vh-age", ages);
    card.dataset.world = w.key;
    const arch = h("div", "vh-arch", card);
    const img = bg(h("div", "vh-arch-img", arch), art(w.key, w.images.card));
    h("div", "vh-arch-glow", img);
    h("span", "vh-arch-num", arch, w.numeral);
    const plaque = h("div", "vh-plaque", card);
    h("div", "vh-micro", plaque, `Age ${w.numeral} · ${w.eraLabel}`);
    h("h2", "vh-plaque-title", plaque, w.name);
    h("p", "vh-plaque-text", plaque, w.tagline);
    const foot = h("div", "vh-plaque-foot", plaque);
    h("span", "vh-pill vh-pill-ghost", foot, `${pages(w.root).length} notes`);
    h("span", "vh-enter", foot, "Enter →");
    linkify(card, w.home);
  });

  // Per-world statistics
  divider(root, "Needs You", "threads the Codex keeps asking for");
  renderNeeds(root, "Codex");

  divider(root, "The Archive", "how each age is growing");
  renderArchive(root);

  // Lower row: cosmology ticket + recents + table
  divider(root, "Beyond the Ages", "foundations, recent ink, the table");
  const lower = h("section", "vh-lower", root);

  const cos = h("article", "vh-ticket vh-cosmos", lower);
  h("div", "vh-ticket-frame", cos);
  svg(ORRERY, cos, "vh-orrery");
  const ct = h("div", "vh-ticket-body", cos);
  h("div", "vh-micro", ct, "The Foundations");
  h("h3", "vh-card-title", ct, "Cosmology");
  h("p", "vh-card-text", ct, "The ground rules beneath every age: aether and its cycles, the rings and moons, the peoples, the gods and the Faewild.");
  const cp = h("div", "vh-pills", ct);
  [
    ["Aether", "Codex/Cosmology/Aether"],
    ["The Sky", "Codex/Cosmology/The Sky/The Rings and Moons"],
    ["The Gods", "Codex/Cosmology/Divinity/The Gods"],
    ["The Faewild", "Codex/Cosmology/The Faewild/The Faewild"],
    ["Open Questions", "Codex/Cosmology/Open Questions"],
  ].forEach(([l, t]) => exists(t) && pill(cp, l, t));
  linkify(cos, "Codex/Cosmology/_Cosmology Index");

  const rec = h("article", "vh-panel vh-card-dark vh-recent-card", lower);
  h("div", "vh-micro", rec, "Recently inscribed");
  recentList(rec, "Codex", 7, true);

  const table = h("article", "vh-panel vh-beacon-card", lower);
  bg(h("div", "vh-beacon-img", table), res(`${UI}/home/beacon.jpg`));
  const tb = h("div", "vh-beacon-body", table);
  h("div", "vh-micro", tb, "At the Table");
  h("h3", "vh-card-title", tb, "Sessions & Players");
  const tl = h("div", "vh-pills vh-pills-col", tb);
  pages("Sessions")
    .sort((a, b) => ms(b) - ms(a))
    .slice(0, 4)
    .forEach((p) => pill(tl, noteTitle(p), p.file.path, "vh-pill-row"));
  pill(tl, "Venturer's Trail", "Venturer's Trail", "vh-pill-row");
  pill(tl, "Random Notes", "Random Notes", "vh-pill-row");

  divider(root, "Look Back", "something old, something said");
  renderLookBack(root, "Codex", art("shattered-crown", "hills rive scroll"));
  footer(root);
}

// ─── Chapter views: Locations (atlas + place cards) & Pantheons ──────────────
async function firstParagraph(file, max = 170) {
  try {
    const t = await app.vault.cachedRead(file);
    const para = t
      .replace(/^---\n[\s\S]*?\n---\n?/, "")
      .split(/\n\s*\n/)
      .map((p) => p.trim())
      .find((p) => p.length > 60 && !/^(#|>|\||-{3}|```|!\[|<|\*\*[^*]+:\*\*\s*$)/.test(p));
    if (!para) return "";
    const clean = para
      .replace(/\[\[([^\]|]*\|)?([^\]]*)\]\]/g, "$2")
      .replace(/\[([^\]]+)\]\([^)]+\)/g, "$1")
      .replace(/[*_`]/g, "")
      .replace(/^[-•]\s+/, "")
      .replace(/\s+/g, " ");
    return clean.length > max ? clean.slice(0, max).replace(/\s+\S*$/, "") + "…" : clean;
  } catch (e) {
    return "";
  }
}
const WORKING_NOTE = /prompt|ideas of|^network$|^readme$/i;

/** A place / pantheon card: arched picture (or an ornamental blank), name, excerpt, tags. */
function storyCard(parent, file, world, opts = {}) {
  const card = h("article", "vh-place" + (opts.tall ? " vh-place-tall" : ""), parent);
  const imgFile = noteImageFile(file, world);
  const mapFile = opts.maps ? noteMapFile(file, world) : null;
  const pic = h("div", "vh-place-pic", card);
  const shown = imgFile || mapFile;
  if (shown) {
    bg(pic, fileUrl(shown));
    if (!imgFile) pic.classList.add("is-map");
  } else {
    pic.classList.add("is-blank");
    svg(ROSETTE, pic, "vh-place-rose");
    h("span", "vh-place-initial", pic, pretty(file.basename).replace(/^(The|An|A)\s+/, "").charAt(0));
    h("span", "vh-place-hint", pic, "awaiting illustration");
  }
  if (mapFile && imgFile) {
    const m = h("span", "vh-place-badge", pic, "Map");
    m.title = "Open the settlement map";
    m.addEventListener("click", (e) => { e.stopPropagation(); app.workspace.openLinkText(mapFile.path, sourcePath, e.ctrlKey || e.metaKey); });
  }
  const body = h("div", "vh-place-body", card);
  h("div", "vh-place-name", body, opts.title || pretty(file.basename));
  const ex = h("p", "vh-place-text", body);
  firstParagraph(file, opts.tall ? 220 : 140).then((t) => (ex.textContent = t));
  if (opts.chips?.length) {
    const chips = h("div", "vh-place-chips", body);
    opts.chips.forEach(([label, target]) => {
      const c = h("span", "vh-chip", chips, label);
      c.addEventListener("click", (e) => { e.stopPropagation(); app.workspace.openLinkText(target, sourcePath, e.ctrlKey || e.metaKey); });
      c.classList.add("vh-link");
    });
  }
  linkify(card, file.path);
  return card;
}

function groupBy(notes, folder) {
  const groups = new Map();
  notes.forEach((p) => {
    const rel = p.file.folder.slice(folder.length).replace(/^\//, "");
    const g = rel || "General";
    if (!groups.has(g)) groups.set(g, []);
    groups.get(g).push(p);
  });
  return groups;
}
function tfile(p) {
  return app.vault.getAbstractFileByPath(p.file.path);
}

function renderLocations(drawer, w, s, folder, notes) {
  drawer.className = "vh-drawer vh-drawer-dark vh-locations";
  drawer.innerHTML = "";

  // Atlas
  if (w.atlas) {
    const atlasFile = app.vault.getAbstractFileByPath(w.atlas.image);
    const atlas = h("div", "vh-atlas", drawer);
    if (atlasFile) bg(h("div", "vh-atlas-img", atlas), fileUrl(atlasFile));
    svg(RINGS, atlas, "vh-atlas-rings");
    const cap = h("div", "vh-atlas-cap", atlas);
    h("div", "vh-micro", cap, "The Atlas");
    h("h3", "vh-card-title", cap, w.atlas.caption);
    const acts = h("div", "vh-pills", cap);
    if (atlasFile) pill(acts, "Open full map", atlasFile.path, "vh-pill-solid");
    if (w.atlas.note && exists(w.atlas.note)) pill(acts, pretty(w.atlas.note.split("/").pop()), w.atlas.note);
  }

  const working = notes.filter((p) => WORKING_NOTE.test(p.file.name));
  const places = notes.filter((p) => !working.includes(p));
  const groups = groupBy(places, folder);
  const order = s.order || [];
  const keys = [...groups.keys()].sort((a, b) => {
    const ia = order.indexOf(a), ib = order.indexOf(b);
    return (ia < 0 ? 99 : ia) - (ib < 0 ? 99 : ib) || a.localeCompare(b);
  });
  keys.forEach((g) => {
    const list = groups.get(g).sort((a, b) => a.file.name.localeCompare(b.file.name));
    const head = h("div", "vh-loc-head", drawer);
    h("span", "vh-loc-title", head, g === "General" ? s.label : g.split("/").pop());
    if (g.includes("/")) h("span", "vh-loc-parent", head, g.split("/").slice(0, -1).join(" · "));
    h("span", "vh-loc-count", head, String(list.length));
    h("span", "vh-divider-line", head);
    const grid = h("div", "vh-loc-grid", drawer);
    list.forEach((p) => { const f = tfile(p); if (f) storyCard(grid, f, w.key, { maps: true }); });
  });
  if (working.length) {
    const wn = h("div", "vh-loc-working", drawer);
    h("span", "vh-micro", wn, "Working notes");
    working.forEach((p) => pill(wn, pretty(p.file.name), p.file.path, "vh-pill-ghost"));
  }
}

function renderPantheons(drawer, w, s, folder, notes) {
  drawer.className = "vh-drawer vh-drawer-dark vh-pantheons";
  drawer.innerHTML = "";
  const intro = h("div", "vh-loc-working", drawer);
  h("span", "vh-micro", intro, "Mythology");
  notes.filter((p) => p.file.folder === folder).forEach((p) => pill(intro, pretty(p.file.name), p.file.path, "vh-pill-ghost"));

  const groups = groupBy(notes.filter((p) => p.file.folder !== folder), folder);
  const grid = h("div", "vh-pantheon-grid", drawer);
  [...groups.keys()].sort().forEach((g) => {
    const list = groups.get(g);
    // the pantheon's hub note is the "_Name" file (or the first note)
    const hub = list.find((p) => p.file.name.startsWith("_")) || list[0];
    const f = tfile(hub);
    if (!f) return;
    const heads = (app.metadataCache.getFileCache?.(f)?.headings || [])
      .filter((x) => x.level === 2 && !/hook|scaffold|still open|character of the faith/i.test(x.heading))
      .slice(0, 5)
      .map((x) => [x.heading.replace(/\s*[*(].*$/, "").replace(/\s+—.*$/, ""), `${f.path.replace(/\.md$/, "")}#${x.heading}`]);
    const children = list.filter((p) => p !== hub).map((p) => [pretty(p.file.name), p.file.path]);
    const card = storyCard(grid, f, w.key, { tall: true, title: g, chips: [...heads, ...children] });
    card.classList.add("vh-pantheon");
  });
}

/** Bestiary: a gallery of creature cards, with category / role / tier read from the note. */
const BEAST_GROUPS = { General: "Creatures", Daggerheart_Statblocks: "Daggerheart Stat Blocks" };
async function beastTags(file) {
  try {
    const t = await app.vault.cachedRead(file);
    const grab = (label) => (t.match(new RegExp(`\\*\\*${label}:\\*\\*\\s*([^|\\n]+)`, "i")) || [])[1]?.trim();
    const tags = [];
    const cat = grab("Category") || grab("Type");
    if (cat) tags.push(cat.split(/\s+[—–-]\s+/)[0].replace(/[*_[\]]/g, ""));
    const role = grab("Role");
    if (role) tags.push(role.replace(/[*_]/g, ""));
    const tiers = [...new Set([...t.matchAll(/\*\*Tier:\*\*\s*(\d)/gi)].map((m) => m[1]))];
    if (tiers.length) tags.push("Tier " + tiers.join("·"));
    return tags.slice(0, 3);
  } catch (e) {
    return [];
  }
}
function renderBestiary(drawer, w, s, folder, notes) {
  drawer.className = "vh-drawer vh-drawer-dark vh-bestiary";
  drawer.innerHTML = "";
  const indexes = notes.filter((p) => p.file.name.startsWith("_"));
  if (indexes.length) {
    const intro = h("div", "vh-loc-working", drawer);
    h("span", "vh-micro", intro, "Bestiary");
    indexes.forEach((p) => pill(intro, pretty(p.file.name), p.file.path, "vh-pill-ghost"));
  }
  const groups = groupBy(notes.filter((p) => !indexes.includes(p)), folder);
  [...groups.keys()]
    .sort((a, b) => (a === "General" ? -1 : b === "General" ? 1 : a.localeCompare(b)))
    .forEach((g) => {
      const list = groups.get(g).sort((a, b) => a.file.name.localeCompare(b.file.name));
      if (groups.size > 1 || indexes.length) {
        const head = h("div", "vh-loc-head", drawer);
        h("span", "vh-loc-title", head, BEAST_GROUPS[g] || g.replace(/_/g, " "));
        h("span", "vh-loc-count", head, String(list.length));
        h("span", "vh-divider-line", head);
      }
      const grid = h("div", "vh-beast-grid", drawer);
      list.forEach((p) => {
        const f = tfile(p);
        if (!f) return;
        const card = storyCard(grid, f, w.key, {});
        card.classList.add("vh-beast");
        const body = card.querySelector(".vh-place-body");
        const tagRow = h("div", "vh-beast-tags", body);
        beastTags(f).then((tags) => tags.forEach((t) => h("span", "vh-beast-tag", tagRow, t)));
      });
    });
}

// ─── WORLD HOME ───────────────────────────────────────────────────────────────
function renderWorld(w) {
  root.classList.add("vh-root", "vh-w-" + w.key);
  const idx = WORLDS.indexOf(w);

  // Top bar
  const bar = h("nav", "vh-topbar", root);
  pill(bar, "← The Codex", HOME, "vh-pill-ghost");
  h("span", "vh-topbar-age", bar, `Age ${w.numeral} of ${WORLDS.length}`);
  const nav = h("span", "vh-topbar-nav", bar);
  if (idx > 0) pill(nav, `‹ ${WORLDS[idx - 1].name}`, WORLDS[idx - 1].home, "vh-pill-ghost");
  if (idx < WORLDS.length - 1) pill(nav, `${WORLDS[idx + 1].name} ›`, WORLDS[idx + 1].home, "vh-pill-ghost");

  // Hero collage
  const hero = h("section", "vh-hero vh-hero-world", root);
  const big = bg(h("div", "vh-panel vh-hero-art", hero), art(w.key, w.images.hero));
  h("div", "vh-hero-numeral", big, w.numeral);
  const vt = h("div", "vh-vertical-tag", big);
  h("span", null, vt, w.era);
  h("span", "vh-vertical-dot", vt);
  h("span", null, vt, w.eraLabel);
  const cap = h("div", "vh-hero-caption", big);
  h("div", "vh-kicker", cap, `Age ${w.numeral} · ${w.eraLabel}`);
  h("h1", "vh-display", cap, w.title);
  h("p", "vh-hero-sub", cap, w.tagline);

  const side = h("div", "vh-hero-side", hero);
  const medal = h("div", "vh-medallion", side);
  bg(h("div", "vh-medallion-img", medal), art(w.key, w.images.medallion));
  svg(RINGS, medal, "vh-medallion-rings");

  const pitch = h("div", "vh-panel vh-accent-panel", side);
  h("div", "vh-micro", pitch, "The Premise");
  h("p", "vh-pitch", pitch, w.pitch);
  const acts = h("div", "vh-pills", pitch);
  w.actions.forEach(([l, t]) => exists(t) && pill(acts, l, t, "vh-pill-solid"));

  renderStrip(root, w);

  // Codex chapters
  divider(root, "Chapters", "open one to list its pages");
  const grid = h("section", "vh-chapters", root);
  const drawer = h("section", "vh-drawer", root);
  drawer.hidden = true;
  let openKey = null;

  w.sections.forEach((s, i) => {
    const card = h("article", "vh-chapter", grid);
    const arch = h("div", "vh-arch vh-arch-sm", card);
    bg(h("div", "vh-arch-img", arch), art(w.key, s.img));
    h("span", "vh-chapter-num", arch, String(i + 1).padStart(2, "0"));
    const pl = h("div", "vh-chapter-plaque", card);
    h("div", "vh-chapter-title", pl, s.label);
    h("div", "vh-chapter-sub", pl, s.sub);
    if (s.folder) {
      const folder = `${w.root}/${s.folder}`;
      const notes = pages(folder);
      h("span", "vh-chapter-count", arch, String(notes.length));
      card.addEventListener("click", () => {
        if (openKey === s.label) {
          openKey = null;
          drawer.hidden = true;
          card.classList.remove("is-open");
          return;
        }
        grid.querySelectorAll(".is-open").forEach((c) => c.classList.remove("is-open"));
        card.classList.add("is-open");
        openKey = s.label;
        if (s.view === "locations") renderLocations(drawer, w, s, folder, notes);
        else if (s.view === "pantheons") renderPantheons(drawer, w, s, folder, notes);
        else if (s.view === "bestiary") renderBestiary(drawer, w, s, folder, notes);
        else fillDrawer(drawer, s, folder, notes);
        drawer.hidden = false;
        drawer.scrollIntoView({ behavior: "smooth", block: "nearest" });
      });
    } else if (s.link) {
      h("span", "vh-chapter-count vh-chapter-arrow", arch, "→");
      linkify(card, s.link);
    }
  });

  // Quest board
  if (w.quests) {
    divider(root, "The Quest Board", "adventures by tier");
    renderQuests(root, w);
  }

  // Features + recents
  divider(root, "Pillars of the Age", "the notes everything else leans on");
  const lower = h("section", "vh-lower vh-lower-world", root);
  const feats = h("div", "vh-features", lower);
  w.features.forEach(([label, target, img]) => {
    if (!exists(target)) return;
    const f = h("article", "vh-feature", feats);
    const tf = app.vault.getAbstractFileByPath(target + ".md");
    const own = tf && noteImageFile(tf, w.key);
    const c = bg(h("div", "vh-feature-img", f), own ? fileUrl(own) : art(w.key, img));
    svg(ROSETTE, c, "vh-feature-rose");
    h("div", "vh-feature-label", f, label);
    linkify(f, target);
  });
  const rec = h("article", "vh-panel vh-card-dark vh-recent-card", lower);
  h("div", "vh-micro", rec, "Recently inscribed");
  recentList(rec, w.root, 6, false);

  divider(root, "Needs You", "unwritten and thin pages in this age");
  renderNeeds(root, w.root);
  divider(root, "Look Back", "something old, something said");
  renderLookBack(root, w.root, art(w.key, w.images.card));
  footer(root);
}

function fillDrawer(drawer, s, folder, notes) {
  drawer.className = "vh-drawer";
  drawer.innerHTML = "";
  const head = h("div", "vh-drawer-head", drawer);
  h("div", "vh-micro", head, "Chapter");
  h("h3", "vh-card-title", head, s.label);
  const index = notes.find((p) => p.file.folder === folder && p.file.name.startsWith("_"));
  if (index) pill(head, "Open index", index.file.path, "vh-pill-solid");

  const groups = new Map();
  notes
    .filter((p) => p !== index)
    .sort((a, b) => noteTitle(a).localeCompare(noteTitle(b)))
    .forEach((p) => {
      const rel = p.file.folder.slice(folder.length).replace(/^\//, "");
      const g = rel ? rel.split("/")[0].replace(/_/g, " ") : "General";
      if (!groups.has(g)) groups.set(g, []);
      groups.get(g).push(p);
    });
  const cols = h("div", "vh-drawer-cols", drawer);
  [...groups.entries()]
    .sort((a, b) => (a[0] === "General" ? -1 : b[0] === "General" ? 1 : a[0].localeCompare(b[0])))
    .forEach(([g, list]) => {
      const col = h("div", "vh-drawer-group", cols);
      h("div", "vh-drawer-group-title", col, `${g} · ${list.length}`);
      const ul = h("ul", "vh-drawer-list", col);
      list.forEach((p) => linkify(h("li", null, ul, noteTitle(p)), p.file.path));
    });
}

function renderQuests(parent, w) {
  const q = w.quests;
  const board = h("section", "vh-quests", parent);
  let columns;
  if (q.split) {
    const all = pages(`${w.root}/${q.folder}`);
    columns = new Map();
    all.forEach((p) => {
      const k = q.split(p.file.name);
      if (!columns.has(k)) columns.set(k, []);
      columns.get(k).push(p);
    });
  } else {
    columns = new Map(q.columns.map((c) => [c.replace("_", " "), pages(`${w.root}/${q.folder}/${c}`)]));
  }
  [...columns.entries()].forEach(([label, list], i) => {
    const col = h("div", "vh-quest-col", board);
    const head = h("div", "vh-quest-head", col);
    h("span", "vh-quest-tier", head, label);
    h("span", "vh-quest-n", head, String(list.length));
    const ul = h("div", "vh-quest-list", col);
    list
      .sort((a, b) => noteTitle(a).localeCompare(noteTitle(b)))
      .forEach((p) => {
        const item = h("div", "vh-quest", ul);
        svg(SPARK, item, "vh-spark");
        const t = noteTitle(p).replace(/^Bounty /, "");
        h("span", null, item, t.charAt(0).toUpperCase() + t.slice(1));
        linkify(item, p.file.path);
      });
    if (!list.length) h("div", "vh-empty", ul, "Unwritten, for now.");
  });
}

// ─── Dispatch ─────────────────────────────────────────────────────────────────
if (input?.page === "world") {
  const w = WORLDS.find((x) => x.key === input.world);
  if (w) renderWorld(w);
  else h("p", null, root, `Unknown world "${input.world}".`);
} else {
  renderHome();
}
