"""wstrip.py CONF.json OUT.png UNIT 'TEXT' [UNIT 'TEXT' ...] [--up=1.5] [--down=1.5] [--w=1500]: strips of the printed page around pieces of the text, found by the words measured by typeface.py (words.json has the place in the text and the box on the page). TEXT is a piece of the LaTeX; up/down in lines. Without -I. Claude Opus 5.6 at effort max, 23 Dec 2026."""
import json, sys, re, bisect
from PIL import Image, ImageDraw
A = [a for a in sys.argv[1:] if not a.startswith('--')]; O = dict(a[2:].split('=') for a in sys.argv[1:] if a.startswith('--')); C = json.load(open(A[0], encoding='utf8')); up, dn, W = float(O.get('up', 1.5)), float(O.get('down', 1.5)), int(O.get('w', 1500))
g = open(C['text'], encoding='utf8').read(); WD = json.load(open(C['out'] + '/words.json', encoding='utf8')); P = json.load(open(C['pages'], encoding='utf8')); S = {C['unit'] % int(m[1]) if '%' in C['unit'] else m[1]: m.start() for m in re.finditer(C['start'], g)}; E = sorted(S.values()) + [len(g)]; ims = []
for u, t in zip(A[2::2], A[3::2]):
    a = S[u]; b = E[bisect.bisect(E, a)]; i = g.find(t, a, b)
    if i < 0: print(u, t[:60], 'NOT FOUND'); continue
    if g.find(t, i + 1, b) > 0: print(u, t[:60], 'occurs more than once, the first is shown')
    L = sorted((m for m in WD.get(u, []) if m.get('box')), key=lambda m: m['pos']); K = [m['pos'] for m in L]; j0 = bisect.bisect(K, i) - 1; j1 = bisect.bisect_left(K, i + len(t)); j0 = max(j0, 0); j1 = min(j1, len(L) - 1)
    m0, m1 = L[j0], L[j1]; F = lambda m: m['box'][0] if isinstance(m['box'][0], list) else m['box']; x0 = F(m0); x1 = F(m1); r = next(x for x in P[u] if x['printed'] == m0['p']); im = Image.open(C['root'] + '/' + r['file'].replace('\\', '/')).convert('L'); w, h = im.size; lh = max(30, x0[3]) * 1.9
    y0 = x0[1] - up * lh; y1 = (x1[1] + x1[3] if m1['p'] == m0['p'] else h * .95) + dn * lh; y0, y1 = max(0, y0), min(h, max(y1, y0 + 2 * lh)); c = im.crop((0, int(y0), w, int(y1))); c = c.resize((W, round(c.size[1] * W / w)), Image.LANCZOS); d = ImageDraw.Draw(c); d.rectangle((0, 0, 300, 14), fill=255); d.text((2, 1), '%s p. %s  %s' % (u, m0['p'], t[:30].encode('ascii', 'replace').decode()), fill=0); ims.append(c); print(u, m0['p'], m0['w'], '...', m1['w'], c.size[1])
T = Image.new('L', (W, sum(i.size[1] + 6 for i in ims)), 128); y = 0
for i in ims: T.paste(i, (0, y)); y += i.size[1] + 6
T.save(A[1]); print(T.size)
