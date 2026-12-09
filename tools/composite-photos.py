# Composites the exact Richie R logos onto blank photoreal base photos.
# Bases live in project files: website/photo-bases/. Logo PNGs are rendered from the brand SVGs.
# Usage: python3 tools/composite-photos.py van shop event wall billboard shirts
import numpy as np, random
from PIL import Image, ImageFilter, ImageDraw, ImageChops
L='/tmp/logopng/'; P='/tmp/photos/'; OUT='/tmp/comp/'
random.seed(7); np.random.seed(7)

def logo(name, h=None, w=None):
    im = Image.open(L+name).convert('RGBA'); im = im.crop(im.getbbox())
    if h: w = round(im.width*h/im.height)
    else: h = round(im.height*w/im.width)
    return im.resize((w,h), Image.LANCZOS)

def lum(a): return (0.2126*a[...,0]+0.7152*a[...,1]+0.0722*a[...,2])

def place(base, art, x, y, ref=None, spec=0.5, opacity=1.0, blur=0.6):
    """Composite art onto base, letting the base's lighting/texture show through."""
    b = np.asarray(base).astype(np.float32)/255
    if blur: art = art.filter(ImageFilter.GaussianBlur(blur))
    a = np.asarray(art).astype(np.float32)/255
    h,w = a.shape[:2]
    reg = b[y:y+h, x:x+w]
    Lb = lum(reg)[...,None]
    if ref is None: ref = float(np.median(Lb))
    shade = np.clip(Lb/ref, 0, 1.6)
    hi = np.clip(Lb-ref, 0, 1)*spec
    col = np.clip(a[...,:3]*np.minimum(shade,1.0) + hi + a[...,:3]*np.maximum(shade-1,0)*0.3, 0, 1)
    al = a[...,3:4]*opacity
    b[y:y+h, x:x+w] = reg*(1-al) + col*al
    return Image.fromarray((b*255).astype(np.uint8))

def finish(im, top, name):
    im = im.crop((0, top, 2496, top+1560)).resize((1600,1000), Image.LANCZOS)
    im.save(OUT+name+'.png'); return im

