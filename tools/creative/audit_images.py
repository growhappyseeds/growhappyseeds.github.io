"""Happy Seeds image auditor: catches cropped and blurry images before anything goes live.

Site mode (default): loads every page listed in sitemap.xml (plus the homepage) from a local
server or the live site, at desktop (1440px, 2x) and mobile (390px, 3x), and checks every
visible content image:
  CROP  - the image is shown with object-fit: cover and more than 8% of its width or height
          is cut off. An image may opt out with data-audit-crop="empty-space" only when the
          part cut away is empty background (e.g. the homepage hero on mobile).
  BLUR  - the image is drawn larger than its pixels allow: rendered size x device pixel
          ratio is more than 1.5x the file's natural size (shows as soft or blurry).
  SMALL - natural width under 1000px for an image shown wider than 600 CSS px.

Social mode: `--social file1.jpg file2.jpg ...` checks Instagram feed images:
  - must be exactly 4:5 (1080x1350) so Instagram does not crop it;
  - at least 1080px wide (no upscaling);
  - the profile grid shows a centred 3:4 crop, so nothing important may sit in the outer
    ~3.3% on the left and right: it warns when labels or detail are found there.

Usage:
  python3 tools/creative/audit_images.py --base http://localhost:8765
  python3 tools/creative/audit_images.py --base https://growhappyseeds.com
  python3 tools/creative/audit_images.py --social path/to/post.jpg
Exit code 1 when anything fails, so it can block a publish.
"""
import argparse, re, sys, urllib.request

IGNORE = ('logo', 'favicon', 'apple-touch', '.svg', 'pixel', 'facebook.com/tr')


def pages_from_sitemap(base):
    try:
        xml = urllib.request.urlopen(base.rstrip('/') + '/sitemap.xml', timeout=20).read().decode()
        paths = [re.sub(r'^https?://[^/]+', '', u) for u in re.findall(r'<loc>([^<]+)</loc>', xml)]
    except Exception:
        paths = []
    return ['/'] + [p for p in paths if p != '/']


_DIMS = {}


def file_dims(url):
    """Real pixel size of the file the browser chose (naturalWidth is density-adjusted for srcset)."""
    if url not in _DIMS:
        from PIL import Image
        import io
        try:
            data = urllib.request.urlopen(url, timeout=30).read()
            _DIMS[url] = Image.open(io.BytesIO(data)).size
        except Exception:
            _DIMS[url] = None
    return _DIMS[url]


def audit_site(base, limit=None):
    from playwright.sync_api import sync_playwright
    problems = []
    pages = pages_from_sitemap(base)
    if limit:
        pages = pages[:limit]
    with sync_playwright() as p:
        b = p.chromium.launch()
        for name, w, h, dpr in (('desktop', 1440, 900, 2), ('mobile', 390, 844, 3)):
            ctx = b.new_context(viewport={'width': w, 'height': h}, device_scale_factor=dpr)
            pg = ctx.new_page()
            for path in pages:
                try:
                    pg.goto(base.rstrip('/') + path, wait_until='load', timeout=45000)
                except Exception as e:
                    problems.append(('ERROR', name, path, str(e)[:80]))
                    continue
                pg.evaluate("document.querySelectorAll('img[loading=lazy]').forEach(i=>i.loading='eager')")
                pg.wait_for_timeout(800)
                rows = pg.evaluate("""() => [...document.images].filter(i => i.offsetWidth > 60 && i.naturalWidth).map(i => {
                    const cs = getComputedStyle(i); const r = i.getBoundingClientRect();
                    return {src: i.currentSrc || i.src, nw: i.naturalWidth, nh: i.naturalHeight,
                            w: r.width, h: r.height, fit: cs.objectFit, pos: cs.objectPosition, ok: i.dataset.auditCrop || ''}; })""")
                for r in rows:
                    src = r['src']
                    if any(k in src for k in IGNORE):
                        continue
                    short = src.split('growhappyseeds.com')[-1].split('8765')[-1]
                    d = file_dims(src)
                    if d:
                        r['nw'], r['nh'] = d
                    nr, rr = r['nw'] / r['nh'], r['w'] / r['h']
                    if r['fit'] == 'cover' and not r.get('ok'):
                        cut = 1 - min(nr, rr) / max(nr, rr)
                        if cut > 0.08:
                            problems.append(('CROP', name, path, f'{short} {int(cut*100)}% cut off'))
                    elif abs(nr - rr) / nr > 0.04 and r['fit'] in ('fill', ''):
                        problems.append(('STRETCH', name, path, f'{short} aspect distorted'))
                    # how many file pixels are available per device pixel along the shown dimension
                    shown_w = r['w'] * dpr
                    if r['fit'] == 'cover' and rr < nr:
                        shown_w = r['h'] * nr * dpr
                    scale = shown_w / r['nw']
                    if scale > 1.5:
                        problems.append(('BLUR', name, path, f'{short} upscaled {scale:.1f}x (file {r["nw"]}px, shown {int(r["w"])}px)'))
                    if r['w'] > 600 and r['nw'] < 1000:
                        problems.append(('SMALL', name, path, f'{short} only {r["nw"]}px wide for a {int(r["w"])}px slot'))
            ctx.close()
        b.close()
    return problems


