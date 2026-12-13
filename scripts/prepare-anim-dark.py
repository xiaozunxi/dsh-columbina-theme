
import os, glob
from PIL import Image, ImageEnhance, ImageFilter
ROOT = r"C:\Users\lenovo\Documents\deepseek-harness\default-workspace\plugins\columbina-theme"
SRC = os.path.join(ROOT, "art-src"); OUT = os.path.join(ROOT, "lib", "assets")
W, H = 1600, 900
def vgrad(w,h,stops):
    g=Image.new("RGBA",(1,h)); px=g.load()
    for y in range(h):
        t=y/(h-1)
        for i in range(len(stops)-1):
            p0,c0=stops[i]; p1,c1=stops[i+1]
            if p0<=t<=p1:
                k=(t-p0)/max(1e-6,p1-p0); px[0,y]=tuple(round(c0[j]+(c1[j]-c0[j])*k) for j in range(4)); break
    return g.resize((w,h))
def hgrad(w,h,stops):
    g=Image.new("RGBA",(w,1)); px=g.load()
    for x in range(w):
        t=x/(w-1)
        for i in range(len(stops)-1):
            p0,c0=stops[i]; p1,c1=stops[i+1]
            if p0<=t<=p1:
                k=(t-p0)/max(1e-6,p1-p0); px[x,0]=tuple(round(c0[j]+(c1[j]-c0[j])*k) for j in range(4)); break
    return g.resize((w,h))
def erase(im):
    im = im.convert("RGB")
    x0,y0,x1,y1 = 1620,10,im.width,120
    px = im.load()
    for y in range(y0,y1):
        cols=[px[x,y] for x in range(1540,1620)]
        r=sum(c[0] for c in cols)//len(cols); g=sum(c[1] for c in cols)//len(cols); b=sum(c[2] for c in cols)//len(cols)
        for x in range(x0,x1):
            k=(x-x0)/(x1-x0); px[x,y]=(int(r*(1-.12*k)),int(g*(1-.12*k)),int(b*(1-.12*k)))
    patch=im.crop((x0,y0,x1,y1)).filter(ImageFilter.GaussianBlur(6))
    im.paste(patch,(x0,y0)); return im
frames = sorted(glob.glob(os.path.join(SRC,"anim-dark","*.png")))
seq=[]
for f in frames:
    im=erase(Image.open(f)).crop((0,0,1780,960)).resize((W,H), Image.LANCZOS)
    im=ImageEnhance.Brightness(im).enhance(0.95); im=ImageEnhance.Color(im).enhance(1.04)
    ov=Image.new("RGBA",(W,H),(0,0,0,0))
    ov.alpha_composite(vgrad(W,H,[(0.0,(7,10,20,70)),(0.5,(9,13,24,20)),(1.0,(5,7,14,95))]))
    ov.alpha_composite(hgrad(W,H,[(0.0,(8,11,22,80)),(0.5,(8,11,22,8)),(1.0,(10,14,26,60))]))
    seq.append(Image.alpha_composite(im.convert("RGBA"),ov).convert("RGB"))
seq = seq + seq[-2:0:-1]
seq[0].save(os.path.join(OUT,"wallpaper-dark-anim.webp"),"WEBP",save_all=True,append_images=seq[1:],duration=83,loop=0,quality=72,method=6)
print("dark", len(seq), round(os.path.getsize(os.path.join(OUT,"wallpaper-dark-anim.webp"))/1024), "KB")
