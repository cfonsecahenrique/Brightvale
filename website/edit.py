#!/usr/bin/env python3
"""
Emberdawn local website studio server
=====================================

Run from anywhere:
    python website/edit.py

Opens the player website in Edit Mode (http://127.0.0.1:8765/index.html?edit=1) where you can:
  - Drag any framed image to adjust its crop (object-position) and Shift+scroll / slider to zoom
  - Click any text on any page to edit it directly inline
  - Press Ctrl+S or click "Save & Rebuild" to write changes back to website/focus.json and
    website/content/*.py (preserving comments & formatting) and automatically rebuild the HTML.
"""
import argparse
import ast
import html
import http.server
import json
import pathlib
import re
import socketserver
import sys
import threading
import webbrowser

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent
FOCUS_FILE = HERE / "focus.json"

sys.path.insert(0, str(HERE))
import build  # noqa: E402

MODULE_FILES = {
    "bp": HERE / "build.py",
    "oa": HERE / "content" / "old_armis.py",
    "oc": HERE / "content" / "old_armis_cultures.py",
    "sc": HERE / "content" / "shattered_crown.py",
    "bv": HERE / "content" / "brightvale_data.py",
}

SAVE_LOCK = threading.Lock()


def parse_ref(ref):
    """Parse 'oa:FACTIONS[1][\\'groups\\'][0][3][2][1]' -> (module_key, var_name, steps)."""
    if ":" not in ref:
        raise ValueError(f"Invalid edit ref: {ref!r}")
    mod, expr = ref.split(":", 1)
    if mod not in MODULE_FILES:
        raise ValueError(f"Unknown module {mod!r} in {ref!r}")
    m = re.match(r"^([A-Za-z_][A-Za-z0-9_]*)(.*)$", expr)
    if not m:
        raise ValueError(f"Invalid path {expr!r}")
    var, rest = m.group(1), m.group(2)
    steps = []
    pos = 0
    while pos < len(rest):
        sm = re.match(r"\[(\d+|'[^']+'|\"[^\"]+\")\]", rest[pos:])
        if not sm:
            raise ValueError(f"Cannot parse step at {rest[pos:]!r} in {ref!r}")
        tok = sm.group(1)
        if tok.isdigit():
            steps.append(("idx", int(tok)))
        else:
            steps.append(("key", tok[1:-1]))
        pos += sm.end()
    return mod, var, steps


def locate_ast_string(tree, var, steps):
    """Walk AST from top-level assignment `var` through `steps` and return the string Constant node."""
    node = None
    for stmt in tree.body:
        if isinstance(stmt, ast.Assign):
            for t in stmt.targets:
                if isinstance(t, ast.Name) and t.id == var:
                    node = stmt.value
                    break
        if node is not None:
            break
    if node is None:
        raise KeyError(f"Variable {var!r} not found")
    for kind, key in steps:
        if kind == "idx":
            if not isinstance(node, (ast.List, ast.Tuple)):
                raise TypeError(f"Expected list/tuple at index {key}")
            node = node.elts[key]
        elif kind == "key":
            if not isinstance(node, ast.Dict):
                raise TypeError(f"Expected dict at key {key!r}")
            found = None
            for k_node, v_node in zip(node.keys, node.values):
                if isinstance(k_node, ast.Constant) and k_node.value == key:
                    found = v_node
                    break
            if found is None:
                raise KeyError(f"Dict key {key!r} not found")
            node = found
    if not (isinstance(node, ast.Constant) and isinstance(node.value, str)):
        raise TypeError(f"Target node for {var} is not a string literal")
    return node


