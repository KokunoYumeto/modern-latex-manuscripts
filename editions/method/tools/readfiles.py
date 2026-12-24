# -*- coding: utf-8 -*-
"""readfiles.py: the new English beside the original, for the readers. Claude Opus 5.6 at effort max, 23 Dec 2026.
   python -I -B -X utf8 readfiles.py BOOK write [N]    read/read_1.txt ... read_N.txt, with planted changes of meaning (key: checks/plant_key.json, not for the readers)
   python -I -B -X utf8 readfiles.py BOOK write 'E01-E17 E18-E25,E27 E26 E37a E37b,E38'   the same with the parts named by hand: papers, ranges of papers, a and b for the two halves of a long one
   python -I -B -X utf8 readfiles.py BOOK rest FILE.json K [PLANTS]   the paragraphs whose numbers stand in FILE.json into read/read_K.txt (a second batch), key: checks/plant_key_K.json
   python -I -B -X utf8 readfiles.py BOOK score [KEYFILE]   which planted changes the rows in read/rows_K.tsv found"""
import sys, re, json, random, os
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__))); _a = sys.argv; sys.argv = ['x']; import rv, take; sys.argv = _a
CH = [(r'\bfor every\b', 'for some'), (r'\buniquely ', ''), (r'\bat most\b', 'at least'), (r'\bat least\b', 'at most'), (r'\binfinitely many\b', 'finitely many'), (r'\bpositive\b', 'negative'), (r'\bonly\b ', ''), (r'\bnot\b ', ''), (r'\bnever\b', 'rarely'), (r'\balways\b', 'often'),
      (r'\bfinite\b', 'infinite'), (r'\bif and only if\b', 'if'), (r'\bcontinuous\b', 'discontinuous'), (r'\bbefore\b', 'after'), (r'\bgreater\b', 'smaller'), (r'\bconstant\b', 'variable'), (r'\bseems to\b', 'is known to'), (r'\bwithout\b', 'with'),
      (r'\barbitrary\b', 'fixed'), (r'\bfirst\b', 'second'), (r'\bnecessary\b', 'sufficient'), (r'\bcan be\b', 'must be'), (r'\bmany\b', 'few'), (r'\bearlier\b', 'later'), (r'\bintegral\b', 'rational'), (r'\bdifferent\b', 'equal'), (r'\blinearly independent\b', 'linearly dependent'), (r'\bdivisible by\b', 'a divisor of'), (r'\bproper ', ''), (r'\birreducible\b', 'reducible'), (r'\bleft\b', 'right'), (r'\bconversely\b', 'accordingly'), (r'\bprime ideals?\b', 'primary ideal')]
def named(T, spec):
    """parts named by hand"""
    keys = []; [keys.append(x.key) for x in T.S if x.key not in keys]; out = []
    for part in spec.split():
        L = []
        for q in part.split(','):
            if '-' in q: a, b = q.split('-'); L += [x for k in keys[keys.index(a):keys.index(b) + 1] for x in T.S if x.key == k]; continue
            h = q[-1] if q[-1] in 'ab' and q not in keys else ''; X = [x for x in T.S if x.key == (q[:-1] if h else q)]; assert X, q
            if h:
                tot = sum(T.R.nw(x) for x in X); w = 0; cut = len(X)
                for i, x in enumerate(X):
                    if w >= tot / 2: cut = i; break
                    w += T.R.nw(x)
                X = X[:cut] if h == 'a' else X[cut:]
            L += X
        out.append(L)
    got = [x.id for L in out for x in L]; assert len(got) == len(set(got)) == len(T.S), (len(got), len(set(got)), len(T.S)); return out
def sets(T, n):
    S = T.S; tot = sum(T.R.nw(x) for x in S); out = [[]]; w = 0
    for x in S:
        if w >= tot / n and len(out) < n: out.append([]); w = 0
        out[-1].append(x); w += T.R.nw(x)
    return out
if __name__ == '__main__':
    T = take.Take(sys.argv[1]); d = T.d; C = T.C; os.makedirs(d + 'read', exist_ok=True)
    if sys.argv[2] in ('write', 'rest'):
        rest = sys.argv[2] == 'rest'; N = T.N; key = {}
        if rest: ids = set(json.load(open(sys.argv[3]))); K0 = int(sys.argv[4]); plants = int(sys.argv[5]) if len(sys.argv) > 5 else 7; rng = random.Random(1907); parts = [(K0, [x for x in T.S if x.id in ids])]
        else: q = sys.argv[3] if len(sys.argv) > 3 else '6'; plants = 7; rng = random.Random(1882); parts = list(enumerate(sets(T, int(q)) if q.isdigit() else named(T, q), 1))
        for k, L in parts:
            t = ''; cand = []; last = None
            for x in L:
                e = N.get((x.id, 0))
                if e is None: continue
                blank = list(e)
                for q in T.B.scan(e):
                    if q.k == 'inl': blank[q.a:q.b] = ' ' * (q.b - q.a)
                s = ''.join(blank)
                for a, b in CH:
                    for m in re.finditer(a, s): cand.append((x.id, m.start(), m.end(), b, a, x.pw))
            rng.shuffle(cand); P = {}; used = set()
            for i, s, z, b, a, w in cand:
                if len(P) >= plants: break
                if i in P or a in used or w < (18 if rest else 40): continue
                P[i] = (s, z, b); used.add(a)
            key[k] = []
            for x in L:
                e = N.get((x.id, 0)); I = C.item(x)
                if e is None: continue
                if x.key != last: last = x.key; t += '\n######## Paper %s: %s\n' % (x.key, T.R.title.get(x.key, ''))
                if x.id in P: s, z, b = P[x.id]; key[k].append(dict(p=x.id, old=e[s:z], new=b, ctx=e[max(0, s - 50):z + 50])); e = e[:s] + b + e[z:]
                t += '\n[P%04d]\nO: %s\nE: %s\n' % (x.id, I.show, e)
                for q in I.notes:
                    if (x.id, q[0]) in N and C.words(q[2]) >= 1: t += 'O.N%d: %s\nE.N%d: %s\n' % (q[0], q[1], q[0], N[x.id, q[0]])
            open(d + 'read/read_%d.txt' % k, 'w', encoding='utf8', newline='\n').write(t); print(k, len(L), 'paragraphs', sum(T.R.nw(x) for x in L), 'words', len(t) // 1000, 'KB', L[0].key, '-', L[-1].key, 'planted', len(key[k]))
        json.dump(key, open(d + 'checks/plant_key%s.json' % ('_%d' % K0 if rest else ''), 'w', encoding='utf8'), ensure_ascii=False, indent=0)
    if sys.argv[2] == 'score':
        K = json.load(open(d + 'checks/' + (sys.argv[3] if len(sys.argv) > 3 else 'plant_key.json'), encoding='utf8')); tot = hit = 0
        for k, L in K.items():
            try: R = [l.split('\t') for l in open(d + 'read/rows_%s.tsv' % k, encoding='utf8').read().split('\n') if l.count('\t') >= 3]
            except FileNotFoundError: continue
            for q in L:
                f = [r for r in R if int(re.sub(r'\D', '', r[0].split('.')[0]) or 0) == q['p'] and r[1] == 'meaning']; tot += 1; hit += bool(f); print(k, 'P%04d' % q['p'], 'FOUND' if f else 'missed', repr(q['old']), '->', repr(q['new']), '|', q['ctx'][:100] if not f else f[0][2][:60])
        print(hit, 'of', tot)
