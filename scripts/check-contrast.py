
"""Assert WCAG AA contrast for the Columbina palette against the real wallpapers."""
import os, re, sys, statistics
from PIL import Image

ROOT = r"C:\Users\lenovo\Documents\deepseek-harness\default-workspace\plugins\columbina-theme"
CLIENT = os.path.join(ROOT, "client.js")
ASSETS = os.path.join(ROOT, "lib", "assets")
SRC_TEXT = open(CLIENT, encoding="utf-8").read()

def parse_color(text):
    text = text.strip()
    if text.startswith("var("):
        name = text[4:-1]
        if name.strip() in ("--columbina-canvas-light", "--columbina-canvas-dark"):
            pass
        defaults = {}
        for key, value in re.findall(r"(--columbina-[a-z-]+): ([^;]+);", SRC_TEXT):
            defaults.setdefault(key, value)
        text = defaults[name.strip()]
        if text == "transparent":
            return (0, 0, 0, 0)
    m = re.fullmatch(r"#([0-9a-fA-F]{6})([0-9a-fA-F]{2})?", text)
    if m:
        r, g, b = (int(m.group(1)[i:i+2], 16) for i in (0, 2, 4))
        a = int(m.group(2), 16) / 255 if m.group(2) else 1.0
        return (r, g, b, a)
    m = re.fullmatch(r"rgba?\(\s*([\d.]+)\s*,\s*([\d.]+)\s*,\s*([\d.]+)\s*(?:,\s*([\d.]+)\s*)?\)", text)
    if m:
        r, g, b = (float(m.group(i)) for i in (1, 2, 3))
        a = float(m.group(4)) if m.group(4) is not None else 1.0
        return (r, g, b, a)
    raise ValueError("unhandled color " + text)

def over(fg, bg):
    """Composite fg (with alpha) over opaque bg."""
    r = fg[0] * fg[3] + bg[0] * (1 - fg[3])
    g = fg[1] * fg[3] + bg[1] * (1 - fg[3])
    b = fg[2] * fg[3] + bg[2] * (1 - fg[3])
    return (r, g, b)

def lum(rgb):
    def ch(v):
        v /= 255
        return v / 12.92 if v <= 0.03928 else ((v + 0.055) / 1.055) ** 2.4
    return 0.2126 * ch(rgb[0]) + 0.7152 * ch(rgb[1]) + 0.0722 * ch(rgb[2])

def ratio(a, b):
    la, lb = lum(a), lum(b)
    hi, lo = max(la, lb), min(la, lb)
    return (hi + 0.05) / (lo + 0.05)

def sample_regions(path):
    im = Image.open(path).convert("RGB")
    w, h = im.size
    regions = {"left": (0.10, 0.48), "center": (0.50, 0.42), "right": (0.86, 0.44), "bottom": (0.50, 0.86)}
    out = {}
    for name, (fx, fy) in regions.items():
        x, y = int(w * fx), int(h * fy)
        patch = im.crop((max(0, x - 24), max(0, y - 24), min(w, x + 24), min(h, y + 24)))
        px = list(patch.getdata())
        med = tuple(round(statistics.median(c[i] for c in px)) for i in range(3))
        out[name] = med
    return out

src = open(CLIENT, encoding="utf-8").read()
palette = {}
for m in re.finditer(r"'(--dsw-[a-z0-9-]+)': \['([^']+)', '([^']+)'\]", src):
    palette[m.group(1)] = (m.group(2), m.group(3))
assert len(palette) > 40, len(palette)

bgs = {"light": sample_regions(os.path.join(ASSETS, "wallpaper-light.webp")),
       "dark": sample_regions(os.path.join(ASSETS, "wallpaper-dark.webp"))}

# token surfaces that carry text, and the text tokens checked on them
surfaces = ["--dsw-alias-bg-base", "--dsw-alias-settings-card-fill", "--dsw-alias-bg-layer-1",
            "--dsw-alias-card-fill", "--dsw-alias-hovercard-bg"]
texts = ["--dsw-alias-label-primary", "--dsw-alias-label-secondary", "--dsw-alias-label-tertiary",
         "--dsw-alias-link", "--dsw-alias-brand-primary"]
pairs = [(s, t) for s in surfaces for t in texts]
pairs += [("--dsw-alias-button-primary-fill", "--dsw-alias-label-primary-foreground"),
          ("--dsw-alias-toast-bg", "--dsw-alias-toast-label"),
          ("--dsw-alias-bg-base", "--dsw-alias-state-error-primary"),
          ("--dsw-alias-bg-base", "--dsw-alias-state-warn-primary"),
          ("--dsw-alias-bg-base", "--dsw-alias-state-success-primary")]
# market sticky values mirrored from client.js CSS
market = {"light": (parse_color("rgba(255, 252, 245, 0.88)"), parse_color("rgba(255, 252, 245, 0.97)")),
          "dark": (parse_color("rgba(12, 17, 29, 0.88)"), parse_color("rgba(12, 17, 29, 0.97)"))}

fail = 0
for mode, idx in (("light", 0), ("dark", 1)):
    print("\n== " + mode.upper() + " ==")
    for zone, bg in bgs[mode].items():
        rows = []
        shell = over(parse_color(palette["--dsw-alias-bg-base"][idx]), over(parse_color(palette["--dsw-alias-bg-base"][idx]), bg))
        for surf, text in pairs:
            surf_c = parse_color(palette[surf][idx])
            text_c = parse_color(palette[text][idx])
            base = shell if surf == "--dsw-alias-bg-base" else over(surf_c, shell)
            r = ratio(over(text_c, base), base)
            minimum = 3.0 if text.endswith('label-tertiary') else 4.5
            ok = r >= minimum
            if not ok:
                fail += 1
            rows.append((r, ok, surf.replace("--dsw-alias-", ""), text.replace("--dsw-alias-", "")))
        rows.sort()
        print(f"  zone {zone:6} bg={bg}  worst: " + ", ".join(f"{s}/{t}={r:.2f}{'' if ok else ' FAIL'}" for r, ok, s, t in rows[:3]))
    shell_left = over(parse_color(palette["--dsw-alias-bg-base"][idx]), over(parse_color(palette["--dsw-alias-bg-base"][idx]), bgs[mode]["left"]))
    # sidebar: specific-sidebar-fill over the shell, left edge where it lives
    side = over(parse_color(palette["--dsw-specific-sidebar-fill"][idx]), shell_left)
    for text in ("--dsw-alias-label-primary", "--dsw-alias-label-secondary", "--dsw-alias-label-tertiary"):
        r = ratio(over(parse_color(palette[text][idx]), side), side)
        if r < 4.5:
            fail += 1
            print(f"  sidebar left {text.split('-')[-1]} = {r:.2f} FAIL")
    # sticky surfaces over the zone they sit on
    for zone in ("center", "left"):
        bg = bgs[mode][zone]
        for label, surf in zip(("sticky", "stuck"), market[mode]):
            base = over(surf, bg)
            for text in ("--dsw-alias-label-primary", "--dsw-alias-label-secondary", "--dsw-alias-label-tertiary"):
                r = ratio(over(parse_color(palette[text][idx]), base), base)
                if r < 4.5:
                    fail += 1
                    print(f"  market {label} {zone} {text.split('-')[-1]} = {r:.2f} FAIL")

print("\nFAILURES:", fail)
sys.exit(1 if fail else 0)