def audit_social(files):
    from PIL import Image, ImageFilter, ImageStat
    problems = []
    for f in files:
        im = Image.open(f).convert('RGB')
        w, h = im.size
        if abs(w / h - 0.8) > 0.005:
            problems.append(('CROP', 'instagram', f, f'{w}x{h} is not 4:5; Instagram will crop it'))
        if w < 1080:
            problems.append(('BLUR', 'instagram', f, f'only {w}px wide; Instagram needs 1080'))
        # grid crop: 3:4 centred -> outer (1 - 0.75/0.8)/2 = 3.1% each side is hidden on the profile grid
        # Full-bleed art may run off the edge. Label chips are kept out of the hidden strips by
        # label.py (5% safe margin). Anything in brand forest green inside a strip is flagged
        # REVIEW (not a failure) and drawn on a proof sheet so a person or agent checks it by eye.
        import numpy as np
        edge = max(1, int(w * 0.035))
        a = np.asarray(im).astype(int)
        for side, sl in (('left', a[:, :edge]), ('right', a[:, w - edge:])):
            hit = (np.abs(sl - np.array([3, 97, 51])) < 30).all(axis=2).mean()
            if hit > 0.002:
                problems.append(('REVIEW', 'instagram', f, f'forest-green detail in the {side} strip the profile grid hides; confirm it is art, not a label'))
    return problems


def proof_sheet(files, out='/tmp/social-edge-proof.png'):
    from PIL import Image, ImageDraw
    tiles = []
    for f in files:
        im = Image.open(f).convert('RGB'); w, h = im.size; e = int(w * 0.035)
        for box, x in (((0, 0, 3 * e, h), e), ((w - 3 * e, 0, w, h), 2 * e)):
            t = im.crop(box); ImageDraw.Draw(t).line([(x, 0), (x, h)], fill='red', width=2); tiles.append(t)
    if not tiles:
        return None
    o = Image.new('RGB', (sum(t.width + 10 for t in tiles), max(t.height for t in tiles)), 'white'); x = 0
    for t in tiles:
        o.paste(t, (x, 0)); x += t.width + 10
    o.save(out); return out


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--base', default='http://localhost:8765')
    ap.add_argument('--limit', type=int)
    ap.add_argument('--social', nargs='*')
    a = ap.parse_args()
    probs = audit_social(a.social) if a.social else audit_site(a.base, a.limit)
    seen = set()
    for pr in probs:
        key = (pr[0], pr[2], pr[3])
        if key in seen:
            continue
        seen.add(key)
        print('\t'.join(pr))
    hard = {k for k in seen if k[0] != 'REVIEW'}
    review = sorted({k[1] for k in seen if k[0] == 'REVIEW'})
    if review:
        print(f'REVIEW sheet (red line = grid crop edge, nothing important outside it): {proof_sheet(review)}')
    print(f'FAIL: {len(hard)} problem(s)' if hard else 'PASS: no cropped or blurry images' + (f' ({len(review)} to eyeball)' if review else ''))
    sys.exit(1 if hard else 0)
