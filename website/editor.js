(() => {
  const d = document;
  if (d.getElementById("ed-bar")) return;

  // Inject Studio Editor CSS
  const style = d.createElement("style");
  style.textContent = `
    body.editing a.age, body.editing a.chapter, body.editing a.oa-link { cursor: default; }
    body.editing [data-e] {
      outline: 1px dashed transparent;
      outline-offset: 3px;
      border-radius: 3px;
      transition: outline-color .15s, background-color .15s;
      cursor: text;
    }
    body.editing [data-e]:hover {
      outline-color: rgba(217,181,110,.7);
      background-color: rgba(217,181,110,.10);
    }
    body.editing [data-e]:focus {
      outline: 2px solid #d9b56e;
      background-color: rgba(217,181,110,.16);
    }
    body.editing [data-e].ed-dirty {
      outline: 1px solid #e0a85a;
      background-color: rgba(224,168,90,.12);
    }
    body.editing img[data-crop] {
      cursor: grab;
      user-select: none;
      -webkit-user-drag: none;
      transition: none !important;
    }
    body.editing img[data-crop]:active { cursor: grabbing; }
    body.editing .ed-img-host {
      position: relative;
    }
    body.editing .ed-img-sel {
      outline: 2px solid #d9b56e !important;
      outline-offset: 2px;
      box-shadow: 0 0 0 4px rgba(217,181,110,.25);
    }
    body.editing .ed-img-dirty {
      outline: 2px solid #4cc9a6;
      outline-offset: 1px;
    }
    #ed-bar {
      position: fixed;
      left: 50%;
      bottom: 16px;
      transform: translateX(-50%);
      z-index: 9999;
      display: flex;
      flex-wrap: wrap;
      align-items: center;
      justify-content: center;
      gap: 8px 10px;
      max-width: calc(100vw - 24px);
      padding: 10px 14px;
      border-radius: 14px;
      background: rgba(16, 15, 22, .94);
      color: #f0e6d2;
      border: 1px solid rgba(217, 181, 110, .65);
      box-shadow: 0 18px 44px rgba(0, 0, 0, .65), inset 0 1px 0 rgba(255,255,255,.08);
      backdrop-filter: blur(12px);
      font-family: system-ui, -apple-system, Segoe UI, sans-serif;
      font-size: 12px;
      line-height: 1.2;
    }
    #ed-bar .ed-sep { width: 1px; height: 20px; background: rgba(217,181,110,.3); }
    #ed-bar .ed-tag {
      font-weight: 700;
      letter-spacing: .12em;
      text-transform: uppercase;
      color: #d9b56e;
      font-size: 11px;
    }
    #ed-bar a, #ed-bar button {
      appearance: none;
      border: 1px solid rgba(217,181,110,.4);
      background: rgba(255,255,255,.05);
      color: #f0e6d2;
      border-radius: 8px;
      padding: 6px 10px;
      font: inherit;
      font-size: 12px;
      text-decoration: none;
      cursor: pointer;
      white-space: nowrap;
      transition: background .15s, border-color .15s, color .15s;
    }
    #ed-bar a:hover, #ed-bar button:hover {
      background: rgba(217,181,110,.2);
      border-color: #d9b56e;
    }
    #ed-bar a.on, #ed-bar button.on {
      background: #d9b56e;
      color: #14100a;
      border-color: #d9b56e;
      font-weight: 600;
    }
    #ed-bar button.ed-save {
      background: #2f8f6b;
      border-color: #4cc9a6;
      color: #fff;
      font-weight: 600;
    }
    #ed-bar button.ed-save:hover { background: #38a57c; }
    #ed-bar button.ed-save:disabled { opacity: .45; cursor: default; }
    #ed-bar .ed-img-ctrl {
      display: none;
      align-items: center;
      gap: 8px;
      padding: 3px 8px;
      border-radius: 8px;
      background: rgba(217,181,110,.1);
      border: 1px solid rgba(217,181,110,.32);
    }
    #ed-bar .ed-img-ctrl.show { display: flex; }
    #ed-bar .ed-img-ctrl code {
      color: #f0cf88;
      font-family: ui-monospace, Consolas, monospace;
      font-size: 11px;
    }
    #ed-bar input[type="range"] {
      width: 84px;
      accent-color: #d9b56e;
      cursor: pointer;
    }
    #ed-toast {
      position: fixed;
      left: 50%;
      bottom: 78px;
      transform: translateX(-50%);
      z-index: 10000;
      padding: 8px 14px;
      border-radius: 10px;
      background: rgba(20, 18, 28, .96);
      color: #f5ebd4;
      border: 1px solid rgba(217,181,110,.6);
      font-family: system-ui, sans-serif;
      font-size: 12.5px;
      box-shadow: 0 12px 30px rgba(0,0,0,.55);
      opacity: 0;
      pointer-events: none;
      transition: opacity .2s;
    }
    #ed-toast.show { opacity: 1; }
    body.editing { padding-bottom: 84px; }
  `;
  d.head.appendChild(style);

  // State
  let editing = true;
  let serverAvailable = false;
  const focusEdits = new Map(); // cropId -> { pos: "X% Y%", zoom: 1.0 } | null (reset)
  const textEdits = new Map();  // ref -> newHtml
  const origText = new Map();   // ref -> initial normalized html
  const origFocus = new Map();  // cropId -> { x, y, zoom }
  let selectedCropId = null;

  const toastEl = d.createElement("div");
  toastEl.id = "ed-toast";
  d.body.appendChild(toastEl);
  let toastTimer = null;
  function toast(msg, ms = 2800) {
    toastEl.textContent = msg;
    toastEl.classList.add("show");
    clearTimeout(toastTimer);
    toastTimer = setTimeout(() => toastEl.classList.remove("show"), ms);
  }

  function parsePos(str) {
    const m = String(str || "50% 50%").match(/(-?\d+(?:\.\d+)?)%\s+(-?\d+(?:\.\d+)?)%/);
    return m ? [parseFloat(m[1]), parseFloat(m[2])] : [50, 50];
  }

  function getImgFocus(im) {
    const cs = getComputedStyle(im);
    const rawFp = im.style.getPropertyValue("--fp").trim() || cs.getPropertyValue("--fp").trim() || cs.objectPosition;
    const [x, y] = parsePos(rawFp);
    const rawZ = im.style.getPropertyValue("--fz").trim() || cs.getPropertyValue("--fz").trim();
    const zoom = rawZ ? parseFloat(rawZ) || 1 : 1;
    return { x, y, zoom };
  }

  function applyCropToDOM(cid, x, y, zoom, markDirty = true) {
    const cx = Math.max(0, Math.min(100, Math.round(x * 10) / 10));
    const cy = Math.max(0, Math.min(100, Math.round(y * 10) / 10));
    const cz = Math.max(1, Math.min(2.5, Math.round(zoom * 100) / 100));
    const posStr = `${cx}% ${cy}%`;
    d.querySelectorAll(`img[data-crop="${CSS.escape(cid)}"]`).forEach(im => {
      im.style.setProperty("--fp", posStr);
      if (Math.abs(cz - 1) > 0.005) im.style.setProperty("--fz", String(cz));
      else im.style.removeProperty("--fz");
      const box = im.closest(".pic-in,.age-img,.arch,.wrow-pic,.medallion,.shards,.oa-hero-img,.hook .pic,.beast") || im;
      box.classList.toggle("ed-img-dirty", markDirty);
    });
    if (markDirty) {
      focusEdits.set(cid, { pos: posStr, zoom: cz });
    }
    if (selectedCropId === cid) updateImgCtrl(cid, cx, cy, cz);
    updateSaveBtn();
  }

  function cleanHtml(el) {
    // Preserve simple inline formatting while stripping browser contenteditable cruft
    let h = el.innerHTML;
    h = h.replace(/&nbsp;/g, " ");
    h = h.replace(/<b(\s[^>]*)?>/gi, "<strong>").replace(/<\/b>/gi, "</strong>");
    h = h.replace(/<i(\s[^>]*)?>/gi, "<em>").replace(/<\/i>/gi, "</em>");
    h = h.replace(/<br\s*\/?>$/i, "");
    h = h.replace(/<\/?(div|p|span)(\s[^>]*)?>/gi, "");
    return h.trim();
  }

  // Build floating Studio Toolbar
  const pageName = location.pathname.split("/").pop() || "index.html";
  const isOaCulture = /^oa-[a-z]+\.html$/.test(pageName);
  const pages = [
    ["index.html", "Home"],
    ["old-armis.html", "Old Armis"],
    ["shattered-crown.html", "Shattered Crown"],
    ["brightvale.html", "Brightvale"],
  ];

  const bar = d.createElement("div");
  bar.id = "ed-bar";
  bar.innerHTML = `
    <span class="ed-tag">Studio</span>
    ${pages.map(([f, label]) => `<a href="${f}?edit=1" class="${pageName === f || (isOaCulture && f === "old-armis.html") ? "on" : ""}" data-ed-nav>${label}</a>`).join("")}
    <span class="ed-sep"></span>
    <button type="button" id="ed-mode" class="on" title="Toggle between Edit and Preview">Editing</button>
    <div class="ed-img-ctrl" id="ed-img-ctrl">
      <code id="ed-img-info"></code>
      <label style="display:flex;align-items:center;gap:4px">Zoom <input type="range" id="ed-zoom" min="1" max="2.5" step="0.02" value="1"></label>
      <button type="button" id="ed-center" title="Center at 50% 50%">Center</button>
      <button type="button" id="ed-reset" title="Reset crop to default">Reset</button>
    </div>
    <span class="ed-sep"></span>
    <button type="button" id="ed-save" class="ed-save" disabled>Save &amp; Rebuild</button>
    <button type="button" id="ed-copy" title="Copy changes as JSON">Copy JSON</button>
    <button type="button" id="ed-discard" title="Reload page without saving">Discard</button>
  `;
  d.body.appendChild(bar);

  const btnMode = bar.querySelector("#ed-mode");
  const btnSave = bar.querySelector("#ed-save");
  const btnCopy = bar.querySelector("#ed-copy");
  const btnDiscard = bar.querySelector("#ed-discard");
  const imgCtrl = bar.querySelector("#ed-img-ctrl");
  const imgInfo = bar.querySelector("#ed-img-info");
  const zoomSlider = bar.querySelector("#ed-zoom");
  const btnCenter = bar.querySelector("#ed-center");
  const btnReset = bar.querySelector("#ed-reset");

  function dirtyCount() {
    return focusEdits.size + textEdits.size;
  }

  function updateSaveBtn() {
    const n = dirtyCount();
    btnSave.disabled = n === 0;
    btnSave.textContent = serverAvailable
      ? (n ? `Save & Rebuild (${n})` : "Saved")
      : (n ? `Copy Changes (${n})` : "No changes");
  }

  function updateImgCtrl(cid, x, y, zoom) {
    imgCtrl.classList.add("show");
    imgInfo.textContent = `${cid} · ${x}% ${y}% · ${zoom.toFixed(2)}×`;
    zoomSlider.value = String(zoom);
  }

  function selectImage(cid) {
    d.querySelectorAll(".ed-img-sel").forEach(el => el.classList.remove("ed-img-sel"));
    selectedCropId = cid;
    if (!cid) {
      imgCtrl.classList.remove("show");
      return;
    }
    const im = d.querySelector(`img[data-crop="${CSS.escape(cid)}"]`);
    if (!im) return;
    const box = im.closest(".pic-in,.age-img,.arch,.wrow-pic,.medallion,.shards,.oa-hero-img,.hook .pic,.beast") || im;
    box.classList.add("ed-img-sel");
    const cur = getImgFocus(im);
    updateImgCtrl(cid, cur.x, cur.y, cur.zoom);
  }

  // Detect local edit.py server
  fetch("/api/ping").then(r => {
    if (r.ok) {
      serverAvailable = true;
      updateSaveBtn();
      toast("Studio Editor ready — drag any image to reframe, click any text to edit (Ctrl+S to save)", 3600);
    } else {
      throw new Error();
    }
  }).catch(() => {
    serverAvailable = false;
    updateSaveBtn();
    toast("Static edit mode — drag images / edit text, then Copy JSON (or run: python website/edit.py for 1-click save)", 4500);
  });

  // Warn before switching pages with unsaved edits
  bar.querySelectorAll("[data-ed-nav]").forEach(a => {
    a.addEventListener("click", e => {
      if (dirtyCount() > 0 && !confirm("You have unsaved changes on this page. Switch pages anyway?")) {
        e.preventDefault();
      }
    });
  });

  // Wire editable text elements
  const editEls = [...d.querySelectorAll("[data-e]")];
  editEls.forEach(el => {
    const ref = el.dataset.e;
    origText.set(ref, cleanHtml(el));
    el.addEventListener("input", () => {
      const val = cleanHtml(el);
      if (val === origText.get(ref)) {
        textEdits.delete(ref);
        el.classList.remove("ed-dirty");
      } else {
        textEdits.set(ref, val);
        el.classList.add("ed-dirty");
      }
      updateSaveBtn();
    });
    el.addEventListener("keydown", e => {
      if (e.key === "Enter" && /^H[1-6]|SPAN$/.test(el.tagName)) {
        e.preventDefault();
        el.blur();
      }
    });
    el.addEventListener("click", e => {
      if (editing && el.closest("a")) {
        e.preventDefault();
        e.stopPropagation();
      }
    });
  });

  // Wire crop-draggable images
  const cropImgs = [...d.querySelectorAll("img[data-crop]")].filter(
    im => !im.closest(".umbra-bg,.annals-bg,.atlas")
  );
  cropImgs.forEach(im => {
    const cid = im.dataset.crop;
    if (!origFocus.has(cid)) origFocus.set(cid, getImgFocus(im));

    im.addEventListener("pointerdown", e => {
      if (!editing || e.button !== 0) return;
      e.preventDefault();
      e.stopPropagation();
      selectImage(cid);
      const startX = e.clientX, startY = e.clientY;
      const start = getImgFocus(im);
      const rect = im.getBoundingClientRect();
      const sensX = Math.max(120, rect.width);
      const sensY = Math.max(120, rect.height);
      im.setPointerCapture(e.pointerId);

      const onMove = ev => {
        const dx = ev.clientX - startX;
        const dy = ev.clientY - startY;
        const nx = start.x - (dx / sensX) * 100;
        const ny = start.y - (dy / sensY) * 100;
        applyCropToDOM(cid, nx, ny, start.zoom, true);
      };
      const onUp = () => {
        im.removeEventListener("pointermove", onMove);
        im.removeEventListener("pointerup", onUp);
        im.removeEventListener("pointercancel", onUp);
      };
      im.addEventListener("pointermove", onMove);
      im.addEventListener("pointerup", onUp);
      im.addEventListener("pointercancel", onUp);
    });

    im.addEventListener("click", e => {
      if (!editing) return;
      e.preventDefault();
      e.stopPropagation();
      selectImage(cid);
    });

    im.addEventListener("wheel", e => {
      if (!editing || !e.shiftKey) return;
      e.preventDefault();
      selectImage(cid);
      const cur = getImgFocus(im);
      const nextZ = cur.zoom + (e.deltaY < 0 ? 0.06 : -0.06);
      applyCropToDOM(cid, cur.x, cur.y, nextZ, true);
    }, { passive: false });
  });

  // Prevent link navigation on .age / .chapter / .oa-link cards while editing;
  // keep ?edit=1 when following intra-site links (e.g. culture switcher or Preview-mode clicks)
  function keepEditParam(a) {
    const raw = a.getAttribute("href") || "";
    if (!raw || raw.startsWith("#") || /^(?:https?:|mailto:|javascript:)/i.test(raw)) return;
    const [base, hash] = raw.split("#");
    if (!/\.html$/i.test(base) || base.includes("edit=1")) return;
    a.setAttribute("href", base + "?edit=1" + (hash ? "#" + hash : ""));
  }
  d.querySelectorAll(".cult-nav a, .topbar a.brand, footer a, a.oa-link, a.age, a.chapter").forEach(a => {
    keepEditParam(a);
    const isCard = a.matches("a.age, a.chapter, a.oa-link");
    a.addEventListener("click", e => {
      if (editing && isCard) {
        e.preventDefault();
        return;
      }
      if (dirtyCount() > 0 && !confirm("You have unsaved changes on this page. Switch pages anyway?")) {
        e.preventDefault();
      }
    });
  });

  // Toolbar image controls
  zoomSlider.addEventListener("input", () => {
    if (!selectedCropId) return;
    const im = d.querySelector(`img[data-crop="${CSS.escape(selectedCropId)}"]`);
    if (!im) return;
    const cur = getImgFocus(im);
    applyCropToDOM(selectedCropId, cur.x, cur.y, parseFloat(zoomSlider.value), true);
  });

  btnCenter.addEventListener("click", () => {
    if (!selectedCropId) return;
    const im = d.querySelector(`img[data-crop="${CSS.escape(selectedCropId)}"]`);
    if (!im) return;
    const cur = getImgFocus(im);
    applyCropToDOM(selectedCropId, 50, 50, cur.zoom, true);
  });

  btnReset.addEventListener("click", () => {
    if (!selectedCropId) return;
    const cid = selectedCropId;
    d.querySelectorAll(`img[data-crop="${CSS.escape(cid)}"]`).forEach(im => {
      im.style.removeProperty("--fp");
      im.style.removeProperty("--fz");
      const box = im.closest(".pic-in,.age-img,.arch,.wrow-pic,.medallion,.shards,.oa-hero-img,.hook .pic,.beast") || im;
      box.classList.add("ed-img-dirty");
    });
    focusEdits.set(cid, null); // explicit delete from focus.json
    const im = d.querySelector(`img[data-crop="${CSS.escape(cid)}"]`);
    if (im) {
      const cur = getImgFocus(im);
      updateImgCtrl(cid, cur.x, cur.y, cur.zoom);
    }
    updateSaveBtn();
  });

  // Arrow-key fine nudging when an image is selected and not typing in text
  d.addEventListener("keydown", e => {
    if ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === "s") {
      e.preventDefault();
      if (dirtyCount() > 0) doSave();
      return;
    }
    if (!editing || !selectedCropId) return;
    if (d.activeElement && d.activeElement.isContentEditable) return;
    if (!["ArrowLeft", "ArrowRight", "ArrowUp", "ArrowDown"].includes(e.key)) return;
    e.preventDefault();
    const im = d.querySelector(`img[data-crop="${CSS.escape(selectedCropId)}"]`);
    if (!im) return;
    const cur = getImgFocus(im);
    const step = e.shiftKey ? 5 : 1;
    let { x, y } = cur;
    if (e.key === "ArrowLeft") x += step;
    if (e.key === "ArrowRight") x -= step;
    if (e.key === "ArrowUp") y += step;
    if (e.key === "ArrowDown") y -= step;
    applyCropToDOM(selectedCropId, x, y, cur.zoom, true);
  });

  function setEditMode(on) {
    editing = on;
    d.body.classList.toggle("editing", on);
    editEls.forEach(el => {
      if (on) el.setAttribute("contenteditable", "true");
      else el.removeAttribute("contenteditable");
    });
    btnMode.textContent = on ? "Editing" : "Preview";
    btnMode.classList.toggle("on", on);
    if (!on) selectImage(null);
  }

  btnMode.addEventListener("click", () => setEditMode(!editing));

  function buildPayload() {
    const focus = {};
    focusEdits.forEach((v, k) => { focus[k] = v; });
    const texts = {};
    textEdits.forEach((v, k) => { texts[k] = v; });
    return { focus, texts };
  }

  async function doSave() {
    const payload = buildPayload();
    if (!serverAvailable) {
      await copyJson();
      return;
    }
    btnSave.disabled = true;
    btnSave.textContent = "Saving…";
    try {
      const res = await fetch("/api/save", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(payload),
      });
      const data = await res.json();
      if (!res.ok || !data.ok) {
        throw new Error(data.error || "Save failed");
      }
      // Sync originals & clear dirty state
      textEdits.forEach((v, k) => {
        origText.set(k, v);
        d.querySelectorAll(`[data-e="${CSS.escape(k)}"]`).forEach(el => el.classList.remove("ed-dirty"));
      });
      textEdits.clear();
      focusEdits.clear();
      d.querySelectorAll(".ed-img-dirty").forEach(el => el.classList.remove("ed-img-dirty"));
      updateSaveBtn();
      toast(`Saved ${data.focus_updated} crop(s), ${data.text_updated} text edit(s) & rebuilt site!`, 3500);
    } catch (err) {
      updateSaveBtn();
      toast(`Error: ${err.message}`, 5000);
    }
  }

  async function copyJson() {
    const txt = JSON.stringify(buildPayload(), null, 2);
    try {
      await navigator.clipboard.writeText(txt);
      toast("Copied JSON to clipboard!");
    } catch {
      prompt("Copy your edits JSON:", txt);
    }
  }

  btnSave.addEventListener("click", doSave);
  btnCopy.addEventListener("click", copyJson);
  btnDiscard.addEventListener("click", () => {
    if (dirtyCount() === 0 || confirm("Discard all unsaved edits on this page?")) {
      location.reload();
    }
  });

  // Start in edit mode
  setEditMode(true);
})();
