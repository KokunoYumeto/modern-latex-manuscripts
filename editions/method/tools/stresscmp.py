"""stresscmp.py BOOK [-a] [-r]: compares the stressed words of every paragraph in the original with those in the new English, after take.py BOOK put. A stressed name (its stem stands plain in the English paragraph) counts as no stress. Prints the paragraphs in which the number of stressed phrases differs, with both lists; -a prints also those where only the length differs; -r compares instead the blocks that keep their older English. Claude Opus 5.6 at effort max, 23 Dec 2026."""
import sys, re, io, contextlib
NAME = sys.argv[1]; sys.path[:0] = [__import__('os').path.dirname(__import__('os').path.abspath(__file__))]; A = '-a' in sys.argv; REST = '-r' in sys.argv; sys.argv = ['x']; import take
T = take.Take(NAME); keep = {}; T.frame = lambda fr: keep.update({x.id: b for x, rx, q, b in fr})
with contextlib.redirect_stdout(io.StringIO()): T.put()
X = {x.id: x for x in T.B.items()}
def grp(s, i):
    n = 0
    while i < len(s):
        if s[i] == '\\': i += 2; continue
        n += (s[i] == '{') - (s[i] == '}'); i += 1
        if not n: return i
    return len(s)
RX = re.compile(r'\\(%s)\{' % '|'.join(T.B.c.get('stress', ['emph', 'srcspaced', 'textit', 'srcspacedit'])))                        # book.json, "stress": the commands for stressed words in the two files
def st(t):
    out = []; i = 0; rest = []
    while True:
        m = RX.search(t, i)
        if not m: break
        j = grp(t, m.end() - 1); rest.append(t[i:m.start()]); out.append(' '.join(t[m.end():j - 1].split())); i = j
    return out, ' '.join(rest + [t[i:]])
def plain(s): return re.sub(r'\\[A-Za-z]+\*?|[{}~]', ' ', re.sub(r'\$[^$]*\$|\\\(.*?\\\)', ' ', s, flags=re.S))
def stems(s): return [re.sub(r'(schen|sche|scher|sches|s)$', '', w) for w in re.findall(r'[A-Za-zÄÖÜäöüßéë]+', plain(s)) if len(w) > 3]
def isname(s, rest):
    w = stems(s); return bool(w) and all(re.match(r'[A-ZÄÖÜ]', x) for x in w) and all(re.search(r'\b%s' % re.escape(x[:6].replace('ß', 'ss')), rest.replace('ß', 'ss')) for x in w)
def words(s): return len(re.findall(r'[A-Za-zÄÖÜäöüß]+', re.sub(r'\\[A-Za-z]+\*?|[{}]', ' ', re.sub(r'\$[^$]*\$|\\\(.*?\\\)', ' x ', s, flags=re.S))))
if REST: keep = {x.id: x.e for x in T.B.items() if x.id not in keep}
n = 0
for p, new in keep.items():
    e, rest = st(new); d = [s for s in st(X[p].o)[0] if not isname(s, rest)]; dw = sum(map(words, d)); ew = sum(map(words, e))
    if len(e) != len(d) or A and not .5 * dw - 2 <= ew <= 1.9 * dw + 3:
        n += 1; print('P%04d unit %s (%d/%d)\n   original %s\n   English  %s' % (p, X[p].key, len(d), len(e), ' | '.join(s[:80] for s in d), ' | '.join(s[:80] for s in e)))
print(n, 'of', len(keep))
