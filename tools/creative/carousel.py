"""Instagram lesson carousel (Jared, Dec 11 2026): 10 slides, 1080x1350.
Slide 1 = the lesson image, slides 2-9 = one step each (Tony illustration + headline + one line),
slide 10 = follow/subscribe call to action. Usage: python3 carousel.py spec.json outdir
spec: {"slug", "cover": path, "steps": [{"head","body","img"} x8], "sheets": optional}"""
import json, os, sys, textwrap
from PIL import Image, ImageDraw, ImageFont, ImageFilter
F = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fonts') + '/'
W, H = 1080, 1350
PAPER, FOREST, FOREST_D, RED, INK, SUN = (253,242,224), (3,97,51), (2,72,38), (234,37,39), (30,42,31), (252,209,5)
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')

def font(name, size, weight=None):
    f = ImageFont.truetype(F + name, size)
    if weight: f.set_variation_by_axes([weight])
    return f

def tracked(d, xy, text, fnt, fill, track):
    x, y = xy
    for ch in text:
        d.text((x, y), ch, font=fnt, fill=fill); x += d.textlength(ch, font=fnt) + track

def wrap(d, text, fnt, width):
    words, lines, cur = text.split(), [], ''
    for w in words:
        t = (cur + ' ' + w).strip()
        if d.textlength(t, font=fnt) <= width: cur = t
        else: lines.append(cur); cur = w
    if cur: lines.append(cur)
    return lines

def rounded(img, r):
    m = Image.new('L', (img.width * 3, img.height * 3), 0)
    ImageDraw.Draw(m).rounded_rectangle((0, 0, m.width, m.height), radius=r * 3, fill=255)
    m = m.resize(img.size, Image.LANCZOS)
    out = img.convert('RGBA'); out.putalpha(m); return out

def logo(size):
    return Image.open(os.path.join(ROOT, 'media/brand/logo/happy-seeds-logo.png')).convert('RGBA').resize((size, size), Image.LANCZOS)

def load_art(ref):
    """'path' or 'sheet.jpg#k': panel k (0-3, row by row) of a 2x2 sheet, trimmed 1.2% to drop gutters."""
    path, _, k = ref.partition('#')
    if not os.path.isabs(path): path = os.path.join(ROOT, path)
    im = Image.open(path).convert('RGB')
    if not k: return im
    k = int(k); pw, ph = im.width // 2, im.height // 2
    x, y = (k % 2) * pw, (k // 2) * ph; t = int(pw * 0.012)
    return im.crop((x + t, y + t, x + pw - t, y + ph - t))

def step_slide(i, n, step):
    im = Image.new('RGB', (W, H), PAPER); d = ImageDraw.Draw(im)
    eb = font('Jost.ttf', 30, 700)
    tracked(d, (80, 84), f'STEP {i} OF {n}', eb, RED, 5)
    im.paste(logo(96), (W - 80 - 96, 56), logo(96))
    hf = font('F900.woff', 86); y = 150
    for line in wrap(d, step['head'], hf, W - 160)[:2]:
        d.text((80, y), line, font=hf, fill=FOREST); y += 92
    bf = font('Jost.ttf', 44, 450); y += 22
    for line in wrap(d, step['body'], bf, W - 160)[:3]:
        d.text((80, y), line, font=bf, fill=INK); y += 60
    art = load_art(step['img'])
    aw = W - 120; ah = int(aw * art.height / art.width)
    avail = H - 70 - (y + 40)
    if ah > avail:  # shrink to fit the space left
        ah = avail; aw = int(ah * art.width / art.height)
    top = y + 40 + (avail - ah) // 2  # centre the art in the space under the text
    art = art.resize((aw, ah), Image.LANCZOS).filter(ImageFilter.UnsharpMask(2, 80, 2))
    ra = rounded(art, 28); im.paste(ra, ((W - aw) // 2, top), ra)
    return im

def cta_slide():
    im = Image.new('RGB', (W, H), FOREST_D); d = ImageDraw.Draw(im)
    L = logo(380); im.paste(L, ((W - 380) // 2, 150), L)
    hf = font('F900.woff', 80); y = 600
    for line in wrap(d, 'Want to see more content like this?', hf, W - 160):
        tw = d.textlength(line, font=hf); d.text(((W - tw) / 2, y), line, font=hf, fill=PAPER); y += 92
    bf = font('Jost.ttf', 44, 450); y += 24
    for line in wrap(d, 'Follow our page and subscribe to our blog.', bf, W - 200):
        tw = d.textlength(line, font=bf); d.text(((W - tw) / 2, y), line, font=bf, fill=PAPER); y += 58
    btf = font('Jost.ttf', 52, 700); label = 'Link in bio'
    tw = d.textlength(label, font=btf); bw, bh = tw + 120, 112; bx, by = (W - bw) / 2, y + 50
    d.rounded_rectangle((bx, by, bx + bw, by + bh), radius=18, fill=RED)
    bb = d.textbbox((0, 0), label, font=btf)
    d.text((bx + (bw - (bb[2] - bb[0])) / 2 - bb[0], by + (bh - (bb[3] - bb[1])) / 2 - bb[1]), label, font=btf, fill=(255, 255, 255))
    sf = font('Jost.ttf', 34, 600); s = '@growhappyseeds  ·  growhappyseeds.com/blog'
    tw = d.textlength(s, font=sf); d.text(((W - tw) / 2, H - 120), s, font=sf, fill=SUN)
    return im

def build(spec, out):
    os.makedirs(out, exist_ok=True)
    paths = []
    cov = load_art(spec['cover']).convert('RGB').resize((W, H), Image.LANCZOS)
    p = os.path.join(out, '01.jpg'); cov.save(p, quality=92); paths.append(p)
    n = len(spec['steps'])
    for i, st in enumerate(spec['steps'], 1):
        p = os.path.join(out, f'{i + 1:02d}.jpg'); step_slide(i, n, st).save(p, quality=92); paths.append(p)
    p = os.path.join(out, f'{n + 2:02d}.jpg'); cta_slide().save(p, quality=92); paths.append(p)
    return paths

if __name__ == '__main__':
    spec = json.load(open(sys.argv[1])); print('\n'.join(build(spec, sys.argv[2])))
