# -*- coding: utf-8 -*-
"""rv.py: a published translation gets a new voice. One tool for all books (after the Riemann job of 23 December 2026). Claude Opus 5.6 at effort max.

A book is a folder with book.json:
  name, orig, en      the two texts (files in the folder base/)
  lang                language of the original
  unit                regular expression for the line that begins a paper or chapter, the same in both texts; group 1 is its key
  page                [[command, number of arguments, which argument is the page], ...]   marks of the printed pages
  drop                [[command, number of arguments, which argument is the number], ...] marks that are taken out for the translator and put back (examples of the glossary)
  notes               [[command, number of arguments, which argument is the text], ...]   notes at the foot of the page
  disps               [[command, number of arguments], ...]                               commands that set a displayed formula
Blocks are separated by empty lines. The blocks of both languages are paired paper by paper, by their formulas, marks and lengths.
   python -I -B -X utf8 rv.py BOOK pairs [-v]     how well the two texts can be paired
   python -I -B -X utf8 rv.py BOOK fix            writes checks/pairs.json: from now on the paragraphs keep their numbers (run it when the requests go out)"""
import re, json, sys, collections, os
R = os.environ.get('BOOKS', '.').rstrip('/\\') + '/'                       # the folder that holds the folders of the books
ENV = r'gather\*?|align\*?|equation\*?|multline\*?|flalign\*?|alignat\*?|displaymath|eqnarray\*?'
def load(f): return open(f, encoding='utf8', newline='').read().replace('\r\n', '\n')
def end(s, i):
    """s[i] == '{': the index after the matching brace"""
    n = 0; j = i
    while j < len(s):
        c = s[j]
        if c == '\\': j += 2; continue
        if c == '%' and (j == 0 or s[j - 1] != '\\'):
            k = s.find('\n', j); j = len(s) if k < 0 else k; continue
        if c == '{': n += 1
        elif c == '}':
            n -= 1
            if n == 0: return j + 1
        j += 1
    return len(s)
def args(s, i, n):
    """n arguments in braces from s[i] on (an optional one in square brackets is skipped): [(inner start, inner end)], end"""
    out = []; m = re.compile(r'\s*\[[^\]]*\]').match(s, i); i = m.end() if m else i
    while len(out) < n:
        m = re.compile(r'(?:\s|%[^\n]*\n)*').match(s, i); i = m.end()
        if i >= len(s) or s[i] != '{': return None, i
        e = end(s, i); out.append((i + 1, e - 1)); i = e
    return out, i
class T:                                                     # a piece of a text: kind, start, end, key, spans of the arguments
    def __init__(t, k, a, b, key=None, sp=None): t.k, t.a, t.b, t.key, t.sp = k, a, b, key, sp
