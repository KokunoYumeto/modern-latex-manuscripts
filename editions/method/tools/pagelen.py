# -*- coding: utf-8 -*-
"""pagelen.py BOOK: the words of every printed page in the original and in the English (english/en.tex if it is there, else the older one in base/), cut at the page marks; lists the pages that are much shorter or longer in English than usual.
   A page that is much shorter is looked at before anybody says that everything is translated. Claude Opus 5.6 at effort max, 24 Dec 2026"""
import re, sys, os, statistics
A = sys.argv[1:]; sys.argv = ['rv']; sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__))); import rv
B = rv.Book(A[0]); P = B.c['page'][0]; f = B.dir + 'english/en.tex'; EN = rv.load(f) if os.path.exists(f) else B.te
def words(x): return len(re.findall(r'[A-Za-zÀ-ÿ]{2,}', B.prose(x)))
def pages(t):
    out = {}; u = ''; k = 'head'; i = 0; cut = re.compile(r'\\' + P[0] + r'\{([^{}]*)\}|(?m:' + B.c['unit'] + ')')
    for m in cut.finditer(t):
        out[u, k] = out.get((u, k), '') + t[i:m.start()]; i = m.end()
        if m[1] is not None: k = m[1]
        else: u = m[2]; k = 'head'
    out[u, k] = out.get((u, k), '') + t[i:]; return out
X, E = pages(B.to), pages(EN); print(len(X), len(E), 'pieces; only in one language:', [k for k in X if k not in E] + [k for k in E if k not in X])
W = {k: (words(X[k]), words(E[k])) for k in X if k in E}; big = [k for k in W if W[k][0] >= 40]; med = statistics.median(W[k][1] / W[k][0] for k in big)
print('words', sum(w[0] for w in W.values()), sum(w[1] for w in W.values()), '  usual ratio %.2f over %d pages' % (med, len(big))); L = sorted((W[k][1] / W[k][0] / med, k, W[k]) for k in big)
print('shortest', [(k[0], k[1], w, round(r, 2)) for r, k, w in L[:20]]); print('longest', [(k[0], k[1], w, round(r, 2)) for r, k, w in L[-8:]])
print('small pages with a big difference', [(k, w) for k, w in W.items() if w[0] < 40 and abs(w[0] - w[1]) > 8])
