#!/usr/bin/env python3
"""
Generates the LOCAL STAND-IN artwork in ../assets so the website never has a
broken image. These are decorative, procedurally drawn pieces (ornate arches,
mandalas, florals, palace skyline, diya, lantern, demo gallery scenes).

Replace any file with real AI/painted artwork of the SAME FILENAME and the
site picks it up automatically (see ASSET_PROMPTS.md).
"""
import math, random, os
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageChops

random.seed(11)
np.random.seed(11)
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'assets')
os.makedirs(OUT, exist_ok=True)

GOLD = (212, 175, 55); LG = (246, 226, 160); DG = (138, 100, 24); WH = (255, 248, 224)
MAR = (92, 10, 30); DMAR = (40, 3, 14); MID = (128, 20, 48)


def save(img, name, **kw):
    p = os.path.join(OUT, name)
    img.save(p, **kw)
    print('  ', name, img.size, os.path.getsize(p) // 1024, 'KB')


def radial(w, h, cx, cy, r, c0, c1, a0=255, a1=0, power=1.0):
    y, x = np.mgrid[0:h, 0:w]
    t = np.clip(np.sqrt((x - cx) ** 2 + (y - cy) ** 2) / r, 0, 1) ** power
    arr = np.zeros((h, w, 4), np.float32)
    for i in range(3):
        arr[..., i] = c0[i] * (1 - t) + c1[i] * t
    arr[..., 3] = a0 * (1 - t) + a1 * t
    return Image.fromarray(arr.astype(np.uint8), 'RGBA')


def vgrad(w, h, stops):
    ys = np.linspace(0, 1, h)
    arr = np.zeros((h, w, 3), np.float32)
    for c in range(3):
        arr[..., c] = np.interp(ys, [s[0] for s in stops], [s[1][c] for s in stops])[:, None]
    return Image.fromarray(arr.astype(np.uint8), 'RGB')


def bez(p0, p1, p2, p3, n=48):
    pts = []
    for i in range(n + 1):
        t = i / n; u = 1 - t
        pts.append((u**3 * p0[0] + 3 * u * u * t * p1[0] + 3 * u * t * t * p2[0] + t**3 * p3[0],
                    u**3 * p0[1] + 3 * u * u * t * p1[1] + 3 * u * t * t * p2[1] + t**3 * p3[1]))
    return pts


def arch_pts(cx, top, bottom, w):
    h = w / 2
    spring = top + h * 1.25
    L = bez((cx - h, spring), (cx - h, spring - h * 0.9), (cx - h * 0.3, top + h * 0.55), (cx, top))
    R = [(2 * cx - x, y) for x, y in reversed(L)]
    return [(cx - h, bottom)] + L + R[1:] + [(cx + h, bottom)]


def gold_stroke(d, pts, scale=1.0):
    for w, c in [(12, DG), (9, GOLD), (5, LG), (2, WH)]:
        d.line(pts, fill=c + (255,), width=max(1, int(w * scale)), joint='curve')


def glow(img, radius, strength=1.0):
    b = img.filter(ImageFilter.GaussianBlur(radius))
    if strength != 1.0:
        b.putalpha(b.split()[3].point(lambda v: min(255, int(v * strength))))
    return Image.alpha_composite(b, img)


def lens(cx, cy, ang, r0, r1, wid, n=16):
    pts = []
    for i in range(n + 1):
        t = i / n
        pts.append((r0 + (r1 - r0) * t, math.sin(math.pi * t) ** 0.85 * wid))
    pts2 = [(r, -o) for r, o in reversed(pts)]
    out = []
    for r, o in pts + pts2:
        out.append((cx + r * math.cos(ang) - o * math.sin(ang), cy + r * math.sin(ang) + o * math.cos(ang)))
    return out


def dots_along(d, pts, step, rad, col):
    acc = 0
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        seg = math.hypot(x1 - x0, y1 - y0)
        acc += seg
        if acc >= step:
            acc = 0
            d.ellipse([x1 - rad, y1 - rad, x1 + rad, y1 + rad], fill=col)


# ---------------------------------------------------------------- mandala
def mandala(S=1200, col=GOLD):
    img = Image.new('RGBA', (S, S), (0, 0, 0, 0)); d = ImageDraw.Draw(img); c = S / 2
    rings = [(8, .06, .20, .05), (16, .17, .34, .045), (16, .32, .46, .035), (24, .42, .56, .03), (32, .52, .65, .022)]
    for n, r0, r1, wd in rings:
        for k in range(n):
            a = 2 * math.pi * k / n + (math.pi / n if n % 16 == 0 and r0 > .3 else 0)
            p = lens(c, c, a, r0 * S, r1 * S, wd * S)
            d.polygon(p, fill=col + (34,))
            d.line(p + [p[0]], fill=LG + (210,), width=max(2, S // 500))
    for r in (.67, .69, .72):
        d.ellipse([c - r * S / 2 * 1.0, c - r * S / 2 * 1.0, c + r * S / 2, c + r * S / 2], outline=col + (200,), width=max(2, S // 450))
    for k in range(72):
        a = 2 * math.pi * k / 72
        x = c + .355 * S * math.cos(a); y = c + .355 * S * math.sin(a)
        rr = S * .0045
        d.ellipse([x - rr, y - rr, x + rr, y + rr], fill=LG + (230,))
    return glow(img, 3, 1.2)


# ---------------------------------------------------------------- flowers
def flower(d, cx, cy, r, n, c1, c2, rot=0.0):
    for layer, (sc, off) in enumerate([(1.0, 0.0), (0.68, math.pi / n)]):
        for k in range(n):
            a = rot + off + 2 * math.pi * k / n
            p = lens(cx, cy, a, r * .12, r * sc, r * .30 * sc)
            col = c1 if layer == 0 else tuple(min(255, int(v * 1.15)) for v in c1)
            d.polygon(p, fill=col + (255,), outline=c2 + (255,))
    rr = r * .14
    d.ellipse([cx - rr, cy - rr, cx + rr, cy + rr], fill=GOLD + (255,), outline=DG + (255,))


def leaf(d, x, y, ang, L, col=(30, 100, 70)):
    p = lens(x, y, ang, 0, L, L * .32)
    d.polygon(p, fill=col + (255,), outline=GOLD + (255,))
    d.line([(x, y), (x + L * .9 * math.cos(ang), y + L * .9 * math.sin(ang))], fill=LG + (220,), width=2)


def floral_corner(S=700):
    s = 2; W = S * s
    img = Image.new('RGBA', (W, W), (0, 0, 0, 0)); d = ImageDraw.Draw(img)
    # vines along top and left edges
    def vine(horizontal):
        pts = []
        for i in range(0, 121):
            t = i / 120 * W * .93
            off = W * .085 + W * .028 * math.sin(i / 120 * math.pi * 5)
            pts.append((t, off) if horizontal else (off, t))
        for w, c in [(9 * s // 2, DG), (6 * s // 2, GOLD), (2 * s // 2, LG)]:
            d.line(pts, fill=c + (255,), width=w, joint='curve')
        for i in range(10, 120, 9):
            x, y = pts[i]
            sgn = 1 if (i // 9) % 2 else -1
            base = 0 if horizontal else math.pi / 2
            leaf(d, x, y, base + sgn * .9, W * .075)
            if i % 18 == 1:
                fx, fy = (x, y + sgn * W * .06) if horizontal else (x + sgn * W * .06, y)
                flower(d, fx, fy, W * .042, 6, (214, 60, 96), (246, 226, 160), rot=i)
    vine(True); vine(False)
    for cx, cy, r, n, col in [(W * .17, W * .17, W * .17, 12, (222, 120, 30)), (W * .17, W * .17, W * .115, 10, (236, 150, 52)),
                              (W * .31, W * .12, W * .075, 8, (190, 40, 80)), (W * .12, W * .31, W * .075, 8, (190, 40, 80)),
                              (W * .27, W * .27, W * .09, 9, (246, 226, 190))]:
        flower(d, cx, cy, r, n, col, DG, rot=cx)
    for a in (.35, .8, 1.2):
        leaf(d, W * .17, W * .17, a, W * .3)
    # re-draw main flowers on top of leaves
    flower(d, W * .17, W * .17, W * .14, 12, (222, 120, 30), DG)
    flower(d, W * .17, W * .17, W * .09, 10, (244, 164, 60), DG, rot=.2)
    flower(d, W * .17, W * .17, W * .045, 8, (255, 214, 120), DG)
    return glow(img.resize((S, S), Image.LANCZOS), 2.2, .6)


def divider(W=900, H=90):
    s = 2; w, h = W * s, H * s
    img = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(img); cx, cy = w / 2, h / 2
    d.line([(w * .06, cy), (cx - h * .9, cy)], fill=GOLD + (255,), width=3 * s)
    d.line([(cx + h * .9, cy), (w * .94, cy)], fill=GOLD + (255,), width=3 * s)
    for sgn in (-1, 1):
        pts = bez((cx + sgn * h * .8, cy), (cx + sgn * h * 1.6, cy - h * .5), (cx + sgn * h * 2.2, cy + h * .5), (cx + sgn * h * 3, cy))
        gold_stroke(d, pts, .4)
        for k in range(1, 4):
            x = cx + sgn * (h * 3 + k * h * .7)
            d.ellipse([x - 4 * s, cy - 4 * s, x + 4 * s, cy + 4 * s], fill=LG + (255,))
    for k in range(8):
        d.polygon(lens(cx, cy, math.pi * k / 4, h * .08, h * .48, h * .12), fill=GOLD + (255,), outline=WH + (255,))
    d.ellipse([cx - h * .09, cy - h * .09, cx + h * .09, cy + h * .09], fill=MAR + (255,))
    grad = np.clip(np.minimum(np.arange(w), np.arange(w)[::-1]) / (w * .18), 0, 1)
    a = np.array(img.split()[3], np.float32) * grad[None, :]
    img.putalpha(Image.fromarray(a.astype(np.uint8)))
    return glow(img.resize((W, H), Image.LANCZOS), 2, .7)


# ---------------------------------------------------------------- portrait arch (character slots)
def lotus(d, cx, cy, r, s):
    for k, ang in enumerate(np.linspace(-1.25, 1.25, 9)):
        a = -math.pi / 2 + ang
        d.polygon(lens(cx, cy, a, r * .1, r * (1.0 - abs(ang) * .22), r * .2),
                  fill=(250, 214, 140, 210), outline=GOLD + (255,))


def portrait(tint, size=(800, 1100), pedestal=True, mand_alpha=70, rays=True):
    W, H = size; s = 2; w, h = W * s, H * s; cx = w / 2
    img = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    outer = arch_pts(cx, 40 * s, h - 60 * s, w - 120 * s)
    mask = Image.new('L', (w, h), 0); ImageDraw.Draw(mask).polygon(outer, fill=255)
    fill = radial(w, h, cx, h * .52, h * .62, tint[0], tint[1], 240, 245, power=.9)
    fill.putalpha(ImageChops.multiply(fill.split()[3], mask))
    img = Image.alpha_composite(img, fill)
    # rays
    if rays:
        ray = Image.new('RGBA', (w, h), (0, 0, 0, 0)); rd = ImageDraw.Draw(ray)
        for k in range(18):
            a = -math.pi / 2 + (k - 8.5) * .11
            rd.polygon([(cx, h * .62), (cx + h * math.cos(a - .018), h * .62 + h * math.sin(a - .018)),
                        (cx + h * math.cos(a + .018), h * .62 + h * math.sin(a + .018))], fill=(255, 235, 170, 26))
        ray.putalpha(ImageChops.multiply(ray.split()[3], mask))
        img = Image.alpha_composite(img, ray)
    m = mandala(int(w * .92)); m.putalpha(m.split()[3].point(lambda v: int(v * mand_alpha / 255 * 1.6)))
    mm = Image.new('RGBA', (w, h), (0, 0, 0, 0)); mm.paste(m, (int(cx - m.width / 2), int(h * .50 - m.height / 2)), m)
    mm.putalpha(ImageChops.multiply(mm.split()[3], mask))
    img = Image.alpha_composite(img, mm)
    # frames
    fr = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(fr)
    for inset, sc in [(0, 1.0), (30, .6), (52, .35)]:
        pts = arch_pts(cx, (40 + inset) * s, h - (60 + inset * .4) * s, w - (120 + inset * 2) * s)
        gold_stroke(d, pts + [pts[0]], sc * s * .8)
        if inset == 30:
            dots_along(d, pts, 34 * s, 4 * s, WH + (255,))
    if pedestal:
        lotus(d, cx, h - 40 * s, 230 * s, s)
        d.ellipse([cx - 210 * s, h - 66 * s, cx + 210 * s, h - 40 * s], fill=GOLD + (255,), outline=WH + (255,))
    fr = glow(fr, 9 * s, 1.1)
    img = Image.alpha_composite(img, fr)
    return img.resize((W, H), Image.LANCZOS)


# ---------------------------------------------------------------- event medallion
def medallion(c_in, c_out, petals=12, petal_col=(246, 226, 160), S=700, kind='flower'):
    s = 2; W = S * s; c = W / 2
    img = Image.new('RGBA', (W, W), (0, 0, 0, 0))
    disc = radial(W, W, c, c, W * .36, c_in, c_out, 255, 255)
    mask = Image.new('L', (W, W), 0); ImageDraw.Draw(mask).ellipse([c - W * .35, c - W * .35, c + W * .35, c + W * .35], fill=255)
    disc.putalpha(mask); img = Image.alpha_composite(img, disc)
    m = mandala(int(W * .66)); mm = Image.new('RGBA', (W, W), (0, 0, 0, 0)); mm.paste(m, (int(c - m.width / 2), int(c - m.height / 2)), m)
    mm.putalpha(ImageChops.multiply(mm.split()[3].point(lambda v: int(v * .75)), mask)); img = Image.alpha_composite(img, mm)
    fr = Image.new('RGBA', (W, W), (0, 0, 0, 0)); d = ImageDraw.Draw(fr)
    for r, sc in [(.36, 1.0), (.335, .45)]:
        d.ellipse([c - W * r, c - W * r, c + W * r, c + W * r], outline=GOLD + (255,), width=int(10 * s * sc))
        d.ellipse([c - W * r, c - W * r, c + W * r, c + W * r], outline=LG + (255,), width=int(3 * s * sc))
    for k in range(petals):
        a = 2 * math.pi * k / petals
        d.polygon(lens(c, c, a, W * .36, W * .47, W * .035), fill=petal_col + (255,), outline=DG + (255,))
        d.polygon(lens(c, c, a + math.pi / petals, W * .36, W * .43, W * .025), fill=GOLD + (255,), outline=WH + (255,))
    for k in range(petals * 3):
        a = 2 * math.pi * k / (petals * 3)
        x = c + W * .345 * math.cos(a); y = c + W * .345 * math.sin(a)
        d.ellipse([x - 4 * s, y - 4 * s, x + 4 * s, y + 4 * s], fill=WH + (255,))
    # centre rosette
    for k in range(petals):
        a = 2 * math.pi * k / petals
        d.polygon(lens(c, c, a, W * .02, W * .11, W * .03), fill=petal_col + (235,), outline=DG + (255,))
    d.ellipse([c - W * .025, c - W * .025, c + W * .025, c + W * .025], fill=MAR + (255,), outline=LG + (255,))
    img = Image.alpha_composite(img, glow(fr, 8 * s, 1.0))
    return img.resize((S, S), Image.LANCZOS)


# ---------------------------------------------------------------- petals, diya, lantern
def petal():
    s = 3; W, H = 90 * s, 130 * s
    img = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(img)
    p = lens(W / 2, 4 * s, math.pi / 2, 0, H - 8 * s, W * .46)
    d.polygon(p, fill=(224, 70, 100, 255))
    mask = img.split()[3]
    sh = radial(W, H, W * .4, H * .35, H * .7, (255, 170, 190), (150, 20, 60), 255, 255)
    sh.putalpha(mask)
    d2 = ImageDraw.Draw(sh)
    d2.line([(W / 2, 10 * s), (W / 2, H * .8)], fill=(255, 210, 220, 110), width=2 * s)
    return sh.resize((90, 130), Image.LANCZOS)


def marigold():
    s = 3; W = 140 * s
    img = Image.new('RGBA', (W, W), (0, 0, 0, 0)); d = ImageDraw.Draw(img); c = W / 2
    for layer, (n, r, col) in enumerate([(16, .48, (232, 120, 20)), (14, .4, (244, 150, 30)), (12, .3, (252, 182, 50)), (9, .2, (255, 210, 90))]):
        for k in range(n):
            a = 2 * math.pi * k / n + layer * .2
            d.polygon(lens(c, c, a, W * .02, W * r, W * .09), fill=col + (255,), outline=(190, 80, 10, 255))
    d.ellipse([c - W * .05, c - W * .05, c + W * .05, c + W * .05], fill=(150, 60, 10, 255))
    return img.resize((140, 140), Image.LANCZOS)


def diya():
    s = 2; W, H = 320 * s, 300 * s
    img = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(img); cx = W / 2
    # glow
    g = radial(W, H, cx, H * .5, W * .48, (255, 190, 80), (255, 120, 20), 190, 0, power=1.3)
    img = Image.alpha_composite(img, g); d = ImageDraw.Draw(img)
    bowl = bez((cx - 110 * s, 190 * s), (cx - 90 * s, 270 * s), (cx + 90 * s, 270 * s), (cx + 110 * s, 190 * s))
    d.polygon(bowl, fill=(176, 84, 30, 255))
    d.polygon([(cx - 112 * s, 188 * s), (cx + 112 * s, 188 * s)] + bez((cx + 100 * s, 205 * s), (cx + 40 * s, 222 * s), (cx - 40 * s, 222 * s), (cx - 100 * s, 205 * s)), fill=(214, 140, 50, 255))
    d.line(bowl, fill=GOLD + (255,), width=4 * s)
    d.line([(cx - 112 * s, 188 * s), (cx + 112 * s, 188 * s)], fill=LG + (255,), width=5 * s)
    for k in range(-3, 4):
        x = cx + k * 28 * s
        d.ellipse([x - 4 * s, 232 * s, x + 4 * s, 240 * s], fill=LG + (255,))
    flame = bez((cx, 70 * s), (cx + 50 * s, 120 * s), (cx + 34 * s, 178 * s), (cx, 190 * s)) + bez((cx, 190 * s), (cx - 34 * s, 178 * s), (cx - 50 * s, 120 * s), (cx, 70 * s))
    fl = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ImageDraw.Draw(fl).polygon(flame, fill=(255, 150, 30, 255))
    inner = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ImageDraw.Draw(inner).polygon([((x - cx) * .55 + cx, (y - 190 * s) * .6 + 190 * s) for x, y in flame], fill=(255, 245, 190, 255))
    img = Image.alpha_composite(img, glow(fl, 10 * s, 1.4)); img = Image.alpha_composite(img, glow(inner, 4 * s))
    return img.resize((W // s, H // s), Image.LANCZOS)


def lantern():
    s = 2; W, H = 200 * s, 460 * s; cx = W / 2
    img = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(img)
    d.line([(cx, 0), (cx, 90 * s)], fill=GOLD + (255,), width=3 * s)
    d.polygon([(cx - 22 * s, 90 * s), (cx + 22 * s, 90 * s), (cx + 58 * s, 128 * s), (cx - 58 * s, 128 * s)], fill=GOLD + (255,), outline=WH + (255,))
    body = Image.new('RGBA', (W, H), (0, 0, 0, 0)); bd = ImageDraw.Draw(body)
    bd.rounded_rectangle([cx - 66 * s, 128 * s, cx + 66 * s, 330 * s], radius=60 * s, fill=(190, 24, 40, 255))
    g = radial(W, H, cx, 230 * s, 110 * s, (255, 220, 120), (200, 30, 40), 255, 255)
    g.putalpha(body.split()[3]); body = g
    bd = ImageDraw.Draw(body)
    for k in range(-2, 3):
        bd.arc([cx - 66 * s * abs(math.cos(k * .5)) - 1, 128 * s, cx + 66 * s * abs(math.cos(k * .5)) + 1, 330 * s], 90, 270, fill=GOLD + (200,), width=2 * s) if False else None
    for k in range(-2, 3):
        x = cx + k * 26 * s
        bd.line([(x, 140 * s), (x * 0.99 + cx * .01, 320 * s)], fill=GOLD + (170,), width=2 * s)
    for y in (160, 230, 300):
        bd.line([(cx - 64 * s, y * s), (cx + 64 * s, y * s)], fill=GOLD + (255,), width=4 * s)
    img = Image.alpha_composite(img, body); d = ImageDraw.Draw(img)
    d.polygon([(cx - 58 * s, 330 * s), (cx + 58 * s, 330 * s), (cx + 24 * s, 362 * s), (cx - 24 * s, 362 * s)], fill=GOLD + (255,), outline=WH + (255,))
    d.line([(cx, 362 * s), (cx, 410 * s)], fill=GOLD + (255,), width=3 * s)
    for k in range(-3, 4):
        d.line([(cx, 410 * s), (cx + k * 7 * s, 452 * s)], fill=(230, 60, 80, 255), width=3 * s)
    d.ellipse([cx - 8 * s, 400 * s, cx + 8 * s, 418 * s], fill=GOLD + (255,))
    halo = radial(W, H, cx, 230 * s, 190 * s, (255, 190, 90), (255, 120, 40), 130, 0, power=1.2)
    img = Image.alpha_composite(halo, img)
    return img.resize((W // s, H // s), Image.LANCZOS)


# ---------------------------------------------------------------- pattern tile
def pattern(T=360):
    s = 3; W = T * s
    img = Image.new('RGBA', (W, W), (0, 0, 0, 0)); d = ImageDraw.Draw(img)
    step = W // 2; r = step // 2 * 1.0
    for gx in range(-1, 4):
        for gy in range(-1, 4):
            for ox, oy in ((0, 0), (step / 2, step / 2)):
                x = gx * step + ox; y = gy * step + oy
                d.ellipse([x - r, y - r, x + r, y + r], outline=GOLD + (60,), width=2 * s)
                d.ellipse([x - 5 * s, y - 5 * s, x + 5 * s, y + 5 * s], fill=GOLD + (80,))
    return img.resize((T, T), Image.LANCZOS)


# ---------------------------------------------------------------- palace
def dome(d, cx, base, w, h, col):
    L = bez((cx - w / 2, base), (cx - w * .78, base - h * .38), (cx - w * .18, base - h * .72), (cx, base - h))
    R = [(2 * cx - x, y) for x, y in reversed(L)]
    d.polygon(L + R[1:], fill=col)
    d.rectangle([cx - w * .55, base - 4, cx + w * .55, base + 6], fill=col)
    d.line([(cx, base - h), (cx, base - h - h * .25)], fill=col, width=max(3, int(w * .03)))
    d.ellipse([cx - w * .035, base - h - h * .3, cx + w * .035, base - h - h * .22], fill=col)


def palace(d, glowd, cx, base, sc, col, lit=True):
    # body
    d.rectangle([cx - 330 * sc, base - 250 * sc, cx + 330 * sc, base], fill=col)
    for i in range(-16, 17):  # crenellations
        d.rectangle([cx + i * 20 * sc - 6 * sc, base - 272 * sc, cx + i * 20 * sc + 6 * sc, base - 250 * sc], fill=col)
    # towers
    for sx in (-1, 1):
        tx = cx + sx * 255 * sc
        d.rectangle([tx - 46 * sc, base - 440 * sc, tx + 46 * sc, base], fill=col)
        dome(d, tx, base - 440 * sc, 110 * sc, 110 * sc, col)
        mx = cx + sx * 335 * sc
        d.rectangle([mx - 14 * sc, base - 380 * sc, mx + 14 * sc, base], fill=col)
        dome(d, mx, base - 380 * sc, 44 * sc, 54 * sc, col)
        cx2 = cx + sx * 120 * sc
        d.rectangle([cx2 - 34 * sc, base - 350 * sc, cx2 + 34 * sc, base - 250 * sc], fill=col)
        dome(d, cx2, base - 350 * sc, 76 * sc, 74 * sc, col)
    # central gate
    d.rectangle([cx - 110 * sc, base - 520 * sc, cx + 110 * sc, base], fill=col)
    d.rectangle([cx - 128 * sc, base - 540 * sc, cx + 128 * sc, base - 505 * sc], fill=col)
    dome(d, cx, base - 540 * sc, 190 * sc, 190 * sc, col)
    for i in (-2, 2):
        dome(d, cx + i * 60 * sc, base - 540 * sc, 40 * sc, 56 * sc, col)
    if lit:
        warm = (255, 196, 96, 255)
        gate = arch_pts(cx, base - 250 * sc, base, 120 * sc)
        glowd.polygon(gate, fill=warm)
        for row, yy in enumerate((base - 215 * sc, base - 130 * sc)):
            for i in range(-9, 10):
                x = cx + i * 32 * sc
                if abs(x - cx) < 75 * sc:
                    continue
                if abs(x - cx) > 325 * sc:
                    continue
                glowd.polygon(arch_pts(x, yy - 38 * sc, yy + 8 * sc, 15 * sc), fill=warm)
        for sx in (-1, 1):
            tx = cx + sx * 255 * sc
            for yy in (base - 380 * sc, base - 300 * sc):
                glowd.polygon(arch_pts(tx, yy - 30 * sc, yy + 22 * sc, 20 * sc), fill=warm)
        glowd.polygon(arch_pts(cx, base - 470 * sc, base - 380 * sc, 44 * sc), fill=warm)


def palace_bg(W=900, H=1600):
    sky = vgrad(W, H, [(0, (22, 2, 12)), (.30, (66, 8, 28)), (.55, (132, 34, 42)), (.70, (214, 120, 60)), (.76, (250, 196, 112)), (1, (60, 14, 28))])
    img = sky.convert('RGBA')
    hz = int(H * .72)
    img = Image.alpha_composite(img, radial(W, H, W / 2, hz, W * .95, (255, 200, 110), (120, 30, 40), 200, 0, power=1.1))
    # stars
    st = Image.new('RGBA', (W, H), (0, 0, 0, 0)); sd = ImageDraw.Draw(st)
    for _ in range(140):
        x = random.randint(0, W); y = random.randint(0, int(H * .5)); r = random.choice([1, 1, 1, 2])
        sd.ellipse([x - r, y - r, x + r, y + r], fill=(255, 240, 200, random.randint(90, 230)))
    img = Image.alpha_composite(img, glow(st, 2))
    # moon-glow
    img = Image.alpha_composite(img, radial(W, H, W * .8, H * .13, 150, (255, 235, 190), (255, 235, 190), 120, 0))
    land = Image.new('RGBA', (W, H), (0, 0, 0, 0)); ld = ImageDraw.Draw(land)
    base = hz
    far = Image.new('RGBA', (W, H), (0, 0, 0, 0)); fd = ImageDraw.Draw(far)
    palace(fd, ImageDraw.Draw(Image.new('RGBA', (W, H))), W * .5 - 50, base - 6, .55, (150, 52, 54, 255), lit=False)
    palace(fd, ImageDraw.Draw(Image.new('RGBA', (W, H))), W * .08, base - 6, .42, (140, 44, 50, 255), lit=False)
    palace(fd, ImageDraw.Draw(Image.new('RGBA', (W, H))), W * .95, base - 6, .45, (140, 44, 50, 255), lit=False)
    img = Image.alpha_composite(img, far.filter(ImageFilter.GaussianBlur(1.5)))
    lights = Image.new('RGBA', (W, H), (0, 0, 0, 0)); lgd = ImageDraw.Draw(lights)
    palace(ld, lgd, W / 2, base, .98, (30, 4, 14, 255))
    img = Image.alpha_composite(img, land)
    img = Image.alpha_composite(img, glow(lights, 14, 1.2))
    # terrace / lake
    ld2 = ImageDraw.Draw(img)
    ld2.rectangle([0, base, W, base + 18], fill=(34, 6, 16, 255))
    above = img.crop((0, base - 520, W, base)).transpose(Image.FLIP_TOP_BOTTOM).filter(ImageFilter.GaussianBlur(3))
    ref = Image.new('RGBA', above.size, (0, 0, 0, 0))
    ref.paste(above, (0, 0))
    fade = np.linspace(.55, 0, above.height)[:, None] * np.ones((1, W))
    a = np.array(ref.split()[3], np.float32) * fade
    ref.putalpha(Image.fromarray(a.astype(np.uint8)))
    lake = vgrad(W, H - base - 18, [(0, (52, 10, 30)), (1, (22, 2, 12))]).convert('RGBA')
    img.paste(lake, (0, base + 18))
    img.alpha_composite(ref, (0, base + 18))
    rp = Image.new('RGBA', (W, H), (0, 0, 0, 0)); rd = ImageDraw.Draw(rp)
    for _ in range(90):
        y = random.randint(base + 30, H); x = random.randint(0, W); L = random.randint(30, 140)
        rd.line([(x, y), (x + L, y)], fill=(255, 210, 140, random.randint(20, 70)), width=2)
    img = Image.alpha_composite(img, rp)
    # vignette + bottom darkening
    img = Image.alpha_composite(img, radial(W, H, W / 2, H * .5, H * .85, (0, 0, 0), (10, 0, 6), 0, 170, power=2.2))
    # hanging garland top
    return img.convert('RGB')


# ---------------------------------------------------------------- gallery demo scenes
def gallery_scene(idx, W=800, H=1000):
    pals = [
        [(0, (40, 8, 30)), (.5, (180, 80, 50)), (1, (250, 200, 120))],
        [(0, (70, 20, 60)), (.55, (200, 90, 110)), (1, (255, 214, 170))],
        [(0, (20, 2, 10)), (.6, (110, 18, 40)), (1, (230, 150, 60))],
        [(0, (250, 238, 214)), (.6, (240, 208, 160)), (1, (216, 160, 90))],
        [(0, (14, 40, 40)), (.55, (190, 120, 40)), (1, (250, 190, 70))],
        [(0, (30, 14, 56)), (.55, (150, 50, 90)), (1, (250, 170, 90))],
    ][idx]
    img = vgrad(W, H, pals).convert('RGBA')
    bk = Image.new('RGBA', (W, H), (0, 0, 0, 0)); bd = ImageDraw.Draw(bk)
    for _ in range(46):
        x = random.randint(0, W); y = random.randint(0, int(H * .75)); r = random.randint(14, 70)
        c = random.choice([(255, 226, 150), (255, 190, 100), (255, 240, 210), (255, 160, 120)])
        bd.ellipse([x - r, y - r, x + r, y + r], fill=c + (random.randint(35, 90),))
    img = Image.alpha_composite(img, bk.filter(ImageFilter.GaussianBlur(5)))
    comp = idx % 3
    fg = Image.new('RGBA', (W, H), (0, 0, 0, 0)); fd = ImageDraw.Draw(fg)
    dark = (24, 4, 12, 255) if idx != 3 else (120, 60, 40, 255)
    if comp == 0:   # arch window with glow
        pts = arch_pts(W / 2, 170, H, 460)
        g = radial(W, H, W / 2, 520, 380, (255, 220, 140), (255, 160, 60), 255, 0)
        img = Image.alpha_composite(img, g)
        fd.rectangle([0, 0, W, H], fill=dark)
        hole = Image.new('L', (W, H), 255); ImageDraw.Draw(hole).polygon(pts, fill=0)
        fg.putalpha(hole)
        arc = Image.new('RGBA', (W, H), (0, 0, 0, 0)); gold_stroke(ImageDraw.Draw(arc), pts + [pts[0]], .5)
        img = Image.alpha_composite(img, fg); img = Image.alpha_composite(img, glow(arc, 6))
    elif comp == 1:  # string lights
        for row in range(3):
            y0 = 120 + row * 150
            pts = bez((-20, y0), (W * .3, y0 + 120), (W * .7, y0 + 120), (W + 20, y0), 60)
            fd.line(pts, fill=(60, 30, 20, 200), width=3)
            for i in range(1, 22):
                x, y = pts[int(i / 22 * 60)]
                fd.ellipse([x - 6, y - 6 + 10, x + 6, y + 6 + 10], fill=(255, 240, 190, 255))
        img = Image.alpha_composite(img, glow(fg, 12, 1.6))
        pil = Image.new('RGBA', (W, H), (0, 0, 0, 0)); pd = ImageDraw.Draw(pil)
        for x in (60, W - 60):
            pd.rectangle([x - 34, 300, x + 34, H], fill=dark)
            pd.rectangle([x - 50, 280, x + 50, 320], fill=dark)
        img = Image.alpha_composite(img, pil)
    else:           # flower garlands
        for row in range(4):
            y0 = 40 + row * 110
            pts = bez((-20, y0), (W * .25, y0 + 150), (W * .75, y0 + 150), (W + 20, y0), 80)
            for i in range(0, 80, 2):
                x, y = pts[i]
                col = [(238, 128, 24), (252, 176, 40), (214, 60, 90)][(i // 2 + row) % 3]
                fd.ellipse([x - 18, y - 18, x + 18, y + 18], fill=col + (255,), outline=(120, 50, 10, 255))
        img = Image.alpha_composite(img, glow(fg, 3, .8))
        tp = Image.new('RGBA', (W, H), (0, 0, 0, 0)); td = ImageDraw.Draw(tp)
        td.polygon([(0, H), (0, H * .86)] + bez((0, H * .86), (W * .3, H * .78), (W * .7, H * .94), (W, H * .84)) + [(W, H)], fill=dark)
        img = Image.alpha_composite(img, tp)
    g = np.random.normal(0, 7, (H, W, 1)).astype(np.float32)
    arr = np.clip(np.array(img.convert('RGB'), np.float32) + g, 0, 255).astype(np.uint8)
    img = Image.fromarray(arr).convert('RGBA')
    img = Image.alpha_composite(img, radial(W, H, W / 2, H / 2, H * .75, (0, 0, 0), (0, 0, 0), 0, 150, power=2.0))
    return img.convert('RGB')


def build():
    print('palace + patterns')
    save(palace_bg(), 'palace-bg.jpg', quality=84, optimize=True)
    save(mandala(1000), 'mandala.png', optimize=True)
    save(floral_corner(), 'floral-corner.png', optimize=True)
    save(divider(), 'divider.png', optimize=True)
    save(pattern(), 'pattern.png', optimize=True)
    save(petal(), 'petal.png', optimize=True)
    save(marigold(), 'marigold.png', optimize=True)
    save(diya(), 'diya.png', optimize=True)
    save(lantern(), 'lantern.png', optimize=True)
    print('character slots (stand-ins)')
    save(portrait(((255, 190, 90), (120, 24, 20))), 'ganesh.png', optimize=True)
    save(portrait(((255, 215, 170), (150, 30, 70))), 'bride.png', optimize=True)
    save(portrait(((255, 214, 140), (70, 20, 90))), 'groom.png', optimize=True)
    save(portrait(((255, 226, 170), (110, 14, 40)), size=(900, 1100)), 'couple.png', optimize=True)
    print('events (stand-ins)')
    save(medallion((255, 214, 70), (214, 140, 10), 14, (250, 220, 90)), 'event-haldi.png', optimize=True)
    save(medallion((130, 190, 90), (28, 90, 50), 16, (180, 224, 140)), 'event-mehendi.png', optimize=True)
    save(medallion((255, 120, 170), (120, 20, 90), 12, (255, 190, 220)), 'event-sangeet.png', optimize=True)
    save(medallion((255, 150, 80), (150, 20, 20), 8, (255, 210, 150)), 'event-wedding.png', optimize=True)
    save(medallion((250, 232, 190), (150, 110, 40), 20, (255, 244, 214)), 'event-reception.png', optimize=True)
    print('gallery demo scenes')
    for i in range(6):
        save(gallery_scene(i), f'gallery-{i + 1}.jpg', quality=82, optimize=True)


if __name__ == '__main__':
    build()
