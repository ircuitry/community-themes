# Contributing a theme

Thanks for sharing a look! A theme is a single **`.irctheme`** file: a JSON object describing the
full palette and a few feel knobs. The easiest way to make one is right inside ircuitry
(**Appearance > Customize**), then **Copy JSON** or **Save file** from the Import / Export tab.

## Format (`ircuitry.theme.v1`)

```json
{
  "format": "ircuitry.theme.v1",
  "name": "Midnight Berry",
  "description": "A cozy dark theme with berry accents.",
  "author": "your-name",
  "category": "Dark",
  "tags": ["dark", "purple"],
  "dark": true,
  "colors": {
    "void": "#241F2E", "backdrop": "#2A2438", "panel": "#322B43", "panelHi": "#3B3350",
    "panelLo": "#272034", "hairline": "#473C5C", "edge": "#5A4C76",
    "gridMinor": "#322B43", "gridMajor": "#3B3350", "gridAxis": "#473C5C",
    "cyan": "#7FD6E4", "cyanBright": "#A6E6F0", "cyanDim": "#5C9FB0", "cyanDeep": "#2F4450",
    "amber": "#F2B86A", "amberBright": "#F9D29A", "amberDim": "#C49250",
    "magenta": "#F08AB0", "violet": "#B79EE8", "lime": "#9BD36A", "berry": "#C88ED6",
    "sky": "#7FB4E6", "teal": "#5FC8B6", "blueberry": "#8A96E0",
    "ok": "#8FD36A", "warn": "#F2C46A", "alert": "#F0807E", "idle": "#8C82A0",
    "text": "#EDE6FA", "textDim": "#B9ADD3", "textFaint": "#8C82A0", "textInk": "#241F2E"
  },
  "knobs": { "glow": 1.2, "twinkle": 1.0, "roundness": 1.0, "opacity": 0.96, "glass": false },
  "fonts": { "ui": "default", "display": "default" }
}
```

## Rules CI checks

- `name` is present and unique (case-insensitive).
- `colors` is an object of hex strings (`#RRGGBB` or `#RGB`). Every key must be one of the canonical
  palette keys above, and at least `void, panel, text, cyan, amber, magenta, violet, lime` must be set.
  Anything you leave out falls back to the cozy default in-app, but complete themes are preferred.
- `category` is one of `Cozy, Dark, Light, Seasonal, Nature, Accessibility, Retro, Vibrant, Minimal`.
- `knobs` (optional): `glow`, `twinkle`, `roundness`, `opacity` are numbers in `0..3`; `glass` is a boolean.
- `fonts` (optional): `ui` and `display` are `"default"`, `"rounded"`, `"mono"`, or a font file path
  (paths are personal to your machine; prefer the named choices when sharing).

## Submit

1. Drop your file in [`themes/`](themes/) (one theme per file, named like `midnight-berry.irctheme`).
2. Run `python3 tools/build_index.py` locally if you can (it validates and rebuilds `index.json`).
3. Open a pull request. After merge, the index is rebuilt and your theme shows up on the website.

Accessibility themes are very welcome - high-contrast and colour-blind-friendly palettes especially.
