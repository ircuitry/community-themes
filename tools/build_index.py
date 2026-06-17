#!/usr/bin/env python3
"""Validate every .irctheme in themes/ and build index.json.

Usage:
  python3 tools/build_index.py            # validate + write index.json
  python3 tools/build_index.py --check    # validate only, fail if index.json is stale

An .irctheme is an exported ircuitry appearance: a JSON object with `name` and a `colors`
map of hex values, plus optional `description`, `author`, `category`, `tags`, `knobs` and
`fonts`. This mirrors the app's theme loader so a bad submission is caught in CI instead of
at install time.
"""
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TH_DIR = os.path.join(ROOT, "themes")
INDEX_PATH = os.path.join(ROOT, "index.json")

HEX = re.compile(r"^#?[0-9a-fA-F]{3}([0-9a-fA-F]{3})?$")

# the full palette the app understands; a complete theme sets all of these
CANONICAL = [
    "void", "backdrop", "panel", "panelHi", "panelLo", "hairline", "edge",
    "gridMinor", "gridMajor", "gridAxis",
    "cyan", "cyanBright", "cyanDim", "cyanDeep", "amber", "amberBright", "amberDim",
    "magenta", "violet", "lime", "berry", "sky", "teal", "blueberry",
    "ok", "warn", "alert", "idle",
    "text", "textDim", "textFaint", "textInk",
]
# colours a theme must define (the rest fall back to the cozy default in-app, but the repo
# wants complete, polished themes)
REQUIRED = {"void", "panel", "text", "cyan", "amber", "magenta", "violet", "lime"}
CATEGORIES = {"Cozy", "Dark", "Light", "Seasonal", "Nature", "Accessibility", "Retro", "Vibrant", "Minimal"}
PREVIEW_KEYS = ["void", "panel", "cyan", "amber", "magenta", "violet", "lime", "text"]


def fail(errors, f, msg):
    errors.append(f"{f}: {msg}")


def validate(f, m, errors):
    if not isinstance(m, dict):
        fail(errors, f, "top level must be a JSON object")
        return
    fmt = m.get("format")
    if fmt is not None and fmt != "ircuitry.theme.v1":
        fail(errors, f, f"unknown format '{fmt}' (expected 'ircuitry.theme.v1')")
    if not isinstance(m.get("name", ""), str) or not str(m.get("name", "")).strip():
        fail(errors, f, "missing non-empty 'name'")

    colors = m.get("colors")
    if not isinstance(colors, dict) or not colors:
        fail(errors, f, "'colors' must be a non-empty object of hex values")
        colors = {}
    for k, v in colors.items():
        if not isinstance(v, str) or not HEX.match(v):
            fail(errors, f, f"colour '{k}' is not a hex value (got {v!r})")
    missing = REQUIRED - set(colors.keys())
    if missing:
        fail(errors, f, "missing required colours: " + ", ".join(sorted(missing)))
    unknown = set(colors.keys()) - set(CANONICAL)
    if unknown:
        fail(errors, f, "unknown colour keys: " + ", ".join(sorted(unknown)))

    knobs = m.get("knobs", {})
    if knobs and not isinstance(knobs, dict):
        fail(errors, f, "'knobs' must be an object")
    elif isinstance(knobs, dict):
        for k in ("glow", "twinkle", "roundness", "opacity"):
            if k in knobs and not (isinstance(knobs[k], (int, float)) and 0 <= knobs[k] <= 3):
                fail(errors, f, f"knob '{k}' must be a number in 0..3")
        if "glass" in knobs and not isinstance(knobs["glass"], bool):
            fail(errors, f, "knob 'glass' must be true/false")

    tags = m.get("tags", [])
    if not isinstance(tags, list):
        fail(errors, f, "'tags' must be an array")


def preview(colors):
    out = []
    for k in PREVIEW_KEYS:
        if k in colors:
            out.append(colors[k])
    # pad from whatever exists so the gallery always has a strip
    for v in colors.values():
        if len(out) >= 8:
            break
        out.append(v)
    return out[:8]


def entry(f, m):
    cat = m.get("category", "")
    if cat not in CATEGORIES:
        cat = "Cozy"
    colors = m.get("colors", {})
    return {
        "name": m.get("name", f[:-9]),
        "description": m.get("description", ""),
        "author": m.get("author", "ircuitry"),
        "category": cat,
        "tags": m.get("tags", []),
        "dark": bool(m.get("dark", False)),
        "colorCount": len(colors),
        "preview": preview(colors),
        "file": f"themes/{f}",
        "theme": m,  # full .irctheme so the website can copy/install with a single fetch
    }


def main():
    check = "--check" in sys.argv
    errors = []
    seen = {}
    themes = []
    files = sorted(x for x in os.listdir(TH_DIR) if x.endswith(".irctheme")) if os.path.isdir(TH_DIR) else []
    for f in files:
        try:
            with open(os.path.join(TH_DIR, f), encoding="utf-8") as fh:
                m = json.load(fh)
        except Exception as ex:
            fail(errors, f, f"invalid JSON: {ex}")
            continue
        validate(f, m, errors)
        name = (m.get("name") or "").strip().lower()
        if name in seen:
            fail(errors, f, f"duplicate theme name '{m.get('name')}' (also in {seen[name]})")
        elif name:
            seen[name] = f
        themes.append(entry(f, m))

    if errors:
        print(f"VALIDATION FAILED ({len(errors)} problem(s)):", file=sys.stderr)
        for e in errors:
            print("  - " + e, file=sys.stderr)
        sys.exit(1)

    index = {"count": len(themes), "themes": themes}
    new = json.dumps(index, indent=2, ensure_ascii=False) + "\n"

    if check:
        old = open(INDEX_PATH, encoding="utf-8").read() if os.path.exists(INDEX_PATH) else ""
        if old != new:
            print("index.json is stale; run: python3 tools/build_index.py", file=sys.stderr)
            sys.exit(1)
        print(f"OK: {len(themes)} themes valid, index.json current")
        return

    with open(INDEX_PATH, "w", encoding="utf-8") as fh:
        fh.write(new)
    print(f"OK: {len(themes)} themes valid, wrote index.json")


if __name__ == "__main__":
    main()
