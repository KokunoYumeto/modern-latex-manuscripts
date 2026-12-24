"""typeface.py: which words of the print are in italics or letter-spaced, and does our text mark them? Claude Opus 5.6 at effort max, 23 Dec 2026.
   python -B -X utf8 typeface.py CONF.json [UNIT ...]        (without -I: OpenCV) -> OUT/diff.tsv, OUT/words.json, a line for each unit
CONF: {"text": file, "start": regex with the unit as group 1, "page": regex with the page number as last group, "pages": pages.json {UNIT: [{printed, file}]}, "root": folder of the pictures, "tsv": folder with UNIT/PPP.tsv (Tesseract), "unit": "P%02d", "out": folder}
A word is measured by the shear that makes its letters stand upright (sharpest column profile); letter-spacing by the gaps between its letters.
Words of the text and of the page are matched in order; differences are reported as phrases."""
import json, sys, re, os, difflib, collections, math
from concurrent.futures import ProcessPoolExecutor
import numpy as np, cv2
EM = {'emph', 'textit', 'srcspaced', 'srcspacedit', 'textsl', 'so', 'textls', 'Sperr'}; NOTE = {'srcfn': 2, 'footnote': 1, 'footnotetext': 1, 'srcfntext': 2, 'NoetherSrcNote': 2, 'PairedNote': 3, 'Fn': 2, 'srcfnnote': 2, 'EISFootnote': 2}
SKIP1 = {'label', 'hyperlink', 'hypertarget', 'phantomsection', 'vspace', 'hspace', 'addtocounter', 'setcounter', 'NFolio', 'begin', 'end', 'tag', 'ref', 'Example', 'srcfnmark', 'textsuperscript', 'input', 'markboth', 'textcolor'}
def words(t):
    """[(word, flag, note?, position)] of a piece of LaTeX; None between words that a formula parts"""
    out = []; i = 0; st = [(0, 0, None)]; n = len(t); pend = None
    while i < n:
        c = t[i]
        if c == '%' and (i == 0 or t[i - 1] != '\\'): j = t.find('\n', i); i = n if j < 0 else j + 1; continue
        if c == '$': j = t.find('$', i + 1); i = n if j < 0 else j + 1; out.append((None, st[-1][0], st[-1][1], i)); continue
        if t.startswith('\\(', i): j = t.find('\\)', i); i = n if j < 0 else j + 2; out.append((None, st[-1][0], st[-1][1], i)); continue
        if t.startswith('\\[', i): j = t.find('\\]', i); i = n if j < 0 else j + 2; out.append((None, st[-1][0], st[-1][1], i)); continue
        m = re.compile(r'\\begin\{(equation|align|gather|multline|displaymath|array|tabular|tikzpicture|picture|flalign)(\*?)\}').match(t, i)
        if m: j = t.find('\\end{%s%s}' % (m[1], m[2]), i); i = n if j < 0 else j + 6 + len(m[1] + m[2]); out.append((None, st[-1][0], st[-1][1], i)); continue
        if c == '\\':
            m = re.compile(r'\\([A-Za-z]+)\*?').match(t, i)
            if not m: i += 2; continue
            i = m.end(); k = m[1]
            if k in EM or k in ('textbf', 'textrm', 'textup', 'textsc', 'mbox', 'text', 'textnormal'):
                q = re.compile(r'\s*(?:\[[^\]]*\])?\s*\{').match(t, i)
                if q: st.append((1 if k in EM else (2 if k == 'textbf' else st[-1][0] if k in ('mbox', 'text', 'textsc') else 0), st[-1][1], k)); i = q.end()
                continue
            if k in NOTE:
                a = NOTE[k]; q = re.compile(r'(?:\s*\[[^\]]*\])?' + r'\s*\{(?:[^{}]|\{(?:[^{}]|\{[^{}]*\})*\})*\}' * (a - 1) + r'\s*\{').match(t, i)
                if q: st.append((0, 1, k)); i = q.end()
                continue
            if k in SKIP1:
                q = re.compile(r'(?:\s*\[[^\]]*\])?(?:\s*\{(?:[^{}]|\{(?:[^{}]|\{[^{}]*\})*\})*\})').match(t, i)
                if q and k not in ('hyperlink', 'textcolor'): i = q.end()
                elif q: i = q.end()
            elif k.startswith('src') or k in ('Go',):
                q = re.compile(r'\s*(?:\[[^\]]*\])?\s*\{(?:[^{}]|\{(?:[^{}]|\{[^{}]*\})*\})*\}(?=\s*\{)').match(t, i)
                if k.startswith('srcnumdisplay') or k.startswith('srcdisplay'):
                    while True:
                        q = re.compile(r'\s*(?:\[[^\]]*\]|\{(?:[^{}]|\{(?:[^{}]|\{(?:[^{}]|\{(?:[^{}]|\{[^{}]*\})*\})*\})*\})*\})').match(t, i)
                        if not q: break
                        i = q.end()
                    out.append((None, st[-1][0], st[-1][1], i))
            continue
        if c == '{': st.append((st[-1][0], st[-1][1], '{')); i += 1; continue
        if c == '}':
            if len(st) > 1: st.pop()
            i += 1; continue
        m = re.compile(r"[A-Za-zÄÖÜäöüßéèáàâêîôûçëïùúóíñœæÀÂÇÉÈÊËÎÏÔÛÙŒÆ]+(?:-[a-zäöüßA-Z][A-Za-zÄÖÜäöüßéèáàâêîôûçëïùúóíñœæÀÂÇÉÈÊËÎÏÔÛÙŒÆ]+)*").match(t, i)
        if m: out.append((m[0], st[-1][0], st[-1][1], i)); i = m.end(); continue
        i += 1
    return out