class Book:
    def __init__(B, name):
        B.dir = R + name + '/'; B.c = json.load(open(B.dir + 'book.json', encoding='utf8')); c = B.c; B.lang = c['lang']
        B.cmd = {}
        for k in ('page', 'drop', 'notes', 'disps'):
            for q in c.get(k, []): B.cmd[q[0]] = (k, q[1], q[2] if len(q) > 2 else None)
        names = sorted(B.cmd, key=len, reverse=True)
        B.rx = re.compile(r'(?<!\\)(?:\\\\)*(?:(?P<d>\\\[)|(?P<e>\\begin\{(?P<n>' + ENV + r')\})|(?P<i>\\\()|(?P<s>\$)' + (r'|(?:\\protect\s*)?\\(?P<c>' + '|'.join(re.escape(x) for x in names) + r')(?![A-Za-z@])' if names else '') + ')')
        B.to, B.te = load(B.dir + 'base/' + c['orig']), load(B.dir + 'base/' + c['en']); B.UO, B.UE = B.units(B.to), B.units(B.te)
    def scan(B, t, i=0):
        """the formulas, notes and marks of a text, in their order (what stands inside a note is not looked into)"""
        out = []
        while True:
            m = B.rx.search(t, i)
            if not m: return out
            if m['d']: a = m.start('d'); z = t.find('\\]', a); z = len(t) if z < 0 else z + 2; out.append(T('disp', a, z))
            elif m['e']: a = m.start('e'); w = '\\end{%s}' % m['n']; z = t.find(w, a); z = len(t) if z < 0 else z + len(w); out.append(T('disp', a, z))
            elif m['i']: a = m.start('i'); z = t.find('\\)', a); z = len(t) if z < 0 else z + 2; out.append(T('inl', a, z))
            elif m['s']:
                a = m.start('s'); j = a + 1
                while j < len(t) and not (t[j] == '$' and t[j - 1] != '\\'): j += 1
                z = min(len(t), j + 1); out.append(T('inl', a, z))
            else:
                w = m['c']; k, n, x = B.cmd[w]; a = m.start('c') - 1; p = re.search(r'\\protect\s*$', t[:a]); sp, z = args(t, m.end('c'), n)
                if sp is None: i = m.end(); continue
                a = p.start() if p else a; key = t[sp[x][0]:sp[x][1]] if x is not None and k != 'notes' else (sp[x] if k == 'notes' else None); out.append(T({'page': 'page', 'drop': 'drop', 'notes': 'note', 'disps': 'disp'}[k], a, z, key, sp))
            i = z
    def units(B, t):
        """[(key, start of the text, blocks, separators)]; the first has the key None and holds what stands before the first paper"""
        L = [m for m in re.finditer(B.c['unit'], t, re.M)]; cut = [0] + [m.start() for m in L] + [len(t)]; U = []
        for n, (a, z) in enumerate(zip(cut, cut[1:])):
            q = re.split(r'(\n[ \t]*\n\s*)', t[a:z]); U.append([L[n - 1][1] if n else None, a, q[0::2], q[1::2]])
        return U
    @staticmethod
    def join(U): return ''.join(''.join(b + s for b, s in zip(u[2], u[3] + [''])) for u in U)
    def norm(B, x): return re.sub(r'\\[,;:! ]|\\displaystyle|\\textstyle|~|\s|\{\}', '', x.strip('$')).replace('\\(', '').replace('\\)', '')
    def feat(B, b):
        if not hasattr(B, '_f'): B._f = {}
        if b in B._f: return B._f[b]
        S = B.scan(b); f = collections.Counter(); nd = 0; nn = 0; pg = []
        for q in S:
            if q.k in ('inl', 'disp'): f[B.norm(b[q.a:q.b])[:80]] += 1; nd += q.k == 'disp'
            elif q.k == 'note': nn += 1; f.update({'N': 1})
            elif q.k == 'page': pg.append(q.key)
        head = bool(re.match(r'\s*(?:\\noindent\s*)?(?:\\(?:section|subsection|chapter|Section|Head|Kopf)\*?\b|\\begin\{center\})', b)); w = B.words(b); B._f[b] = (f, nd, nn, tuple(pg), head, w); return B._f[b]
    def prose(B, b, notes=True):
        """the words of a text without formulas and commands"""
        S = B.scan(b); out = []; i = 0
        for q in S:
            out.append(b[i:q.a]); i = q.b
            if q.k == 'note' and notes: out.append(' ' + B.prose(b[q.key[0]:q.key[1]]) + ' ')
            else: out.append(' ')
        t = ''.join(out + [b[i:]]); t = re.sub(r'\\begin\{(picture|tabular\*?|array|tikzpicture)\}.*?\\end\{\1\}', ' ', t, flags=re.S); t = re.sub(r'\\(?:begin|end)\{[^{}]*\}(?:\[[^\]]*\])?|\\(?:hspace|vspace|Needspace|setlength|setcounter|hyperlink|hypertarget|label|ref|providecommand|renewcommand)\*?(?:\[[^\]]*\])?(?:\{[^{}]*\})?', ' ', t); return re.sub(r'\\[A-Za-z@]+\*?|[{}\\~%]', ' ', t)
    def words(B, b, notes=False): return len(re.findall(r"[A-Za-zÀ-ÿ]{2,}", B.prose(b, notes)))
    def cost(B, X, Y):
        """how badly the blocks X of the original and Y of the English go together: 0 is good"""
        f = collections.Counter(); g = collections.Counter(); a = [B.feat(x) for x in X]; b = [B.feat(y) for y in Y]
        for q in a: f += q[0]
        for q in b: g += q[0]
        n = sum(f.values()) + sum(g.values()); s = 2 * sum((f & g).values()) / n if n else None; w, v = sum(q[5] for q in a), sum(q[5] for q in b); r = abs(w * 1.1 - v) / (max(w * 1.1, v) + 6)
        p, q = sum((x[3] for x in a), ()), sum((x[3] for x in b), ()); c = (.9 * (1 - s) if n else .25) + .6 * r + .5 * (any(x[4] for x in a) != any(x[4] for x in b)) + .35 * (p != q) + .1 * abs(sum(x[1] for x in a) - sum(x[1] for x in b)) + .1 * abs(sum(x[2] for x in a) - sum(x[2] for x in b)); return c
    def pair(B, X, Y):
        """[(blocks of the original, blocks of the English)], in order"""
        n, m = len(X), len(Y); INF = 1e9; D = [[INF] * (m + 1) for _ in range(n + 1)]; K = {}; D[0][0] = 0; band = 14 + abs(n - m)
        for i in range(n + 1):
            for j in range(m + 1):
                if D[i][j] >= INF or abs(i * m / max(1, n) - j) > band: continue
                for a, b, e in ((1, 1, 0), (1, 2, .3), (2, 1, .3), (1, 3, .6), (3, 1, .6), (2, 2, .5), (1, 0, .85), (0, 1, .85)):
                    if i + a > n or j + b > m: continue
                    c = D[i][j] + e + (B.cost(X[i:i + a], Y[j:j + b]) if a and b else 0)
                    if c < D[i + a][j + b] - 1e-9: D[i + a][j + b] = c; K[i + a, j + b] = (i, j)
        P = []; i, j = n, m
        while (i, j) != (0, 0): a, b = K[i, j]; P.append((list(range(a, i)), list(range(b, j)))); i, j = a, b
        return P[::-1]
    def items(B):
        """every pair that has words: Item(unit number, blocks of the original, blocks of the English)"""
        if hasattr(B, '_it'): return B._it
        KE = {u[0]: n for n, u in enumerate(B.UE)}; out = []; f = B.dir + 'checks/pairs.json'
        if os.path.exists(f):                                       # once the requests are out the pairs do not change any more
            KO = {u[0]: n for n, u in enumerate(B.UO)}
            for k, x, y in json.load(open(f, encoding='utf8')): out.append(Item(B, KO[k], KE[k], x, y))
            for i, x in enumerate(out): x.id = i
            B._it = out; return out
        for n, u in enumerate(B.UO):
            if u[0] is None: continue
            v = KE[u[0]]
            for x, y in B.pair(u[2], B.UE[v][2]):
                if x and y: out.append(Item(B, n, v, x, y))
        for i, x in enumerate(out): x.id = i
        B._it = out; return out
