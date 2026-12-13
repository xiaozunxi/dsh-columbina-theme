
import os, glob, math, random
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance

ROOT = r"C:\Users\lenovo\Documents\deepseek-harness\default-workspace\plugins\columbina-theme"
SRC = os.path.join(ROOT, "art-src")
OUT = os.path.join(ROOT, "lib", "assets")
W, H = 1600, 900

def vgrad(w, h, stops):
    g = Image.new("RGBA", (1, h)); px = g.load()
    for y in range(h):
        t = y / max(1, h - 1)
        for i in range(len(stops) - 1):
            p0, c0 = stops[i]; p1, c1 = stops[i + 1]
            if p0 <= t <= p1:
                k = (t - p0) / max(1e-6, p1 - p0)
                px[0, y] = tuple(round(c0[j] + (c1[j] - c0[j]) * k) for j in range(4))
                break
    return g.resize((w, h))

def hgrad(w, h, stops):
    g = Image.new("RGBA", (w, 1)); px = g.load()
    for x in range(w):
        t = x / max(1, w - 1)
        for i in range(len(stops) - 1):
            p0, c0 = stops[i]; p1, c1 = stops[i + 1]
            if p0 <= t <= p1:
                k = (t - p0) / max(1e-6, p1 - p0)
                px[x, 0] = tuple(round(c0[j] + (c1[j] - c0[j]) * k) for j in range(4))
                break
    return g.resize((w, h))

def erase_watermark(im):
    im = im.convert("RGB")
    x0, y0, x1, y1 = 1620, 10, im.width, 120
    px = im.load()
    for y in range(y0, y1):
        cols = [px[x, y] for x in range(1540, 1620)]
        r = sum(c[0] for c in cols)//len(cols)
        g = sum(c[1] for c in cols)//len(cols)
        b = sum(c[2] for c in cols)//len(cols)
        for x in range(x0, x1):
            k = (x - x0) / (x1 - x0)
            px[x, y] = (int(r*(1-.12*k)), int(g*(1-.12*k)), int(b*(1-.12*k)))
    patch = im.crop((x0, y0, x1, y1)).filter(ImageFilter.GaussianBlur(6))
    im.paste(patch, (x0, y0))
    return im

# ---------- dark: real PV motion, graded like the static wallpaper ----------
dark_frames = sorted(glob.glob(os.path.join(SRC, "anim-dark", "*.png")))
dark = []
for f in dark_frames:
    im = erase_watermark(Image.open(f))
    im = im.resize((W, H), Image.LANCZOS)
    im = ImageEnhance.Brightness(im).enhance(0.95)
    im = ImageEnhance.Color(im).enhance(1.04)
    ov = Image.new("RGBA", (W, H), (0,0,0,0))
    ov.alpha_composite(vgrad(W, H, [(0.0,(7,10,20,70)),(0.5,(9,13,24,20)),(1.0,(5,7,14,90))]))
    ov.alpha_composite(hgrad(W, H, [(0.0,(8,11,22,80)),(0.5,(8,11,22,8)),(1.0,(10,14,26,60))]))
    dark.append(Image.alpha_composite(im.convert("RGBA"), ov).convert("RGB"))
seq_dark = dark + dark[-2:0:-1]
seq_dark[0].save(os.path.join(OUT, "wallpaper-dark-anim.webp"), "WEBP", save_all=True,
                 append_images=seq_dark[1:], duration=83, loop=0, quality=72, method=6)
print("dark anim", len(seq_dark), "frames", round(os.path.getsize(os.path.join(OUT,"wallpaper-dark-anim.webp"))/1024), "KB")

# ---------- light: animate the existing still (slow push + drifting petals) ----------
base = Image.open(os.path.join(OUT, "wallpaper-light.webp")).convert("RGB")
random.seed(7)
motes = []
for i in range(26):
    motes.append({
        "x": random.uniform(0, 1), "y": random.uniform(0, 1),
        "r": random.uniform(1.2, 4.2), "speed": random.uniform(0.004, 0.012),
        "sway": random.uniform(0.01, 0.04), "phase": random.uniform(0, math.tau),
        "alpha": random.randint(24, 70),
    })
N = 72
light = []
for i in range(N):
    t = i / (N - 1)
    z = 1.0 + 0.05 * math.sin(t * math.pi / 2)
    cw, ch = int(base.width / z), int(base.height / z)
    cx, cy = (base.width - cw)//2, (base.height - ch)//2
    frame = base.crop((cx, cy, cx+cw, cy+ch)).resize((W, H), Image.LANCZOS)
    ov = Image.new("RGBA", (W, H), (0,0,0,0))
    d = ImageDraw.Draw(ov)
    for m in motes:
        yy = (m["y"] - m["speed"] * i) % 1.0
        xx = (m["x"] + m["sway"] * math.sin(t * math.tau + m["phase"])) % 1.0
        x, y, r = xx * W, yy * H, m["r"]
        d.ellipse((x-r, y-r, x+r, y+r), fill=(255, 252, 244, m["alpha"]))
    ov = ov.filter(ImageFilter.GaussianBlur(0.8))
    light.append(Image.alpha_composite(frame.convert("RGBA"), ov).convert("RGB"))
seq_light = light + light[-2:0:-1]
seq_light[0].save(os.path.join(OUT, "wallpaper-light-anim.webp"), "WEBP", save_all=True,
                  append_images=seq_light[1:], duration=83, loop=0, quality=72, method=6)
print("light anim", len(seq_light), "frames", round(os.path.getsize(os.path.join(OUT,"wallpaper-light-anim.webp"))/1024), "KB")