PL = str.maketrans('éèêëáàâíîïóôúùûçñ', 'eeeeaaaiiioouuucn')
def norm(w): return re.sub(r'[^a-z]', '', w.lower().replace('ä', 'a').replace('ö', 'o').replace('ü', 'u').replace('ß', 'b').translate(PL).replace('8', 'b').replace('1', 'l').replace('0', 'o'))
TAN = {a: math.tan(math.radians(a)) for a in range(-8, 27)}
def slant(ink):
    ys, xs = np.nonzero(ink); h, w = ink.shape
    if len(ys) < 40: return None
    best = None; d = (h - ys)
    for a in range(-8, 27):
        x = np.rint(xs - d * TAN[a]).astype(int); x -= x.min(); c = np.bincount(x).astype(float); s = (c * c).sum()
        if best is None or s > best[0]: best = (s, a)
    x = xs - xs.min(); s0 = (np.bincount(x).astype(float) ** 2).sum(); return best[1], best[0] / s0
def gaps(ink, nl):
    """median gap between the letters over the height of the small letters"""
    col = ink.any(0); xs = np.nonzero(col)[0]
    if len(xs) < 3: return 0
    g = np.diff(xs); g = g[g > 1] - 1; h = ink.shape[0]
    if nl < 3: return 0
    g = np.sort(g)[::-1][:nl - 1]; g = np.concatenate([g, np.zeros(max(0, nl - 1 - len(g)))]); return float(np.median(g)) / h
def page(job):
    img, tsv = job; im = cv2.imdecode(np.fromfile(img, np.uint8), 0); T, _ = cv2.threshold(im, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU); ink = im < min(max(T, 90), 190); W = []
    for l in open(tsv, encoding='utf8', errors='replace').read().split('\n')[1:]:
        f = l.rstrip('\r').split('\t')
        if len(f) < 12 or f[0] != '5': continue
        x, y, w, h = map(int, f[6:10]); t = f[11].strip()
        if h < 8 or w < 5 or h > .1 * im.shape[0]: continue
        W.append([tuple(map(int, f[2:5])), x, y, w, h, t])
    L = collections.OrderedDict()
    for w in W: L.setdefault(w[0], []).append(w)
    out = []; carry = None
    for k, ws in L.items():
        # letters of a spaced word that were read as single words are put together
        ws.sort(key=lambda q: q[1]); g = []; hm = np.median([q[4] for q in ws])
        for q in ws:
            n = len(norm(q[5]))
            if g and n <= 2 and g[-1][6] and q[1] - g[-1][1] - g[-1][3] < .55 * hm and n: p = g[-1]; p[5] += q[5]; y0 = min(p[2], q[2]); y1 = max(p[2] + p[4], q[2] + q[4]); p[3] = q[1] + q[3] - p[1]; p[2] = y0; p[4] = y1 - y0; p[7] += 1
            else: g.append(q[:6] + [n <= 2 and n > 0, 1])
        for q in g:
            t = q[5]; n = len(norm(t)); x, y, w, h = q[1:5]; c = ink[y:y + h, x:x + w]; s = slant(c) if n >= 2 and c.size else None; out.append([t, n, s[0] if s else None, round(s[1], 3) if s else None, round(gaps(c, n), 3) if n > 2 else 0, x, y, w, h, q[7]])
    # words parted at the end of a line
    R = []; i = 0
    while i < len(out):
        a = out[i]
        if re.search(r'[-‐‑—–=]$', a[0]) and a[1] >= 1 and i + 1 < len(out) and out[i + 1][1] >= 2 and out[i + 1][6] > a[6]:
            b = out[i + 1]; big = a if a[1] >= b[1] else b; R.append([a[0].rstrip('-‐‑—–=') + b[0], a[1] + b[1]] + big[2:]); i += 2
        else: R.append(a); i += 1
    return R
