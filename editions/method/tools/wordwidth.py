"""wordwidth.py: letter-spaced words of the print, found by their width. Claude Opus 5.6 at effort max, 23 Dec 2026.
   python -B -X utf8 wordwidth.py CONF.json [LOW HIGH]        after typeface.py, with the same CONF (without -I: OpenCV) -> OUT/width.json and a list
The width of every letter is learned from the words that our text does not mark (least squares, one scale for each page). What a word is wider than its letters, divided by its gaps, is near 0 for plain words
and several pixels for spaced ones; look at the table that is printed first, and choose LOW and HIGH between the two groups. Listed are plain words of our text with HIGH or more (stress missing) and marked words with LOW
or less (stress that the print does not have, or italics: these are for typeface.py). Specks, broken letters and touching commas give false alarms: look at every place on the page."""
import json, re, sys, collections
from concurrent.futures import ProcessPoolExecutor
import numpy as np, cv2
L = 'A-Za-zÄÖÜäöüßéèáàâêîôûç0-9'; LIG = [('ff', '\u0001'), ('fi', '\u0002'), ('fl', '\u0003')]
def page(job):
    img, tsv, ms = job; im = cv2.imdecode(np.fromfile(img, np.uint8), 0); T, _ = cv2.threshold(im, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU); ink = (im < min(max(T, 90), 190)).astype(np.uint8); TOK = {}; out = []
    for l in open(tsv, encoding='utf8', errors='replace').read().split('\n')[1:]:
        f = l.rstrip('\r').split('\t')
        if len(f) > 11 and f[0] == '5': TOK[tuple(map(int, f[6:10]))] = f[11].strip()
    for m in ms:
        t = TOK.get(tuple(m['box'])); w = m['w']
        if t is None or '-' in w: continue
        a = re.match('^[^%s]*' % L, t)[0]; z = re.search('[^%s]*$' % L, t)[0]
        if abs(len(t) - len(a) - len(z) - len(w)) > 1: continue
        x, y, ww, h = m['box']; c = ink[y:y + h, x:x + ww]; n, lab, st, _ = cv2.connectedComponentsWithStats(c, connectivity=8); d = np.zeros_like(c)
        for i in range(1, n):
            if st[i, 4] >= 28 or st[i, 4] >= 14 and st[i, 1] + st[i, 3] < .45 * h: d[lab == i] = 1          # specks go, the dots of i and ä stay
        xs = np.nonzero(d.any(0))[0]
        if len(xs) < 3: continue
        R = [(s[0], s[-1]) for s in np.split(xs, np.nonzero(np.diff(xs) > 1)[0] + 1)]; bad = False
        def tall(r): ys = np.nonzero(d[:, r[0]:r[1] + 1].any(1))[0]; return ys[-1] - ys[0] + 1 if len(ys) else 0
        for q in z[::-1]:                                                                                  # signs behind the word; one that touches the last letter: the word is not spaced
            if len(R) > 1 and (tall(R[-1]) < .75 * h or q in ')“]!?'): R.pop()
            else: bad = True
        for q in a:
            if len(R) > 1: R.pop(0)
        if not bad: out.append(dict(m, wd=int(R[-1][1] - R[0][0] + 1)))
    return out
def letters(w):
    for x, y in LIG: w = w.replace(x, y)
    c = collections.Counter(w); c['^' + w[0]] += 1; c['$' + w[-1]] += 1; return c
def measure(S):
    F = [letters(o['w']) for o in S]; ix = {c: i for i, c in enumerate(sorted({c for q in F for c in q}))}; X = np.zeros((len(S), len(ix) + 1)); X[:, -1] = 1; y = np.array([o['wd'] for o in S], float); em = np.array([o['em'] for o in S]); pg = np.array([o['p'] for o in S]); keep = em == 0; sc = np.ones(len(S))
    for i, q in enumerate(F):
        for k, v in q.items(): X[i, ix[k]] = v
    for it in range(6):
        b, *_ = np.linalg.lstsq(X[keep], y[keep] / sc[keep], rcond=None); pred = X @ b
        for p in set(pg): q = (pg == p) & keep; sc[pg == p] = np.median(y[q] / np.maximum(pred[q], 1)) if q.sum() > 15 else 1.0
        res = y / sc - pred; keep = (em == 0) & (np.abs(res) < max(3 * np.std(res[keep]), 3))
    for i, o in enumerate(S): o['over'] = round(float(res[i]) / (len(o['w']) - 1), 2)
def main():
    C = json.load(open(sys.argv[1], encoding='utf8')); low, high = map(float, sys.argv[2:4]) if len(sys.argv) > 3 else (2.0, 3.0); ALL = json.load(open(C['out'] + '/words.json', encoding='utf8')); P = json.load(open(C['pages'], encoding='utf8')); T = open(C['text'], encoding='utf8').read(); R = []
    jobs = []
    for u, ms in ALL.items():
        by = collections.defaultdict(list); files = {x['printed']: x['file'] for x in P[u]}
        for m in ms:
            if len(m['w']) >= 2: by[m['p']].append(m)
        jobs += [(C['root'] + '/' + files[p].replace('\\', '/'), C['tsv'] + '/%s/%03d.tsv' % (u, p), v) for p, v in sorted(by.items())]
    with ProcessPoolExecutor(6) as ex: R = [o for r in ex.map(page, jobs) for o in r]
    for note in (0, 1):
        S = [o for o in R if o['note'] == note]
        if len(S) < 200: continue
        measure(S)
        for e, name in ((0, 'plain'), (1, 'marked')): print('note' if note else 'text', name, sorted(collections.Counter(int(round(min(12, max(-6, o['over'])))) for o in S if o['em'] == e).items()))
    R = sorted([o for o in R if 'over' in o], key=lambda o: o['pos']); json.dump(R, open(C['out'] + '/width.json', 'w', encoding='utf8'), ensure_ascii=False)
    for o in R:
        k = 'MISSING' if o['em'] == 0 and high <= o['over'] <= 9 else 'NOT SPACED' if o['em'] == 1 and o['over'] <= low else None; a = o['pos']
        if k: print(k, o['u'], 'p.', o['p'], o['w'], o['over'], '|', re.sub(r'\s+', ' ', T[max(0, a - 50):a] + '>>' + T[a:a + len(o['w'])] + '<<' + T[a + len(o['w']):a + len(o['w']) + 40]))
if __name__ == '__main__': main()
