"""tworead.py: our text of a book against two machine readings of its pages, word by word. Where both read something else, and the same thing, our text is probably wrong. Claude Opus 5.6 at effort max, 23 Dec 2026.
   python -B -X utf8 tworead.py CONF.json [UNIT ...] [--all]        with the settings file of typeface.py (without -I: OpenCV) -> OUT/two.json and a list
The first reading is Tesseract's, in the folder "tsv" of the settings. The second is one of these two:
   "djvu": the file ..._djvu.xml that the Internet Archive keeps beside a scan (a path, or {UNIT: path}); which of its pages is which, the program finds from the words ("leaf" in pages.json, counted from 1, overrules it)
   "tsv2": a second folder with Tesseract's readings, best of another copy of the book
Neither reading is good, and each alone gives thousands of differences; but their mistakes are not the same, so the places where they agree against us are few enough to look at one by one (wstrip.py). Kinds:
   OTHER  our word | first reading | second reading        both read another word (umlauts, accents, ß and capitals are left out of the comparison)
   EXTRA  a word of ours that neither has                  LACK  words that both have and we do not
   SIGN   the second reading has an umlaut or accent where we have none, or the reverse, and the first does not bear us out; listed when the second reading knows these letters at all
Formulas are not compared, and neither are full stops and commas. --all lists besides every word of four letters or more that neither reading confirms."""
import re, json, html, sys, os, difflib, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import typeface as F
SG = 'äöüéèêëáàâíîïóôúùûçñ'; FR = str.maketrans(SG, 'aoueeeeaaaiiioouuucn')
def lo(w): return w.lower().replace('ß', 'ss').replace('œ', 'oe').replace('æ', 'ae')
FS = False                                # settings "fs": true where the print sets ß as long s and s, which a machine reads as fs
def nm(w): w = re.sub(r'[^a-z]', '', lo(w).translate(FR)); return w.replace('fs', 'ss') if FS else w
def acc(w): return re.sub('[^a-z%s]' % SG, '', lo(w))
def where(w): return [c in SG for c in w]
def parts(w): return [x for x in re.split("(?<=[A-Za-z])['’‘´`](?=[A-Za-zÀ-ÿ])", w) if x]                                        # l'espace: two words, as in the text
def bent(w, v):
    """v is w with nothing wrong but the letters that carry a sign (ü read as ii, ti, li ...)"""
    w = acc(w); return w != nm(w) and re.fullmatch(''.join('[a-z]{0,3}' if c in SG else c for c in w), v) is not None
def glued(w, v): return v.endswith(w) and v[:-len(w)] in ('l', 'd', 'n', 's', 'm', 't', 'c', 'j', 'qu', 'jusqu', 'lorsqu', 'puisqu')        # the apostrophe was not read
def tes(f):
    """the words of a page as Tesseract read them; parts of a word at the end of a line are put together"""
    out = []
    if not os.path.exists(f): return None
    for l in open(f, encoding='utf8', errors='replace').read().split('\n')[1:]:
        f = l.rstrip('\r').split('\t')
        if len(f) < 12 or f[0] != '5' or not f[11].strip(): continue
        k = tuple(f[2:5]); w = f[11].strip()
        if out and out[-1][1] != k and re.search(r'[-‐¬]$', out[-1][0]) and len(out[-1][0]) > 2: out[-1] = [out[-1][0][:-1] + w, k]
        else: out.append([w, k])
    return [w for w, _ in out]
def djvu(f):
    out = []
    for X in open(f, encoding='utf8', errors='replace').read().split('<OBJECT ')[1:]:
        W = []
        for l in re.findall(r'<LINE>(.*?)</LINE>', X, re.S):
            for k, w in enumerate(html.unescape(w) for w in re.findall(r'<WORD[^>]*>([^<]*)</WORD>', l)):
                if k == 0 and W and re.search(r'[-¬]$', W[-1]) and len(W[-1]) > 2: W[-1] = W[-1][:-1] + w
                else: W.append(w)
        out.append(W)
    return out
