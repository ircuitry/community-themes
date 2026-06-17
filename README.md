# ircuitry community themes

Shareable **`.irctheme`** appearances for [ircuitry](https://github.com/ircuitry/ircuitry), the visual
IRCv3 bot builder. Browse them on the website, preview one live, and keep it if you like it.

> Browse and install: **https://ircuitry.github.io/themes**

A theme is a complete look: the full colour palette plus a few feel knobs (glow, twinkle, roundness,
window opacity, frosted glass) and optional font choices. Themes carry no settings or secrets, so they
are safe to share.

## Use a theme

1. **One-click (in-app):** on the [website](https://ircuitry.github.io/themes), click **Install** on a
   theme. ircuitry opens, applies it as a live preview, and lets you **Keep** it or revert.
2. **Copy / paste:** copy a theme's JSON, then in ircuitry open **Appearance > Import / Export**, paste it,
   press **Preview**, then **Keep**.
3. **File:** download the `.irctheme` and drop it in `~/ircuitry/themes/`, or load it from Appearance.

Open **Appearance** any time from the titlebar menu (or build your own from scratch there).

## Contribute a theme

1. In ircuitry, open **Appearance**, tune the palette and feel to taste, then **Add to library** or
   **Copy JSON** / **Save file** from the Import / Export tab.
2. Add your `.irctheme` under [`themes/`](themes/) with a `name`, `description`, `author`, a `category`
   (`Cozy`, `Dark`, `Light`, `Seasonal`, `Nature`, `Accessibility`, `Retro`, `Vibrant`, `Minimal`) and `tags`.
3. Open a pull request. CI validates it; after merge, `index.json` is rebuilt and it appears on the website.

See [CONTRIBUTING.md](CONTRIBUTING.md) for the format.

## What is in here

- [`themes/`](themes/) - the theme files (`*.irctheme`).
- [`index.json`](index.json) - generated catalog the website reads. Do not edit by hand.
- [`tools/build_index.py`](tools/build_index.py) - validates every theme and rebuilds the index.

## License

[MIT](LICENSE). Authors retain credit via the optional `author` field in each theme.