def apply_text_edits(text_edits):
    """Apply {ref: new_value} directly to Python source files using exact AST byte spans."""
    by_mod = {}
    for ref, val in text_edits.items():
        mod, var, steps = parse_ref(ref)
        if mod == "bv" and var == "TIMELINE":
            val = html.unescape(val)
        by_mod.setdefault(mod, []).append((ref, var, steps, val))

    updated = 0
    for mod, items in by_mod.items():
        path = MODULE_FILES[mod]
        raw = path.read_bytes()
        tree = ast.parse(raw)
        line_starts = [0]
        for ln in raw.splitlines(keepends=True):
            line_starts.append(line_starts[-1] + len(ln))

        spans = []
        for ref, var, steps, val in items:
            node = locate_ast_string(tree, var, steps)
            start = line_starts[node.lineno - 1] + node.col_offset
            end = line_starts[node.end_lineno - 1] + node.end_col_offset
            # json.dumps produces a valid double-quoted UTF-8 Python string literal
            rep = json.dumps(val, ensure_ascii=False).encode("utf-8")
            spans.append((start, end, rep, ref))

        spans.sort(key=lambda x: x[0], reverse=True)
        out = bytearray(raw)
        last_start = len(raw) + 1
        for start, end, rep, ref in spans:
            if end > last_start:
                raise ValueError(f"Overlapping edit spans near {ref}")
            out[start:end] = rep
            last_start = start
            updated += 1

        new_bytes = bytes(out)
        # Safety check: verify resulting file is valid Python before writing
        ast.parse(new_bytes)
        path.write_bytes(new_bytes)
    return updated


def apply_focus_edits(focus_edits):
    """Merge {crop_id: {'pos': 'X% Y%', 'zoom': 1.0} | None} into website/focus.json."""
    cur = {}
    if FOCUS_FILE.exists():
        try:
            cur = json.loads(FOCUS_FILE.read_text(encoding="utf-8"))
        except Exception:
            cur = {}
    updated = 0
    for cid, val in focus_edits.items():
        if val is None:
            if cid in cur:
                del cur[cid]
            updated += 1
        elif isinstance(val, dict):
            entry = {}
            if val.get("pos"):
                entry["pos"] = str(val["pos"])
            z = val.get("zoom", 1)
            if z is not None and abs(float(z) - 1.0) > 0.005:
                entry["zoom"] = round(float(z), 2)
            cur[cid] = entry
            updated += 1
    FOCUS_FILE.write_text(json.dumps(dict(sorted(cur.items())), indent=2) + "\n", encoding="utf-8")
    return updated


class StudioHandler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(ROOT), **kwargs)

    def end_headers(self):
        self.send_header("Cache-Control", "no-store")
        super().end_headers()

    def _send_json(self, code, obj):
        body = json.dumps(obj).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        if self.path.split("?", 1)[0] == "/api/ping":
            self._send_json(200, {"ok": True})
            return
        if self.path == "/":
            self.send_response(302)
            self.send_header("Location", "/index.html?edit=1")
            self.end_headers()
            return
        super().do_GET()

    def do_POST(self):
        if self.path.split("?", 1)[0] != "/api/save":
            self._send_json(404, {"ok": False, "error": "Not found"})
            return
        try:
            length = int(self.headers.get("Content-Length", "0"))
            payload = json.loads(self.rfile.read(length).decode("utf-8"))
            focus_edits = payload.get("focus") or {}
            text_edits = payload.get("texts") or {}
            with SAVE_LOCK:
                f_n = apply_focus_edits(focus_edits) if focus_edits else 0
                t_n = apply_text_edits(text_edits) if text_edits else 0
                # Reload build module if WORLD_CARDS in build.py was edited
                if any(ref.startswith("bp:") for ref in text_edits):
                    import importlib
                    importlib.reload(build)
                build.main()
            self._send_json(200, {"ok": True, "focus_updated": f_n, "text_updated": t_n})
        except Exception as e:
            self._send_json(400, {"ok": False, "error": str(e)})

    def log_message(self, fmt, *args):
        if args and str(args[0]).startswith("POST"):
            super().log_message(fmt, *args)


class ReusableTCPServer(socketserver.TCPServer):
    allow_reuse_address = True


def main():
    ap = argparse.ArgumentParser(description="Emberdawn local visual crop & inline text editor")
    ap.add_argument("--port", type=int, default=8765)
    ap.add_argument("--no-open", action="store_true", help="Do not auto-open browser")
    args = ap.parse_args()

    url = f"http://127.0.0.1:{args.port}/index.html?edit=1"
    with ReusableTCPServer(("127.0.0.1", args.port), StudioHandler) as httpd:
        print(f"Emberdawn Studio running at {url}")
        print("Drag any image to reframe · Click any text to edit · Ctrl+S to save & rebuild")
        print("Press Ctrl+C to stop.")
        if not args.no_open:
            threading.Timer(0.4, lambda: webbrowser.open(url)).start()
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\nStopped.")


if __name__ == "__main__":
    main()
