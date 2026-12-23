"""Bakes the neon sign's glow (wall wash, wide halo, mid glow, tight edge) into one picture per theme,
so the browser never has to blur full-screen layers while the page scrolls.
Usage: node tools/render-brand.js /tmp/brand && python3 tools/make-neon-glow.py /tmp/brand"""
import sys, numpy as np
from PIL import Image, ImageFilter
src = sys.argv[1]
rng = np.random.default_rng(3)
smooth = lambda a, b, x: (lambda t: t*t*(3-2*t))(np.clip((x-a)/(b-a), 0, 1))
name, script = (Image.open(f'{src}/{x}.png').getchannel('A') for x in ('neon-name', 'neon-script'))
gb = lambda im, r: np.asarray(im.filter(ImageFilter.GaussianBlur(r))).astype(np.float32) / 255
h, w = np.asarray(name).shape
Y, X = np.mgrid[0:h, 0:w].astype(np.float32)
wash = np.clip(1 - np.sqrt(((X-w/2)/(w*.5))**2 + ((Y-h/2)/(h*.5))**2), 0, 1)**1.6
edge = smooth(0, 130, np.minimum(np.minimum(X, w-X), np.minimum(Y, h-Y)))
for theme, cn, cs, k in (('dark', (255, 66, 74), (255, 28, 40), 1.0), ('light', (215, 25, 32), (200, 16, 26), .62)):
    an = gb(name, 3)*.62 + gb(name, 14)*1.05 + gb(name, 44)*1.25
    as_ = gb(script, 3)*.8 + gb(script, 14)*1.35 + gb(script, 44)*1.5
    A = np.clip(np.clip(an + as_ + wash*.16, 0, 1.4) * k * edge / 1.4 * 1.25, 0, 1)
    mix = (as_/(an+as_+1e-4))[..., None]
    C = np.array(cn, np.float32)*(1-mix) + np.array(cs, np.float32)*mix
    A = np.clip(A + rng.normal(0, .004, A.shape)*(A > .004), 0, 1)  # dither, so the fade never shows bands
    Image.fromarray(np.dstack([C, A*255]).astype(np.uint8), 'RGBA').resize((w//2, h//2), Image.LANCZOS).save(f'assets/brand/neon-glow-{theme}.webp', quality=82, method=6)
