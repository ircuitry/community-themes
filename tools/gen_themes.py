#!/usr/bin/env python3
"""Generate 25 cozy, harmonious .irctheme files for the ircuitry community-themes repo.

Each theme is described by a small SEED set (name, description, category, tags, dark,
and ~13 seed colours). The remaining 19 palette keys are DERIVED from the seeds with
simple colour-mixing helpers so every theme is complete and internally consistent.

Run:  python3 tools/gen_themes.py
Then: python3 tools/build_index.py   # validates + writes index.json
"""
import json
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TH_DIR = os.path.join(ROOT, "themes")

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)


def hx(s):
    s = s.lstrip("#")
    return (int(s[0:2], 16), int(s[2:4], 16), int(s[4:6], 16))


def to_hex(rgb):
    r, g, b = (max(0, min(255, int(round(c)))) for c in rgb)
    return f"#{r:02X}{g:02X}{b:02X}"


def mix(a, b, t):
    """Mix colour a toward colour b by fraction t (0..1). a/b are hex or rgb tuples."""
    if isinstance(a, str):
        a = hx(a)
    if isinstance(b, str):
        b = hx(b)
    return (a[0] + (b[0] - a[0]) * t,
            a[1] + (b[1] - a[1]) * t,
            a[2] + (b[2] - a[2]) * t)


def lum(c):
    if isinstance(c, str):
        c = hx(c)
    return (0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]) / 255.0


def derive(seed):
    """Turn a seed dict into a full 32-key colours map."""
    void = seed["void"]
    panel = seed["panel"]
    text = seed["text"]
    cyan = seed["cyan"]
    amber = seed["amber"]

    light = lum(panel) >= 0.5

    backdrop = seed.get("backdrop") or to_hex(mix(void, cyan, 0.05))

    if light:
        panelHi = to_hex(mix(panel, WHITE, 0.55))
        panelLo = to_hex(mix(panel, BLACK, 0.06))
    else:
        panelHi = to_hex(mix(panel, WHITE, 0.10))
        panelLo = to_hex(mix(panel, BLACK, 0.16))

    hairline = to_hex(mix(panel, text, 0.12))
    edge = to_hex(mix(panel, text, 0.30))

    gridMinor = to_hex(mix(backdrop, text, 0.06))
    gridMajor = to_hex(mix(backdrop, text, 0.12))
    gridAxis = to_hex(mix(backdrop, text, 0.18))

    cyanBright = seed.get("cyanBright") or to_hex(mix(cyan, WHITE, 0.25))
    cyanDim = seed.get("cyanDim") or to_hex(mix(cyan, BLACK, 0.22))
    cyanDeep = seed.get("cyanDeep") or (
        to_hex(mix(panel, cyan, 0.22)) if light else to_hex(mix(panel, cyan, 0.30)))

    amberBright = to_hex(mix(amber, WHITE, 0.25))
    amberDim = to_hex(mix(amber, BLACK, 0.22))

    idle = seed.get("idle") or to_hex(mix(text, panel, 0.55))

    textDim = to_hex(mix(text, panel, 0.34))
    textFaint = to_hex(mix(text, panel, 0.56))
    textInk = seed.get("textInk") or to_hex(mix(WHITE, cyan, 0.05))

    return {
        "void": void,
        "backdrop": backdrop,
        "panel": panel,
        "panelHi": panelHi,
        "panelLo": panelLo,
        "hairline": hairline,
        "edge": edge,
        "gridMinor": gridMinor,
        "gridMajor": gridMajor,
        "gridAxis": gridAxis,
        "cyan": cyan,
        "cyanBright": cyanBright,
        "cyanDim": cyanDim,
        "cyanDeep": cyanDeep,
        "amber": amber,
        "amberBright": amberBright,
        "amberDim": amberDim,
        "magenta": seed["magenta"],
        "violet": seed["violet"],
        "lime": seed["lime"],
        "berry": seed["berry"],
        "sky": seed["sky"],
        "teal": seed["teal"],
        "blueberry": seed["blueberry"],
        "ok": seed["ok"],
        "warn": seed["warn"],
        "alert": seed["alert"],
        "idle": idle,
        "text": text,
        "textDim": textDim,
        "textFaint": textFaint,
        "textInk": textInk,
    }


def kebab(name):
    s = name.lower().replace("'", "").replace("&", "and")
    s = re.sub(r"[^a-z0-9]+", "-", s).strip("-")
    return s


