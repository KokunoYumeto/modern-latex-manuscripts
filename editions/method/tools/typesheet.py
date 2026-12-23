"""typesheet.py CONF.json OUTPREFIX KIND N,N-N,... [--rows=38] : the printed lines of the numbered differences (diff.json), the flagged words underlined. Without -I. Claude Opus 5.6 at effort max, 23 Dec 2026."""
import json, sys
from PIL import Image, ImageDraw
C = json.load(open(sys.argv[1], encoding='utf8')); D = {d['k']: d for d in json.load(open(C['out'] + '/diff.json', encoding='utf8'))}; P = json.load(open(C['pages'], encoding='utf8')); pre = sys.argv[2]; ks = []
for a in sys.argv[3].split(','):
    p = a.split('-'); ks += list(range(int(p[0]), int(p[-1]) + 1))
nr = int(next((a[7:] for a in sys.argv if a.startswith('--rows=')), 38)); S = []; W = 1000; cache = {}
for k in ks:
    d = D[k]; r = next(x for x in P[d['u']] if x['printed'] == d['p']); f = C['root'] + '/' + r['file'].replace('\\', '/')
    if f not in cache: cache.clear(); cache[f] = Image.open(f).convert('L')
    im = cache[f]; L = []
    for x, y, w, h in d['box']:
        if L and abs(L[-1][1] + L[-1][3] / 2 - y - h / 2) < .6 * max(h, L[-1][3]): q = L[-1]; y0 = min(q[1], y); q[3] = max(q[1] + q[3], y + h) - y0; q[1] = y0; q[4].append((x, y, w, h))
        else: L.append([x, y, w, h, [(x, y, w, h)]])
    for n, q in enumerate(L):
        m = 14; c = im.crop((0, max(0, q[1] - m), im.size[0], min(im.size[1], q[1] + q[3] + m))); s = (W - 60) / im.size[0]; c = c.resize((W - 60, max(8, round(c.size[1] * s))), Image.LANCZOS); T = Image.new('RGB', (W, c.size[1] + 4), 'white'); T.paste(c, (60, 0)); g = ImageDraw.Draw(T); g.text((2, 3), str(k) if n == 0 else '', fill=(200, 0, 0))
        for x, y, w, h in q[4]: yy = round((y + h - max(0, q[1] - m)) * s) + 2; g.line((60 + x * s, yy, 60 + (x + w) * s, yy), fill=(220, 0, 0), width=2)
        S.append(T)
o = 0; n = 0
while o < len(S):
    n += 1; B = S[o:o + nr]; o += nr; H = Image.new('RGB', (W, sum(b.size[1] for b in B)), 'white'); y = 0
    for b in B: H.paste(b, (0, y)); y += b.size[1]
    H.save('%s_%d.png' % (pre, n)); print(pre, n, H.size)