def leaves(T, D):
    """for every page of ours the page of the machine reading that shares the most words, in rising order"""
    bag = [collections.Counter(x for x in map(nm, w) if len(x) > 3) for w in D]; idf = collections.Counter(x for b in bag for x in b); N = len(bag); S = []
    for w in T:
        c = collections.Counter(x for x in map(nm, w) if len(x) > 3); S.append([sum(min(v, b[x]) / idf[x] for x, v in c.items() if x in b) for b in bag])
    best = [[0.0] * (N + 1)]; way = []                                                     # best sum with rising page numbers
    for s in S:
        p = best[-1]; r = [0.0] * (N + 1); q = [0] * (N + 1)
        for j in range(1, N + 1):
            a, b = p[j - 1] + s[j - 1], r[j - 1]
            r[j], q[j] = (a, 1) if a >= b else (b, 0)
            if p[j] > r[j]: r[j], q[j] = p[j], 2
        best.append(r); way.append(q)
    out = [None] * len(S); j = N
    for i in range(len(S) - 1, -1, -1):
        while way[i][j] == 0 and j > 0: j -= 1
        if way[i][j] == 1: out[i] = j if S[i][j - 1] > 0 else None; j -= 1
    return out
def against(a, src):
    """what the reading src has for every word of a: {place: word, '' missing, None not to be told} and the words it has besides {place: [words]}"""
    raw = [x for w in src for x in parts(w) if nm(x)]; b = [nm(w) for w in raw]; got = {}; ins = {}; full = {}
    for tag, i0, i1, j0, j1 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
        if tag == 'equal':
            for k in range(i1 - i0): got[i0 + k] = b[j0 + k]; full[i0 + k] = acc(raw[j0 + k])
        elif tag == 'insert': ins[i0] = b[j0:j1]
        elif tag == 'delete':
            for k in range(i0, i1): got[k] = ''
        else:
            A, O = a[i0:i1], b[j0:j1]
            if ''.join(A) == ''.join(O):
                for k in range(i0, i1): got[k] = a[k]
                continue
            pr = dict(F.align(A, O)) if len(A) * len(O) < 4000 else {}
            for i, j in pr.items(): got[i0 + i] = O[j]
            for k in range(len(A)): got.setdefault(i0 + k, None)
            left = [O[j] for j in range(len(O)) if j not in pr.values()]
            if left: ins.setdefault(i0, []).extend(left)
    return got, ins, full