# ----------------------------------------------------------------------------
# 25 seeds. Accents kept distinguishable:
#   magenta=Data, violet=Logic, lime=Action, berry=AI, sky=Storage,
#   teal=IRCv3, blueberry=Code. ok/warn/alert/idle are status colours.
# ----------------------------------------------------------------------------
SEEDS = [
    # ---------- COZY / LIGHT : seasonal ----------
    dict(name="Spring Blossom", category="Seasonal",
         description="Soft petals and fresh green, like a first warm day in the orchard.",
         tags=["spring", "pastel", "pink"], dark=False,
         void="#FBEFF2", panel="#FFF7F9", text="#5A4250",
         cyan="#6FC6CE", amber="#F4B061", magenta="#F08CA6", violet="#B79BE0",
         lime="#9CCF66", berry="#D293D8", sky="#7FB6E2", teal="#52C4AE", blueberry="#8190D6",
         ok="#86C95E", warn="#F2B84E", alert="#EE7E74"),

    dict(name="Summer Meadow", category="Seasonal",
         description="Sun-warmed grass and wildflowers humming with bees.",
         tags=["summer", "green", "warm"], dark=False,
         void="#F3F2DC", panel="#FBFAEC", text="#4E5436",
         cyan="#58C0C0", amber="#F4BC54", magenta="#EE8F94", violet="#AE9FE0",
         lime="#92C84E", berry="#C98ED4", sky="#76B2DE", teal="#4FBFA8", blueberry="#7C8CD2",
         ok="#84C44E", warn="#F2C04E", alert="#EC7E6E"),

    dict(name="Autumn Harvest", category="Seasonal",
         description="Crisp leaves, pumpkins, and a mug of warm cider.",
         tags=["autumn", "orange", "warm"], dark=False,
         void="#F6EAD6", panel="#FCF3E2", text="#5C402C",
         cyan="#62B6B0", amber="#EE9B45", magenta="#E88871", violet="#BE96CC",
         lime="#AFB84E", berry="#CE8AB0", sky="#7BAAD0", teal="#5BB69A", blueberry="#9088C4",
         ok="#9CBC4E", warn="#EFA948", alert="#E67154"),

    dict(name="Winter Frost", category="Seasonal",
         description="Quiet snow, pale skies, and frost on the windowpane.",
         tags=["winter", "blue", "cool"], dark=False,
         void="#EBF1F6", panel="#F7FAFD", text="#3E4C5E",
         cyan="#5EB4D2", amber="#E6B36A", magenta="#E891AC", violet="#A6A4E0",
         lime="#86C49C", berry="#C29AD8", sky="#74AEE2", teal="#56C0C2", blueberry="#7E92DA",
         ok="#7BC2A4", warn="#E6BC66", alert="#E68490"),

    # ---------- COZY / LIGHT : fruit & treats ----------
    dict(name="Strawberry Milk", category="Cozy",
         description="Sweet pink cream swirled into cool milk.",
         tags=["pink", "sweet", "pastel"], dark=False,
         void="#FCEEF1", panel="#FFF8FA", text="#6A4450",
         cyan="#74C8CE", amber="#F6B872", magenta="#F18AA4", violet="#C29CE0",
         lime="#9FCE76", berry="#DE92C8", sky="#86B8E0", teal="#5CC6B2", blueberry="#8E92D8",
         ok="#8AC966", warn="#F4BC60", alert="#EE8088"),

    dict(name="Blueberry Muffin", category="Cozy",
         description="Warm crumb, golden butter, and bursts of blueberry.",
         tags=["blue", "purple", "sweet"], dark=False,
         void="#EEF0F8", panel="#F8F9FE", text="#42415E",
         cyan="#5EB6D8", amber="#EEB85E", magenta="#E68CB2", violet="#9A92E2",
         lime="#90C66A", berry="#B68ADC", sky="#7298E2", teal="#54BCC0", blueberry="#6E7CDC",
         ok="#84C25E", warn="#EEBE5C", alert="#EC8088"),

    dict(name="Peachy Keen", category="Cozy",
         description="Ripe peaches and cream on a lazy afternoon.",
         tags=["peach", "orange", "soft"], dark=False,
         void="#FBEEE2", panel="#FFF7EF", text="#62473A",
         cyan="#6CC2C0", amber="#F4A659", magenta="#F09084", violet="#C29AD2",
         lime="#A8CA64", berry="#D690B8", sky="#80B4DC", teal="#58C2AC", blueberry="#8C8CD0",
         ok="#92C45A", warn="#F2B056", alert="#EE7C66"),

    dict(name="Matcha Latte", category="Cozy",
         description="Stone-ground green tea whisked into steamed milk.",
         tags=["green", "tea", "calm"], dark=False,
         void="#EFF1E2", panel="#F8FAEE", text="#4A5440",
         cyan="#5CBFB2", amber="#E6B868", magenta="#E093A0", violet="#AEA0DA",
         lime="#8DC256", berry="#C496CE", sky="#7CB2D0", teal="#4FBEA0", blueberry="#8090CC",
         ok="#82BE50", warn="#E6BC60", alert="#E68678"),

    dict(name="Grape Soda", category="Vibrant",
         description="Fizzy purple bubbles with a sugary pop.",
         tags=["purple", "fizzy", "sweet"], dark=False,
         void="#F2EDFA", panel="#FBF7FF", text="#4E3A60",
         cyan="#6CBED8", amber="#EEB060", magenta="#E884BC", violet="#9B7CE0",
         lime="#9AC85E", berry="#C078DC", sky="#7C9CE2", teal="#54C0B8", blueberry="#7A78DC",
         ok="#88C45A", warn="#EEB85A", alert="#EC7C9C"),

    dict(name="Lemonade Stand", category="Light",
         description="Cold lemonade, sunshine, and a paper straw.",
         tags=["yellow", "bright", "fresh"], dark=False,
         void="#FBF6DE", panel="#FFFCEC", text="#5C5230",
         cyan="#5CC2C8", amber="#F2C24A", magenta="#EE92A0", violet="#B0A0E0",
         lime="#A6CE52", berry="#CC92D2", sky="#78B2E0", teal="#52C6B6", blueberry="#828ED4",
         ok="#9AC84E", warn="#F2C84A", alert="#EE8472"),

    # ---------- COZY / LIGHT : nature ----------
    dict(name="Forest Glade", category="Nature",
         description="Dappled light through ferns in a hidden clearing.",
         tags=["green", "forest", "calm"], dark=False,
         void="#E9F0DE", panel="#F5FAEC", text="#3E4E38",
         cyan="#56BCA8", amber="#E2B062", magenta="#DC8E8A", violet="#A89ED4",
         lime="#7EBE4E", berry="#BC8EC8", sky="#72AECC", teal="#46B894", blueberry="#7A8CC8",
         ok="#7CBC48", warn="#E4B65C", alert="#E07E6C"),

    dict(name="Coral Reef", category="Nature",
         description="Warm shallows where coral and clownfish drift.",
         tags=["coral", "teal", "ocean"], dark=False,
         void="#EAF4F2", panel="#F6FCFA", text="#3E5252",
         cyan="#48C2C8", amber="#F2A85E", magenta="#F2849A", violet="#AE9EDC",
         lime="#86C86E", berry="#D08CCC", sky="#70B8DE", teal="#3EC4B6", blueberry="#7A92D8",
         ok="#80C660", warn="#F2B45A", alert="#F07E80"),

    dict(name="Lavender Field", category="Nature",
         description="Rows of purple blooms swaying under a soft sky.",
         tags=["lavender", "purple", "calm"], dark=False,
         void="#F1EEF8", panel="#FAF8FE", text="#4C4660",
         cyan="#68BECE", amber="#E8B466", magenta="#E490B0", violet="#9E8EDE",
         lime="#92C268", berry="#BE8ED8", sky="#7C9EDE", teal="#54BEB2", blueberry="#7E84D8",
         ok="#86C25C", warn="#E8BA60", alert="#E8829A"),

    dict(name="Sakura Drift", category="Nature",
         description="Cherry petals falling on a calm spring breeze.",
         tags=["sakura", "pink", "soft"], dark=False,
         void="#FBEFF4", panel="#FFF8FB", text="#5E4654",
         cyan="#70C6CC", amber="#F2B470", magenta="#F08CB2", violet="#C29AE0",
         lime="#9ACC72", berry="#DC92CC", sky="#84B6E0", teal="#5AC4B6", blueberry="#8C90D6",
         ok="#88C862", warn="#F2BA62", alert="#EE849A"),

    dict(name="Sage Garden", category="Nature",
         description="Silvery herbs and terracotta pots in the kitchen window.",
         tags=["sage", "green", "muted"], dark=False,
         void="#EEF1E8", panel="#F8FAF2", text="#4A5246",
         cyan="#5EBAB0", amber="#DEB070", magenta="#D69496", violet="#A89ECE",
         lime="#8CBC68", berry="#BC92C2", sky="#7AAAC8", teal="#4EB8A2", blueberry="#8090C4",
         ok="#84BA5C", warn="#DEB468", alert="#DC8878"),

    # ---------- COZY / WARM ----------
    dict(name="Cinnamon Roll", category="Cozy",
         description="Spiced swirls and gooey glaze fresh from the oven.",
         tags=["brown", "warm", "sweet"], dark=False,
         void="#F4E7D6", panel="#FBF1E2", text="#5E3F2C",
         cyan="#62B4AE", amber="#E89A48", magenta="#E2887A", violet="#BE96CA",
         lime="#A8B650", berry="#CE8AAE", sky="#80A8CE", teal="#58B498", blueberry="#9088C2",
         ok="#98BA4E", warn="#EAA64C", alert="#E4745C"),

    dict(name="Cafe au Lait", category="Cozy",
         description="Smooth coffee and warm milk in a favourite mug.",
         tags=["coffee", "cream", "warm"], dark=False,
         void="#F2E9DC", panel="#FAF3E8", text="#52402F",
         cyan="#5EB2AE", amber="#DCA458", magenta="#DA8C80", violet="#B89CCC",
         lime="#A2B85C", berry="#C68EB2", sky="#7CAACC", teal="#54B49C", blueberry="#8A8CC6",
         ok="#92BA56", warn="#DEAC54", alert="#DE7A66"),

    # ---------- DARK : cozy, low-glare ----------
    dict(name="Midnight Berry", category="Dark",
         description="A cozy dark theme with warm berry accents in the quiet hours.",
         tags=["dark", "purple", "berry"], dark=True,
         void="#231E2E", panel="#322B43", text="#EDE6FA",
         cyan="#7FD6E4", amber="#F2B86A", magenta="#F08AB0", violet="#B79EE8",
         lime="#9BD36A", berry="#C88ED6", sky="#7FB4E6", teal="#5FC8B6", blueberry="#8A96E0",
         ok="#8FD36A", warn="#F2C46A", alert="#F0807E",
         textInk="#231E2E"),

    dict(name="Deep Sea", category="Dark",
         description="Bioluminescent calm far beneath the cold currents.",
         tags=["dark", "blue", "ocean"], dark=True,
         void="#152230", panel="#1E2F40", text="#DCEAF4",
         cyan="#5FCAD8", amber="#EEB868", magenta="#EC86A6", violet="#9E9EE6",
         lime="#7FCE9C", berry="#B68ED8", sky="#6FAEE6", teal="#4FC8C0", blueberry="#7E92E2",
         ok="#7FCE9C", warn="#EEC06A", alert="#F0867E",
         textInk="#152230"),

    dict(name="Cocoa Noir", category="Dark",
         description="Dark chocolate and candlelight on a slow evening.",
         tags=["dark", "brown", "warm"], dark=True,
         void="#241C18", panel="#332823", text="#F0E6DA",
         cyan="#6FC8BC", amber="#F2B260", magenta="#EE9080", violet="#C09AD4",
         lime="#AECA62", berry="#CC90B6", sky="#80AECE", teal="#5EC2A4", blueberry="#9492CE",
         ok="#A6CE60", warn="#F2BC60", alert="#EE8068",
         textInk="#241C18"),

    dict(name="Twilight Plum", category="Dark",
         description="Dusk settling violet over the rooftops.",
         tags=["dark", "plum", "violet"], dark=True,
         void="#231A2C", panel="#31263E", text="#ECE2F4",
         cyan="#74CCDC", amber="#EEB46C", magenta="#EE88B0", violet="#A88EE6",
         lime="#94CE74", berry="#C284DC", sky="#7CA6E6", teal="#56C6BE", blueberry="#8488E2",
         ok="#90CE70", warn="#EEBE68", alert="#EE82A0",
         textInk="#231A2C"),

    dict(name="Starlit Pine", category="Dark",
         description="A still forest under a sky full of quiet stars.",
         tags=["dark", "green", "forest"], dark=True,
         void="#16221C", panel="#1F2F27", text="#DEEAE0",
         cyan="#5FCAB8", amber="#EAB866", magenta="#E690A0", violet="#A29CE0",
         lime="#86CE66", berry="#B890CE", sky="#74AEDC", teal="#4FC8AE", blueberry="#8092D8",
         ok="#86CE66", warn="#EABE66", alert="#EE8878",
         textInk="#16221C"),

    # ---------- ACCESSIBILITY ----------
    dict(name="High Contrast Light", category="Accessibility",
         description="Near-black text on white with vivid, clearly separated accents.",
         tags=["accessibility", "contrast", "light"], dark=False,
         void="#FFFFFF", panel="#FFFFFF", text="#0A0A0A",
         backdrop="#F2F2F2",
         cyan="#0070C0", amber="#C06000", magenta="#C81E78", violet="#7028C8",
         lime="#1E8C28", berry="#A020A0", sky="#1060B8", teal="#0A8C82", blueberry="#283CC0",
         ok="#1E8C28", warn="#B06000", alert="#C81818",
         idle="#5A5A5A", textInk="#FFFFFF",
         knobs=dict(glow=0.6, twinkle=0.5, roundness=0.8, opacity=1.0, glass=False)),

    dict(name="High Contrast Dark", category="Accessibility",
         description="Near-white text on near-black with bright, distinct accents.",
         tags=["accessibility", "contrast", "dark"], dark=True,
         void="#000000", panel="#0E0E0E", text="#FAFAFA",
         backdrop="#0A0A0A",
         cyan="#3CC8F0", amber="#F0A030", magenta="#FF5CA8", violet="#B07CFF",
         lime="#46DC5A", berry="#E060E0", sky="#50A8FF", teal="#28D6C0", blueberry="#6E82FF",
         ok="#46DC5A", warn="#F0B030", alert="#FF5A50",
         idle="#9A9A9A", textInk="#000000",
         knobs=dict(glow=0.6, twinkle=0.5, roundness=0.8, opacity=1.0, glass=False)),

    dict(name="Colorblind Friendly", category="Accessibility",
         description="A deuteranopia-safe palette leaning on blue, orange, purple, and teal.",
         tags=["accessibility", "colorblind", "deuteranopia"], dark=False,
         void="#F6F5F0", panel="#FCFBF7", text="#26303A",
         backdrop="#EEEEE8",
         # avoid red-green reliance: lime is teal-leaning, alert is orange-red,
         # accents chosen to stay distinct under deuteranopia
         cyan="#0E6FB8", amber="#E08214", magenta="#9A4FB0", violet="#6A4FC0",
         lime="#1F9E8C", berry="#7048A8", sky="#3C8FD6", teal="#138A86", blueberry="#2A4CC0",
         ok="#1F9E8C", warn="#E08214", alert="#D4502A",
         idle="#7A8088", textInk="#FCFBF7",
         knobs=dict(glow=0.8, twinkle=0.7, roundness=1.0, opacity=1.0, glass=False)),
]

