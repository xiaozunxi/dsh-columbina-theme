
import os
import urllib.request
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageFont

ROOT = r"C:\Users\lenovo\Documents\deepseek-harness\default-workspace\plugins\columbina-theme"
SRC  = os.path.join(ROOT, "art-src")
OUT  = os.path.join(ROOT, "lib", "assets")
SOURCES = {
    "c05_bdstatic": "https://pic.rmb.bdstatic.com/bjh/news/87696a13cde4caf999237285cce6d4d2.jpeg",
    "c01_pv_cunyu": "https://i0.hdslb.com/bfs/archive/773ecab3d41985ad62a22972fa77f185ded6260b.jpg",
    "c02_pv_yuezhishaonv": "https://i1.hdslb.com/bfs/archive/ca7f32131f93167b6667f87055efeb432b1cd725.jpg",
    "c07_wallpaper": "https://i0.hdslb.com/bfs/archive/0ce9576c8c62bbc1857d811bee64bcb3a2f8c3ef.jpg",
}

def source(name):
    """Return the local copy of a pinned source image, downloading it once."""
    path = os.path.join(SRC, name + ".jpg")
    if not os.path.exists(path):
        os.makedirs(SRC, exist_ok=True)
        req = urllib.request.Request(SOURCES[name], headers={"User-Agent": "Mozilla/5.0", "Referer": "https://www.bilibili.com/"})
        print("download", name)
        with urllib.request.urlopen(req, timeout=60) as res, open(path, "wb") as out:
            out.write(res.read())
    return path
os.makedirs(OUT, exist_ok=True)

def cover(im, w, h):
    s = max(w / im.width, h / im.height)
    nw, nh = round(im.width * s), round(im.height * s)
    im = im.resize((nw, nh), Image.LANCZOS)
    x, y = (nw - w) // 2, (nh - h) // 2
    return im.crop((x, y, x + w, y + h))

def vgrad(w, h, stops):
    """stops: list of (position 0..1, (r,g,b,a)) top->bottom"""
    g = Image.new("RGBA", (1, h))
    px = g.load()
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
    g = Image.new("RGBA", (w, 1))
    px = g.load()
    for x in range(w):
        t = x / max(1, w - 1)
        for i in range(len(stops) - 1):
            p0, c0 = stops[i]; p1, c1 = stops[i + 1]
            if p0 <= t <= p1:
                k = (t - p0) / max(1e-6, p1 - p0)
                px[x, 0] = tuple(round(c0[j] + (c1[j] - c0[j]) * k) for j in range(4))
                break
    return g.resize((w, h))

# ---------- light wallpaper: c05 flipped, ivory wash ----------
light = Image.open(source("c05_bdstatic")).convert("RGB")
light = cover(light, 2560, 1440)
light = light.filter(ImageFilter.GaussianBlur(0.5))
light = ImageEnhance.Color(light).enhance(0.96)
light = ImageEnhance.Brightness(light).enhance(1.02)
light = Image.blend(light, Image.new("RGB", light.size, (247, 243, 234)), 0.20)
overlay = Image.new("RGBA", light.size, (0, 0, 0, 0))
overlay.alpha_composite(vgrad(2560, 1440, [(0.0, (255, 252, 245, 80)), (0.45, (247, 243, 234, 16)), (1.0, (233, 224, 206, 95))]))
overlay.alpha_composite(hgrad(2560, 1440, [(0.0, (255, 253, 247, 90)), (0.55, (255, 253, 247, 10)), (1.0, (70, 60, 80, 34))]))
edge = hgrad(2560, 1440, [(0.0, (255, 253, 247, 90)), (0.16, (255, 253, 247, 30)), (0.72, (255, 253, 247, 0)), (0.9, (255, 253, 247, 45)), (1.0, (255, 253, 247, 100))])
overlay.alpha_composite(edge)
right_edge = hgrad(2560, 1440, [(0.0, (255, 253, 247, 0)), (0.60, (255, 253, 247, 0)), (0.84, (255, 253, 247, 155)), (1.0, (255, 253, 247, 215))])
overlay.alpha_composite(right_edge)
light = Image.alpha_composite(light.convert("RGBA"), overlay).convert("RGB")
light.save(os.path.join(OUT, "wallpaper-light.webp"), "WEBP", quality=86, method=6)

