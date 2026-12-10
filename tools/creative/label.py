"""Add brand labels to an educational Tony image.
Usage: python3 label.py in.png out.png spec.json
spec: {"size":[1080,1350], "title":"optional headline", "labels":[{"text":"Locules","at":[x,y],"to":[x,y]}...]}
Coordinates are fractions (0-1) of the output image. 'at' = point on the diagram, 'to' = where the label chip sits.
"""
import json, sys
from PIL import Image, ImageDraw, ImageFont

RED = (234, 37, 39); FOREST = (3, 97, 51); CREAM = (253, 242, 224); INK = (30, 42, 31)
import os
F = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fonts') + '/'

def run(src, dst, spec):
    W, H = spec.get('size', [1080, 1350])
    im = Image.open(src).convert('RGB')
    # cover-crop to target aspect
    r = W / H
    if im.width / im.height > r:
        nw = int(im.height * r); x0 = (im.width - nw) // 2; im = im.crop((x0, 0, x0 + nw, im.height))
    else:
        nh = int(im.width / r); y0 = (im.height - nh) // 2; im = im.crop((0, y0, im.width, y0 + nh))
    im = im.resize((W, H), Image.LANCZOS)
    d = ImageDraw.Draw(im)
    s = W / 1080
    lab = ImageFont.truetype(F + 'L700.woff', int(30 * s))
    for L in spec.get('labels', []):
        ax, ay = L['at'][0] * W, L['at'][1] * H
        tx, ty = L['to'][0] * W, L['to'][1] * H
        bb = d.textbbox((0, 0), L['text'], font=lab)
        tw, th = bb[2] - bb[0], bb[3] - bb[1]
        px, py = int(16 * s), int(10 * s)
        # keep every chip inside the safe area: Instagram's profile grid crops the outer ~3.5% of each side
        mx, my = 0.05 * W, 0.03 * H
        tx = min(max(tx, mx + tw / 2 + px), W - mx - tw / 2 - px)
        ty = min(max(ty, my + th / 2 + py), H - my - th / 2 - py)
        box = (tx - tw / 2 - px, ty - th / 2 - py, tx + tw / 2 + px, ty + th / 2 + py)
        # leader line from chip edge to point
        ex = min(max(ax, box[0]), box[2]); ey = min(max(ay, box[1]), box[3])
        d.line([(ex, ey), (ax, ay)], fill=INK, width=max(2, int(3 * s)))
        rr = int(7 * s); d.ellipse((ax - rr, ay - rr, ax + rr, ay + rr), fill=RED, outline=CREAM, width=max(2, int(3 * s)))
        d.rounded_rectangle(box, radius=int(10 * s), fill=CREAM, outline=FOREST, width=max(2, int(3 * s)))
        d.text((tx - tw / 2 - bb[0], ty - th / 2 - bb[1]), L['text'], font=lab, fill=FOREST)
    if spec.get('title'):
        tf = ImageFont.truetype(F + 'F900.woff', int(58 * s))
        bb = d.textbbox((0, 0), spec['title'], font=tf)
        tx = spec.get('title_x', 0.5) * W - (bb[2] - bb[0]) / 2; ty = int(spec.get('title_y', 0.04) * H)
        d.text((tx - bb[0], ty - bb[1]), spec['title'], font=tf, fill=FOREST)
    im.save(dst, quality=90)

if __name__ == '__main__':
    run(sys.argv[1], sys.argv[2], json.load(open(sys.argv[3])))
