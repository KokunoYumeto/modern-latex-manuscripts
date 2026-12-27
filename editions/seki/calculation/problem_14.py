r"""problem_14.py: problem 14 of Seki's Hatsubi sanpo, calculated from its conditions. Six lengths, the four sides and the two diagonals of a plane quadrilateral; the differences of their cubes are given.
   The first length is found from the condition that four points lie in one plane (Cayley-Menger determinant zero), once with the 60.08 of the print and once with 60.8.
   Claude Opus 5.6 at effort max, 28 December 2026."""
from mpmath import mp, mpf, matrix, det, cbrt, findroot
mp.dps = 40
def lengths(z, d):
    u = cbrt(z**3 - 271); v = cbrt(u**3 - 217); y = cbrt(v**3 - d); w = cbrt(y**3 - mpf('326.2')); x = cbrt(w**3 - 61); return z, u, v, y, w, x
def cm(z, d):
    # corners T, L, R, B of the figure: TB the first length, LB the second, RB the third, LR the fourth, TR the fifth, TL the sixth
    z, u, v, y, w, x = [q**2 for q in lengths(z, d)]
    return det(matrix([[0,1,1,1,1],[1,0,x,w,z],[1,x,0,y,u],[1,w,y,0,v],[1,z,u,v,0]]))
for d in ('60.08', '60.8'):
    d = mpf(d); lo = cbrt(271 + 217 + d + mpf('326.2') + 61); R = []; a = lo + mpf('1e-9'); fa = cm(a, d); n = 40000
    for k in range(1, n + 1):
        b = lo + mpf(k) * 20 / n; fb = cm(b, d)
        if fa * fb < 0: R.append(findroot(lambda t: cm(t, d), (a, b), solver='anderson', tol=1e-30))
        a, fa = b, fb
    print(d, 'the first length is at least', mp.nstr(lo, 8), '| solutions up to 20 above that:')
    for r in R: print('   ', [mp.nstr(q, 10) for q in lengths(r, d)])