# ---------- VAN: logo with checkered finish-line worked into the lettering ----------
def van():
    base = Image.open(P+'van.png').convert('RGB')
    lg = logo('richie-r-logo-compact-light.png', w=900)
    a = np.asarray(lg).astype(np.float32)
    rgb, al = a[...,:3], a[...,3]
    ink = (rgb.sum(-1) < 200) & (al > 10)   # black lettering (not the red script)
    h,w = al.shape
    yy,xx = np.mgrid[0:h,0:w]
    sq = 15
    checker = ((xx//sq + yy//sq) % 2 == 0)
    # finish-line band sweeping diagonally through the lower part of the letters
    band = (yy + (w-xx)*0.10 > h*0.56)
    out = rgb.copy()
    white_sq = ink & band & ~checker
    out[white_sq] = [246,246,246]
    out[ink & ~white_sq] = [23,23,23]
    lgc = Image.fromarray(np.dstack([out, al]).astype(np.uint8))
    # thin ink keyline around letters so white squares keep the letter shape
    inkmask = Image.fromarray((ink*255).astype(np.uint8)).filter(ImageFilter.MaxFilter(3))
    key = Image.new('RGBA', lg.size, (23,23,23,0)); key.putalpha(inkmask)
    comb = Image.alpha_composite(key, lgc)
    # trailing checker "speed" fade behind the logo
    tw, th = 1000, 60
    trail = Image.new('RGBA', (tw, th), (0,0,0,0)); d = ImageDraw.Draw(trail)
    s=15
    for cx in range(0, tw, s):
        for cy in range(0, th, s):
            if ((cx//s)+(cy//s))%2==0:
                t = cx/tw
                if random.random() < t**1.3*1.1:
                    d.rectangle([cx,cy,cx+s-1,cy+s-1], fill=(23,23,23,int(255*min(1,0.35+t))))
    red = Image.new('RGBA',(1030,10),(215,25,32,255))
    base = place(base, trail, 760, 1080)
    base = place(base, red, 750, 1150)
    base = place(base, comb, 445, 600)
    tag = text_img('Your Brand. Our Creativity. Greater Visibility.', 30, (23,23,23))
    base = place(base, tag, 445 + (900-tag.width)//2, 945)
    return finish(base, 40, 'vehicle')

from PIL import ImageFont
FONT='/tmp/scenes/fonts/inter.ttf'
def text_img(t, size, color):
    try: f = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', size)
    except: f = ImageFont.load_default()
    bb = f.getbbox(t); im = Image.new('RGBA', (bb[2]+4, bb[3]+8), (0,0,0,0))
    ImageDraw.Draw(im).text((2,2), t, font=f, fill=color+(255,)); return im

# ---------- SHOP: illuminated RR monogram only ----------
def shop():
    base = Image.open(P+'shop.png').convert('RGB')
    m = logo('richie-r-monogram-dark.png', h=176)
    x = 1248 - m.width//2; y = 196
    # backlit halo on the fascia
    glow = Image.new('RGBA', base.size, (0,0,0,0))
    halo = Image.new('RGBA', m.size, (255,235,220,0)); halo.putalpha(m.split()[3])
    glow.paste(halo, (x,y), halo)
    glow = glow.filter(ImageFilter.GaussianBlur(18))
    ga = np.asarray(glow).astype(np.float32)/255
    b = np.asarray(base).astype(np.float32)/255
    b = np.clip(b + ga[...,:3]*ga[...,3:4]*0.55, 0, 1)
    base = Image.fromarray((b*255).astype(np.uint8))
    bb = np.asarray(base).astype(np.float32)/255
    a = np.asarray(m.filter(ImageFilter.GaussianBlur(0.7))).astype(np.float32)/255
    h,w = a.shape[:2]
    reg = bb[y:y+h, x:x+w]
    col = np.clip(a[...,:3]*1.05+0.03, 0, 1)  # self-lit letters
    bb[y:y+h, x:x+w] = reg*(1-a[...,3:4]) + col*a[...,3:4]
    base = Image.fromarray((bb*255).astype(np.uint8))
    # small frosted vinyl RR on the door glass
    d = logo('C-monogram_white.png', h=70)
    base = place(base, d, 1248 - d.width//2, 1060, opacity=0.8, spec=0)
    return finish(base, 60, 'shopfront')

# ---------- EVENT: RR monogram on canopy, pillar mark on pull-up banners ----------
def event():
    base = Image.open(P+'event.png').convert('RGB')
    big = logo('C-monogram_white.png', h=150)
    base = place(base, big, 1240 - big.width//2, 230, spec=0.2)
    sm = logo('C-monogram_white.png', h=72)
    for cx in (820, 1240, 1660):
        base = place(base, sm, cx - sm.width//2, 432, spec=0.2)
    pm = logo('B-pillar-mark_light.png', h=560)
    for cx in (343, 2136):
        base = place(base, pm, cx - pm.width//2, 600, spec=0.3)
    return finish(base, 40, 'event')

# ---------- WALL: spray-painted logo ----------
def wall():
    base = Image.open(P+'wall.png').convert('RGB')
    lg0 = logo('richie-r-logo-compact-light.png', w=1080)
    PAD=140
    lg = Image.new('RGBA', (lg0.width, lg0.height+PAD), (0,0,0,0)); lg.paste(lg0,(0,0))
    x, y = 1320, 226
    a = np.asarray(lg).astype(np.float32)
    al = a[...,3]/255
    rgb = a[...,:3]
    isred = (rgb[...,0] > 120) & (rgb[...,1] < 90)
    soft = np.asarray(Image.fromarray((al*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.6))).astype(np.float32)/255
    noise = np.random.rand(*al.shape)
    rough = np.clip((soft - 0.4 + (noise-0.5)*0.3)*3.0, 0, 1)
    edge = np.where(isred | (soft*(1-al) > 0) & False, soft, rough)
    edge = np.where(isred, np.clip(soft*1.15,0,1), rough)
    mist = np.asarray(Image.fromarray((al*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(10))).astype(np.float32)/255
    speck = (np.random.rand(*al.shape) < mist*0.09).astype(np.float32)
    alpha = np.clip(np.maximum(edge*0.95, mist*0.14 + speck*0.5), 0, 1)
    dil = lg.filter(ImageFilter.MaxFilter(11)).filter(ImageFilter.GaussianBlur(5))
    da = np.asarray(dil).astype(np.float32)
    fill = np.where(al[...,None]>0.5, rgb, da[...,:3]*(255/np.maximum(da[...,3:4],1)))
    fill = np.clip(fill,0,255)
    var = np.asarray(Image.fromarray((np.random.rand(al.shape[0]//30+1, al.shape[1]//30+1)*255).astype(np.uint8)).resize(al.shape[::-1], Image.BICUBIC)).astype(np.float32)/255
    alpha = alpha*(0.84+0.16*var)
    art = Image.fromarray(np.dstack([fill, alpha*255]).astype(np.uint8))
    drip = Image.new('RGBA', art.size, (0,0,0,0)); d = ImageDraw.Draw(drip)
    H,W = al.shape
    solid = al > 0.9
    # candidate drip points: bottom edges of thick black strokes
    cands=[]
    for px in range(0, W, 3):
        col = solid[:,px]
        for py in range(12, H-PAD):
            if col[py] and not col[py+1:py+6].any() and col[py-12:py].all() and not isred[py,px] and 8<px<W-8 and solid[py-2,px-8:px+8].all():
                cands.append((px,py))
    random.shuffle(cands); used=[]
    for px,py in cands:
        if len(used) >= 7: break
        if any(abs(px-u)<40 for u in used): continue
        ln = random.randint(30, 95); c=(25,25,25)
        if (al[py+8:min(H,py+ln+12), max(0,px-14):px+14] > 0.2).any(): continue
        used.append(px)
        for i in range(-3, ln):
            t=max(i,0)/ln; wd = 7.5*(1-t*0.3)
            d.ellipse([px-wd/2, py+i-wd/2, px+wd/2, py+i+wd/2], fill=c+(int(235*(1-t*0.15)),))
        d.ellipse([px-4.5, py+ln-4, px+4.5, py+ln+5], fill=c+(225,))
    art = Image.alpha_composite(art, drip.filter(ImageFilter.GaussianBlur(1.3)))
    base = place(base, art, x, y, spec=0.15, blur=0.5)
    return finish(base, 40, 'mural')


# ---------- BILLBOARD + SHIRTS (low-res uploads, rounded screenshot corners cropped) ----------
def persp_coeffs(dst, src):
    A=[];B=[]
    for (x,y),(u,v) in zip(dst,src):
        A.append([x,y,1,0,0,0,-u*x,-u*y]); B.append(u)
        A.append([0,0,0,x,y,1,-v*x,-v*y]); B.append(v)
    return np.linalg.solve(np.array(A,float), np.array(B,float)).tolist()

def billboard_art():
    W,H = 1920, 560
    art = Image.new('RGBA', (W,H), (23,23,23,255)); d = ImageDraw.Draw(art)
    lg = logo('richie-r-logo-compact-dark.png', h=330)
    art.alpha_composite(lg, (90, (H-lg.height)//2))
    d.rectangle([90+lg.width+70, 130, 90+lg.width+76, H-130], fill=(215,25,32,255))
    fb = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 70)
    tx = 90+lg.width+130
    d.text((tx,140), 'Your Brand.', font=fb, fill=(255,255,255,255))
    d.text((tx,230), 'Our Creativity.', font=fb, fill=(255,255,255,255))
    d.text((tx,320), 'Greater Visibility.', font=fb, fill=(215,25,32,255))
    return art

def billboard():
    src = Image.open(P+'u2.jpg').convert('RGB')
    quad = [(283,96),(733,137),(730,264),(276,240)]
    art = billboard_art()
    W,H = art.size
    c = persp_coeffs(quad, [(0,0),(W,0),(W,H),(0,H)])
    warped = art.transform(src.size, Image.PERSPECTIVE, c, Image.BICUBIC)
    mask = Image.new('L', src.size, 0); ImageDraw.Draw(mask).polygon(quad, fill=255)
    mask = mask.filter(ImageFilter.GaussianBlur(0.6))
    wa = Image.new('RGBA', src.size, (0,0,0,0)); wa.paste(warped, (0,0)); wa.putalpha(mask)
    # floodlit: slight warm falloff from the lamps along the bottom edge
    out = Image.alpha_composite(src.convert('RGBA'), wa).convert('RGB')
    b = np.asarray(out).astype(np.float32)
    yy = np.arange(b.shape[0])[:,None]
    m = np.asarray(mask).astype(np.float32)/255
    glow = np.clip((yy-96)/170, 0, 1)*m
    b = np.clip(b + glow[...,None]*np.array([22,14,6]), 0, 255)
    out = Image.fromarray(b.astype(np.uint8))
    return finish_small(out, 'billboard')

def finish_small(im, name):
    w,h = im.size
    im = im.crop((18, 18, w-18, h-18))
    w,h = im.size
    th = round(w*10/16)
    top = max(0, (h-th)//2) if th <= h else 0
    if th > h:
        tw = round(h*16/10); im = im.crop(((w-tw)//2, 0, (w-tw)//2+tw, h))
    else:
        im = im.crop((0, top, w, top+th))
    im = im.resize((1600,1000), Image.LANCZOS).filter(ImageFilter.UnsharpMask(1.2, 60, 2))
    im.save(OUT+name+'.png'); return im

def shirts():
    base = Image.open(P+'u1.jpg').convert('RGB')
    s = 1086/1000
    # black tee: white Arch logo across the chest
    lg = logo('richie-r-logo-compact-dark.png', w=round(190*s))
    cx, cy = round(303*s), round(250*s)
    base = place(base, lg, cx-lg.width//2, cy-lg.height//2, ref=None, spec=0.0, blur=0.5)
    # white tee: small RR monogram on the left chest
    mg = logo('richie-r-monogram-light.png', h=round(38*s))
    base = place(base, mg, round(745*s), round(215*s), spec=0.0, blur=0.5)
    return finish_small(base, 'apparel')

import sys
for fn in sys.argv[1:]: globals()[fn]()
