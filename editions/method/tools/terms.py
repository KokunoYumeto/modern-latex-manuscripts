"""terms.py BOOK [MIN]: which English words stand for which German words in the edition now (Dice over the pairs). After Riemann's terms.py. Claude Opus 5.6 at effort max, 23 Dec 2026."""
import sys, re, collections
A = sys.argv[1:]; sys.argv = ['rv']; sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__))); import rv
B = rv.Book(A[0]); lo = int(A[1]) if len(A) > 1 else 10
SG = set('der die das den dem des ein eine einer eines einem einen und oder aber wenn dass daß so ist sind war wird werden durch von vom zu zum zur in im auf aus an am bei mit nach für über unter zwischen man wir ich es er sie ihr ihre sich nicht nur auch noch schon nun also daher hier diese dieser dieses diesen diesem welche welcher welches welchen welchem als wie bis um vor ohne kann können muss hat haben sein seine hieraus daraus dann da wo alle allen aller jeder jede jedes einander beiden zwei drei gleich je durchaus derselben dieselbe dieselben desselben demselben denselben'.split())
SE = set('the of and to in is a that by which for be are with as this from an at it one on or these its has have not if can will may we i was were been all any then thus hence so also only each other both same into between their there such than when where but must would upon two three first more no now follows'.split())
def stem(w):
    w = w.lower().replace('ß', 'ss')
    for e in ('enen', 'ungen', 'eren', 'en', 'er', 'es', 'em', 'e', 'n', 's'):
        if w.endswith(e) and len(w) - len(e) >= 4: return w[:-len(e)] if e != 'ungen' else w[:-2]
    return w
G = collections.defaultdict(set); H = collections.defaultdict(set); show = {}
for x in B.items():
    a, b = B.prose(x.o, True), B.prose(x.e, True)
    for w in re.findall(r'[A-Za-zÄÖÜäöüß]{4,}', a):
        if w.lower() not in SG: G[stem(w)].add(x.id); show.setdefault(stem(w), collections.Counter())[w] += 1
    e = [w.lower() for w in re.findall(r"[A-Za-z][A-Za-z'’-]+", b)]
    for n in (1, 2, 3):
        for i in range(len(e) - n + 1):
            g = e[i:i + n]
            if g[0] in SE or g[-1] in SE: continue
            H[' '.join(g)].add(x.id)
H = {k: v for k, v in H.items() if len(v) >= 3}; inv = collections.defaultdict(list)
for k, v in H.items():
    for i in v: inv[i].append(k)
for g, s in sorted(G.items(), key=lambda q: -len(q[1])):
    w = show[g].most_common(1)[0][0]
    if len(s) < lo: continue
    C = collections.Counter()
    for i in s: C.update(inv[i])
    T = sorted(((2 * c / (len(s) + len(H[e])), e) for e, c in C.items() if c >= 3), reverse=True)[:4]
    print('%s (%d): %s' % (w, len(s), ', '.join('%s %.2f' % (e, d) for d, e in T)))