# ---------- dark wallpaper: c01 navy, deepened edges ----------
dark = Image.open(source("c01_pv_cunyu")).convert("RGB")
dark = cover(dark, 2560, 1440)
dark = dark.filter(ImageFilter.GaussianBlur(0.5))
dark = ImageEnhance.Color(dark).enhance(1.04)
dark = ImageEnhance.Brightness(dark).enhance(0.95)
dov = Image.new("RGBA", dark.size, (0, 0, 0, 0))
dov.alpha_composite(vgrad(2560, 1440, [(0.0, (7, 10, 20, 105)), (0.5, (9, 13, 24, 30)), (1.0, (5, 7, 14, 130))]))
dov.alpha_composite(hgrad(2560, 1440, [(0.0, (8, 11, 22, 115)), (0.5, (8, 11, 22, 10)), (1.0, (10, 14, 26, 90))]))
dark = Image.alpha_composite(dark.convert("RGBA"), dov).convert("RGB")
dark.save(os.path.join(OUT, "wallpaper-dark.webp"), "WEBP", quality=86, method=6)

# ---------- portrait: c02 close-up ----------
por = Image.open(source("c02_pv_yuezhishaonv")).convert("RGB")
por = por.crop((960, 0, 2020, 1217)).resize((900, 1200), Image.LANCZOS)
por = ImageEnhance.Color(por).enhance(0.95)
por.save(os.path.join(OUT, "portrait.webp"), "WEBP", quality=88, method=6)

# ---------- cover 1600x1000 ----------
base = Image.open(source("c07_wallpaper")).convert("RGB")
# remove letterbox bars: content is roughly y 44..1036
base = base.crop((0, 44, 1920, 1036))
base = cover(base, 1600, 1000)
base = ImageEnhance.Brightness(base).enhance(0.82)
base = ImageEnhance.Color(base).enhance(1.05)
cv = Image.new("RGBA", (1600, 1000), (0, 0, 0, 0))
cv.alpha_composite(hgrad(1600, 1000, [(0.0, (8, 11, 22, 235)), (0.42, (9, 13, 24, 175)), (0.72, (10, 14, 28, 40)), (1.0, (10, 14, 28, 60))]))
cv.alpha_composite(vgrad(1600, 1000, [(0.0, (8, 11, 22, 130)), (0.35, (8, 11, 22, 20)), (1.0, (6, 8, 16, 160))]))
cover_img = Image.alpha_composite(base.convert("RGBA"), cv)
d = ImageDraw.Draw(cover_img)

serif_cn = ImageFont.truetype(r"C:\Windows\Fonts\STZHONGS.TTF", 132)
serif_cn2 = ImageFont.truetype(r"C:\Windows\Fonts\STZHONGS.TTF", 40)
serif_en = ImageFont.truetype(r"C:\Windows\Fonts\georgia.ttf", 30)
sans_sm = ImageFont.truetype(r"C:\Windows\Fonts\msyh.ttc", 20)
sans_xs = ImageFont.truetype(r"C:\Windows\Fonts\msyh.ttc", 16)

gold = (216, 177, 94)
ivory = (245, 240, 230)
muted = (196, 186, 205)

# eyebrow
d.line([(96, 190), (176, 190)], fill=gold, width=2)
d.text((192, 176), "DEEPSEEK HARNESS  ·  THEME", font=sans_xs, fill=gold)
# title
d.text((96, 236), "哥伦比娅", font=serif_cn, fill=ivory)
# accent line
def tracked(draw, xy, text, font, fill, spacing=11):
    x, y = xy
    for ch in text:
        draw.text((x, y), ch, font=font, fill=fill)
        x += draw.textlength(ch, font=font) + spacing

tracked(d, (100, 396), "COLUMBINA", serif_en, gold, 12)
# subtitle
d.text((100, 452), "月下白鸽 · 何以为家", font=serif_cn2, fill=(226, 220, 235))
d.text((100, 508), "月白 / 夜蓝 双模式主题", font=sans_sm, fill=muted)
# bottom rule + tag
d.line([(100, 872), (420, 872)], fill=(216, 177, 94, 180), width=2)
d.text((100, 892), "an unofficial fan theme · 非官方同人主题", font=sans_xs, fill=(170, 162, 184))

cover_img.convert("RGB").save(os.path.join(OUT, "cover.webp"), "WEBP", quality=88, method=6)

# contact of finals
finals = ["wallpaper-light.webp", "wallpaper-dark.webp", "cover.webp", "portrait.webp"]
thumbs = []
for f in finals:
    im = Image.open(os.path.join(OUT, f)).convert("RGB")
    im.thumbnail((900, 560))
    thumbs.append((f, im.copy()))
sheet = Image.new("RGB", (1840, 1200), (18, 18, 22))
dd = ImageDraw.Draw(sheet)
for i, (name, im) in enumerate(thumbs):
    x = (i % 2) * 920 + 10
    y = (i // 2) * 600 + 10
    sheet.paste(im, (x, y))
    dd.text((x + 4, y + 566), name, fill=(230, 230, 236))
sheet.save(os.path.join(SRC, "finals.jpg"), quality=88)
for f in finals:
    p = os.path.join(OUT, f)
    im = Image.open(p)
    print(f, im.size, round(os.path.getsize(p) / 1024), "KB")