class Item:
    def __init__(I, B, uo, ue, x, y):
        I.B, I.uo, I.ue, I.x, I.y = B, uo, ue, x, y; I.key = B.UO[uo][0]; I.o = '\n\n'.join(B.UO[uo][2][i] for i in x); I.e = '\n\n'.join(B.UE[ue][2][i] for i in y)
        I.so, I.se = B.scan(I.o), B.scan(I.e); I.w = B.words(I.o)
    def n(I, k, L=None): return sum(q.k == k for q in (I.so if L is None else L))
    def ratio(I): return I.w / (1 + I.n('inl') + 3 * I.n('disp'))
    def same(I):
        """what the two languages do not have in common"""
        out = []
        for k in ('disp', 'note'):
            if I.n(k) != I.n(k, I.se): out.append('%s %d/%d' % (k, I.n(k), I.n(k, I.se)))
        a, b = [q.key for q in I.so if q.k == 'page'], [q.key for q in I.se if q.k == 'page']
        if a != b: out.append('page %s/%s' % (a, b))
        f = collections.Counter(I.B.norm(I.o[q.a:q.b]) for q in I.so if q.k == 'inl'); g = collections.Counter(I.B.norm(I.e[q.a:q.b]) for q in I.se if q.k == 'inl')
        if f != g: out.append('formulas -%s +%s' % (list((f - g).elements())[:4], list((g - f).elements())[:4]))
        return out
if __name__ == '__main__':
    B = Book(sys.argv[1])
    if sys.argv[2] == 'fix':
        f = B.dir + 'checks/pairs.json'; assert not os.path.exists(f), 'the pairs are fixed already'; os.makedirs(B.dir + 'checks', exist_ok=True); L = [[x.key, x.x, x.y] for x in B.items()]
        open(f, 'w', encoding='utf8', newline='\n').write(json.dumps(L, ensure_ascii=False)); print(len(L), 'pairs fixed')
    if sys.argv[2] == 'pairs':
        assert B.join(B.UO) == B.to and B.join(B.UE) == B.te; print(len(B.UO) - 1, 'units; the blocks give the files back')
        KE = {u[0]: u for u in B.UE}; odd = 0; C = collections.Counter(); tot = 0
        for u in B.UO[1:]:
            P = B.pair(u[2], KE[u[0]][2]); k = collections.Counter('%d:%d' % (len(a), len(b)) for a, b in P); z = {x: n for x, n in k.items() if x != '1:1'}; print(u[0], len(u[2]), len(KE[u[0]][2]), dict(k)) if z else None
            if '-v' in sys.argv:
                for a, b in P:
                    if (len(a), len(b)) != (1, 1): print('     ', a, b, [u[2][i][:70].replace('\n', ' ') for i in a], '|', [KE[u[0]][2][i][:70].replace('\n', ' ') for i in b])
        I = B.items(); W = sum(x.w for x in I); bad = [x for x in I if x.w > 3 and x.same()]; print(len(I), 'pairs', W, 'words;', len(bad), 'with a difference, of which in displays, notes or pages', sum(1 for x in bad if any(not s.startswith('formulas') for s in x.same())))
        for r in (12, 9, 6, 4, 3): S = [x for x in I if x.w >= 25 and x.ratio() >= r]; print('at least', r, 'words for a formula:', len(S), 'paragraphs', sum(x.w for x in S), 'words; with a difference', sum(bool(x.same()) for x in S))
        if '-d' in sys.argv:
            for x in bad[:60]: print(x.key, x.id, x.w, x.same())