def align(A, B):
    """pairs of indices of like words, in order"""
    a = [norm(x) or '#%d' % i for i, x in enumerate(A)]; b = [norm(x) or '@%d' % i for i, x in enumerate(B)]; out = []
    def fill(i0, i1, j0, j1):
        n, m = i1 - i0, j1 - j0
        if not n or not m or n * m > 40000: return
        S = [[0] * (m + 1) for _ in range(n + 1)]; Q = {}
        for i in range(n):
            for j in range(m):
                p, q = a[i0 + i], b[j0 + j]; r = 0
                if abs(len(p) - len(q)) <= max(2, len(p) // 3) and p[:1] not in '#@' and q[:1] not in '#@': r = difflib.SequenceMatcher(None, p, q, autojunk=False).ratio()
                Q[i, j] = r if r >= .62 else -1; S[i + 1][j + 1] = max(S[i][j + 1], S[i + 1][j], S[i][j] + Q[i, j])
        i, j = n, m; z = []
        while i and j:
            if Q[i - 1, j - 1] > 0 and abs(S[i][j] - S[i - 1][j - 1] - Q[i - 1, j - 1]) < 1e-9: z.append((i0 + i - 1, j0 + j - 1)); i -= 1; j -= 1
            elif S[i - 1][j] >= S[i][j - 1]: i -= 1
            else: j -= 1
        out.extend(reversed(z))
    for t, i0, i1, j0, j1 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
        if t == 'equal': out.extend(zip(range(i0, i1), range(j0, j1)))
        else: fill(i0, i1, j0, j1)
    return sorted(out)
def main():
    C = json.load(open(sys.argv[1], encoding='utf8')); only = sys.argv[2:]; g = open(C['text'], encoding='utf8').read(); P = json.load(open(C['pages'], encoding='utf8')); st = [(m[1], m.start()) for m in re.finditer(C['start'], g)]; os.makedirs(C['out'], exist_ok=True); D = []; ALL = {}
    with ProcessPoolExecutor(6) as ex:
        for k, (u, a) in enumerate(st):
            U = C['unit'] % int(u)
            if (only and U not in only) or U not in P: continue
            t = g[a:st[k + 1][1] if k + 1 < len(st) else len(g)]; F = [(m.start(), m.end(), int(m.groups()[-1])) for m in re.finditer(C['page'], t)]; jobs = []; rows = []
            for q, (s, e, n) in enumerate(F):
                r = next((x for x in P[U] if x['printed'] == n), None); f = C['tsv'] + '/%s/%03d.tsv' % (U, n)
                if r is None or not os.path.exists(f): continue
                z = F[q + 1][0] if q + 1 < len(F) else len(t); jobs.append((C['root'] + '/' + r['file'].replace('\\', '/'), f)); rows.append((n, a + e, t[e:z]))
            # emphasis that runs over a page: the state at the beginning of the page
            allw = words(t); res = list(ex.map(page, jobs)); M = []
            for (n, off, tx), W in zip(rows, res):
                lo, hi = off - a, off - a + len(tx); T = [w for w in allw if lo <= w[3] < hi]; T = [w for w in T if w[0] and not w[2]] + [w for w in T if w[0] and w[2]]; prs = align([w[0] for w in T], [w[0] for w in W])
                for i, j in prs: M.append(dict(u=U, p=n, w=T[i][0], em=T[i][1], note=T[i][2], pos=a + T[i][3], n=W[j][1], a=W[j][2], r=W[j][3], g=W[j][4], box=W[j][5:9], k=W[j][9], i=i))
            ALL[U] = M
            V = [m for m in M if m['n'] >= 4 and m['a'] is not None]; e1 = [m['a'] for m in V if m['em'] == 1]; e0 = [m['a'] for m in V if m['em'] == 0]
            print(U, 'pages', len(rows), 'words matched', len(M), 'of', sum(1 for w in allw if w[0]), '| marked: angle median', np.median(e1) if e1 else None, 'n', len(e1), '| plain: median', np.median(e0) if e0 else None, 'n', len(e0), '| gap marked/plain %.2f %.2f' % (np.median([m['g'] for m in V if m['em'] == 1] or [0]), np.median([m['g'] for m in V if m['em'] == 0] or [0])), flush=True)
    json.dump(ALL, open(C['out'] + '/words.json', 'w', encoding='utf8'), ensure_ascii=False)
if __name__ == '__main__': main()