def main():
    arg = [x for x in sys.argv[1:] if not x.startswith('--')]; C = json.load(open(arg[0], encoding='utf8')); global FS; FS = C.get('fs', False); only = arg[1:]; t = open(C['text'], encoding='utf8').read(); P = json.load(open(C['pages'], encoding='utf8')); st = [(m[1], m.start()) for m in re.finditer(C['start'], t)]
    n = collections.Counter(); out = []; rest = []; DJ = {}; sign = []; know = [0, 0]; VOC = collections.Counter(nm(w[0]) for w in F.words(t) if w[0])
    for k, (u, a0) in enumerate(st):
        U = C['unit'] % int(u)
        if (only and U not in only) or U not in P: continue
        z0 = st[k + 1][1] if k + 1 < len(st) else len(t); Q = [(m.start() + a0, m.end() + a0, int(m.groups()[-1])) for m in re.finditer(C['page'], t[a0:z0])]; WD = [(w[0], w[1], w[2], w[3] + a0) for w in F.words(t[a0:z0]) if w[0]]; XP = {x['printed']: x for x in P[U]}; pages = []
        for q, (s, e, p) in enumerate(Q):
            if p not in XP: continue
            z = Q[q + 1][0] if q + 1 < len(Q) else z0; T = [w for w in WD if e <= w[3] < z]; tex = {nm(x) for x in re.findall(r'[^\W\d_]+', t[max(a0, s - 400):z + 400])}; pages.append((p, [w for w in T if not w[2]] + [w for w in T if w[2]], e, tex))
        one = [tes(C['tsv'] + '/%s/%03d.tsv' % (U, p)) for p, *_ in pages]
        if 'djvu' in C:
            f = C['djvu'] if isinstance(C['djvu'], str) else C['djvu'].get(U)
            if not f: continue
            D = DJ.setdefault(f, None) or djvu(f); DJ[f] = D; L = leaves([[w[0] for w in T] for _, T, *_ in pages], D); two = []
            for (p, *_), j in zip(pages, L): j = XP[p].get('leaf', j); two.append(D[j - 1] if j else None)
        else: two = [tes(C['tsv2'] + '/%s/%03d.tsv' % (U, p)) for p, *_ in pages]
        for (p, T, e, tex), x, y in zip(pages, one, two):
            if not x or not y: n['pages without two readings'] += 1; continue
            a = [nm(w[0]) for w in T]; R = [against(a, x), against(a, y)]; good = 0
            for i, w in enumerate(a):
                if not w: continue
                v1, v2 = R[0][0].get(i), R[1][0].get(i); n['words'] += 1; n['confirmed by one reading'] += v1 == w or v2 == w; n['confirmed by both'] += v1 == w and v2 == w; good += v2 == w
                if v2 == w and i in R[1][2]:
                    f0, f1, f2 = acc(T[i][0]), R[0][2].get(i), R[1][2][i]; know[0] += f0 != w; know[1] += f0 != w and where(f2) == where(f0)
                    if len(w) > 2 and where(f2) != where(f0) and (f1 is None or where(f1) != where(f0)) and not (f0 != w and v1 and bent(f0, v1)): sign.append(('SIGN', U, p, T[i][0], f1 or v1 or '', f2, T[i][3]))
                if v1 == w or v2 == w: continue
                if v1 and v2 and (bent(T[i][0], v1) and bent(T[i][0], v2) or glued(w, v1) and glued(w, v2)): n['confirmed but for umlauts, accents, apostrophes'] += 1; continue
                if v1 and v2 and i == 0 and w.endswith(v1) and w.endswith(v2): n['parted by the end of the page'] += 1; continue
                if len(w) > 3: rest.append((U, p, T[i][0], v1 or '', v2 or '', T[i][3]))
                if v1 and v2:
                    r = difflib.SequenceMatcher(None, v1, v2).ratio(); r1 = max(difflib.SequenceMatcher(None, w, v1).ratio(), difflib.SequenceMatcher(None, w, v2).ratio())
                    if v1 == v2 or r > r1 + .02: out.append(('OTHER', U, p, T[i][0], v1, v2, T[i][3]))
                elif v1 == '' and v2 == '': out.append(('EXTRA', U, p, T[i][0], '', '', T[i][3]))
            if len(a) > 150 and good < .5 * len(a): print('!', U, p, 'the second reading fits badly:', good, 'of', len(a), 'words; is it the right page?')
            seen = set()
            for i in sorted(set(R[0][1]) | set(R[1][1])):
                near = [set(sum((r[1].get(i + d, []) for d in (-1, 0, 1)), [])) for r in R]; c = {w for w in near[0] & near[1] if len(w) > 1 and w not in tex}                      # words in formulas and titles are in the file
                c = {w for w in c if (i, w) not in seen and (VOC[w] > 1 or len(w) > 4)}; seen |= {(i + d, w) for w in c for d in (0, 1, 2)}
                if i <= 2 and len(c) < 9: n['running heads left out'] += bool(c); continue                                         # words above the first line of the page
                if c and (R[0][1].get(i) or R[1][1].get(i)): out.append(('LACK', U, p, ' '.join(sorted(c)), '', '', T[min(i, len(T) - 1)][3] if T else e))
    if know[1] > .5 * know[0]: out += sign
    print(dict(n), '| umlauts and accents of ours that the second reading has too: %d of %d' % tuple(know[::-1])); print(len(out), 'places:', dict(collections.Counter(o[0] for o in out)), '|', len(rest), 'words of four letters or more that neither reading confirms'); json.dump(out, open(C['out'] + '/two.json', 'w', encoding='utf8'), ensure_ascii=False)
    for k, U, p, w, v1, v2, pos in out + ([('REST',) + r for r in rest] if '--all' in sys.argv else []): print(k, U, p, w, '|', v1, '|', v2, '|', re.sub(r'\s+', ' ', t[max(0, pos - 40):pos] + '<' + t[pos:pos + 45]))
if __name__ == '__main__': main()
