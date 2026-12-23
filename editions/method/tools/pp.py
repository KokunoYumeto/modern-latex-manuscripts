"""pp.py BOOK P0699 [P0774 ...] [-n]: a paragraph in the original (LaTeX as it stands), in the old English and in the new one with the corrections; -n without the old English. Claude Opus 5.6 at effort max, 23 Dec 2026."""
import sys
A = [a for a in sys.argv[1:] if a[0] != '-']; short = '-n' in sys.argv; sys.argv = ['x']; sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__))); import take
T = take.Take(A[0]); X = {x.id: x for x in T.B.items()}
for a in A[1:]:
    n = int(a.lstrip('P').split('.')[0]); x = X[n]; print('######## P%04d unit %s blocks %s / %s' % (n, x.key, x.x, x.y)); print('ORIGINAL', x.o.strip()); print()
    if not short: print('OLD', x.e.strip()); print()
    for k in sorted(q for q in T.N if q[0] == n): print('NEW' + ('.N%d' % k[1] if k[1] else ''), T.N[k]); print()