# A couple of cozy themes get a frosted-glass feel.
GLASS_THEMES = {"Winter Frost", "Lavender Field"}


def build():
    assert len(SEEDS) == 25, f"expected 25 seeds, got {len(SEEDS)}"
    names = [s["name"] for s in SEEDS]
    assert len(set(names)) == 25, "theme names must be unique"

    os.makedirs(TH_DIR, exist_ok=True)
    for seed in SEEDS:
        colors = derive(seed)

        knobs = seed.get("knobs")
        if knobs is None:
            if seed["name"] in GLASS_THEMES:
                knobs = dict(glow=1.0, twinkle=1.0, roundness=1.0, opacity=0.95, glass=True)
            else:
                knobs = dict(glow=1.0, twinkle=1.0, roundness=1.0, opacity=1.0, glass=False)

        theme = {
            "format": "ircuitry.theme.v1",
            "name": seed["name"],
            "description": seed["description"],
            "author": "ircuitry",
            "category": seed["category"],
            "tags": seed["tags"],
            "dark": bool(seed["dark"]),
            "colors": colors,
            "knobs": knobs,
            "fonts": {"ui": "default", "display": "default"},
        }

        path = os.path.join(TH_DIR, kebab(seed["name"]) + ".irctheme")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(json.dumps(theme, indent=2, ensure_ascii=False) + "\n")
        print(f"wrote {os.path.relpath(path, ROOT)}")

    print(f"\n{len(SEEDS)} themes written to {os.path.relpath(TH_DIR, ROOT)}/")


if __name__ == "__main__":
    build()
