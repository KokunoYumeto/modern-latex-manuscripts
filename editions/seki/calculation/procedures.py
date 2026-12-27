r"""procedures.py: carries out the fifteen procedures of Seki's Hatsubi sanpo as the text states them, and tests the result.
   The lists of products come out of the kanbun by program (lists.py); the other steps stand below with the number of their paragraph.
   For every problem two tests: (1) the two sides that Seki cancels agree exactly for every figure of the kind the problem describes, whatever its measures;
   (2) with the numbers of the problem the equation has the printed number of multiplications, and its root is the length found from the figure itself.
   Claude Opus 5.6 at effort max, 27 December 2026."""
import sys, os, itertools, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.stdout.reconfigure(encoding='utf-8')
from fractions import Fraction as F
import mpmath as mp
import lists
mp.mp.dps = 80; K, E, R, bad = lists.both(); assert not bad
class P:
    """polynomials in the celestial unknown, exact"""
    def __init__(s, c): s.c = list(c); s.t()
    def t(s):
        while s.c and s.c[-1] == 0: s.c.pop()
        return s
    @staticmethod
    def o(x): return x if isinstance(x, P) else P([x])
    def __add__(a, b): b = P.o(b); n = max(len(a.c), len(b.c)); return P([(a.c[i] if i < len(a.c) else 0) + (b.c[i] if i < len(b.c) else 0) for i in range(n)])
    __radd__ = __add__
    def __neg__(a): return P([-x for x in a.c])
    def __sub__(a, b): return a + (-P.o(b))
    def __rsub__(a, b): return P.o(b) + (-a)
    def __mul__(a, b):
        b = P.o(b); r = [0] * max(0, len(a.c) + len(b.c) - 1)
        for i, x in enumerate(a.c):
            if x:
                for j, y in enumerate(b.c): r[i + j] += x * y
        return P(r)
    __rmul__ = __mul__
    def __pow__(a, n):
        r = P([1])
        for _ in range(n): r = r * a
        return r
    def deg(s): return len(s.c) - 1
    def __call__(s, x): return mp.polyval([mp.mpf(k.numerator) / k.denominator if isinstance(k, F) else mp.mpf(k) for k in reversed(s.c)], x)
X = P([0, 1])
def total(a, z, V):
    """the sum of the products in the paragraphs a to z of the kanbun, with the values V"""
    k = list(R); s = 0
    for i in k[k.index(a):k.index(z) + 1]:
        n, f = R[i]; t = n
        for x, p in f.items(): t = t * V[x] ** p
        s = s + t
    return s
def root(f, lo, hi):
    a, b = mp.mpf(lo), mp.mpf(hi); fa = f(a); assert fa * f(b) < 0, (fa, f(b))
    for _ in range(300):
        m = (a + b) / 2; fm = f(m)
        if fa * fm <= 0: b = m
        else: a, fa = m, fm
    return (a + b) / 2
REP = []
def report(no, eq, printed, x, name, identity, note=''):
    v = eq(x); scale = sum(abs(mp.mpf(k.numerator) / k.denominator if isinstance(k, F) else mp.mpf(k)) * abs(x) ** i for i, k in enumerate(eq.c)); ok = abs(v) / scale < mp.mpf(10) ** -45
    REP.append((no, identity, eq.deg(), printed, ok)); print('%2d  identity %s | degree %d, printed %d multiplications (%s) | %s = %s %s the equation%s' % (no, 'holds' if identity else 'FAILS', eq.deg(), printed, 'agrees' if eq.deg() == printed + 1 else 'DIFFERS', name, mp.nstr(x, 14), 'satisfies' if ok else 'DOES NOT SATISFY', ' | ' + note if note else ''))
near = lambda a, b: abs(a - b) <= mp.mpf(10) ** -45 * (abs(a) + abs(b))
rnd = random.Random(1674); ri = lambda: rnd.randint(2, 60); rf = lambda a, b: mp.mpf(rnd.randint(int(a * 10 ** 6), int(b * 10 ** 6))) / 10 ** 6

# ---------------- Problem 1. cu, di: the two numbers of the circle ratio
def p1(s, diff, rest, cu, di):
    m = s + diff; ko = m ** 2                                       # a P0025
    otsu = (2 * s ** 2 + ko) * cu                                   # a P0026
    hei = 4 * rest * di + otsu                                      # a P0027
    tei = s * ko * cu                                               # a P0028
    left = ((4 * m - s) * hei - tei) ** 2                           # a P0029
    return left, (4 * m + 2 * s) ** 2 * ko * hei * cu               # a P0030
def three_circles(m, s):
    """the radius of the circle around: centres (0, a - mu), (+-sg, -y)"""
    mu, sg = m / 2, s / 2
    def f(a): y = mp.sqrt((a - sg) ** 2 - sg ** 2); return mp.sqrt(sg ** 2 + (a - mu + y) ** 2) - (mu + sg)
    lo = max(mu, 2 * sg) * (1 + mp.mpf(10) ** -30); return root(f, lo, mu + 2 * sg)
ok = True
for _ in range(5):
    m = rf(5, 9); s = rf(2, 4.5); a = three_circles(m, s) if m > s else None; l, r = p1(s, m - s, mp.pi / 4 * ((2 * a) ** 2 - m ** 2 - 2 * s ** 2), mp.pi, 1); ok &= bool(near(l, r))
s1 = root(lambda s: mp.pi / 4 * ((2 * three_circles(s + 5, s)) ** 2 - (s + 5) ** 2 - 2 * s ** 2) - 120, 6, 20)
l, r = p1(X, 5, 120, 355, 113); l2, r2 = p1(P([mp.mpf(0), mp.mpf(1)]), 5, 120, mp.pi, 1); e1 = l2 - r2; assert (l - r).deg() == e1.deg()
report(1, e1, 5, s1, 'small circle', ok, 'middle %s, large %s' % (mp.nstr(s1 + 5, 12), mp.nstr(2 * three_circles(s1 + 5, s1), 12)))

# ---------------- Problem 2
def p2(x, one, two):
    ko = x ** 3; otsu = (two - x) ** 2; hei = one ** 2 - ko; tei = 8 * one * otsu      # a P0036-39
    return (one * hei - otsu) ** 2, (hei ** 2 + tei) * ko                              # a P0040-41
ok = True
for _ in range(5):
    q, p = rf(1, 9), rf(1, 9); x = q ** (mp.mpf(2) / 3); y = p ** mp.mpf(1.5); l, r = p2(x, p + q, x + y); ok &= bool(near(l, r))
x2 = root(lambda x: (7 - x) ** (mp.mpf(2) / 3) + x ** mp.mpf(1.5) - 10, 3, mp.mpf('6.5')); l, r = p2(X, 10, 7); report(2, l - r, 8, x2, 'side of the cube', ok, 'side of the square ' + mp.nstr(7 - x2, 12))

# ---------------- Problem 3. V: the sum of the three other roots and the three other sides
def p3(V):
    V = dict(V); V['辰'] = total('bP0009', 'bP0014', V); V['巳'] = total('bP0016', 'bP0019', V); V['午'] = total('bP0021', 'bP0024', V); V['未'] = total('bP0026', 'bP0031', V)
    V['申'] = total('bP0033', 'bP0039', V); V['酉'] = total('bP0041', 'bP0053', V); return total('bP0055', 'bP0064', V), total('bP0066', 'bP0075', V)
ok = all(l == r for l, r in (p3({'子': p + q + t, '丑': p ** 3, '寅': q ** 3, '卯': t ** 3}) for p, q, t in ((ri(), ri(), ri()) for _ in range(200))))
c = lambda v: mp.cbrt(v); x3 = root(lambda x: x + c(x ** 3 + 23) + c(x ** 3 + 30) + c(x ** 3 + 33) - 55, 1, 55); ch = X ** 3 + 23
l, r = p3({'子': 55 - X, '丑': ch, '寅': ch + 7, '卯': ch + 10}); report(3, l - r, 26, x3, 'root of the side of 丁', ok, 'sides 甲 %s, 乙 %s, 丙 %s, 丁 %s' % tuple(mp.nstr(x3 ** 3 + k, 12) for k in (33, 30, 23, 0)))

# ---------------- Problem 4
def p4(V):
    V = dict(V); V['卯'] = total('bP0084', 'bP0085', V); V['辰'] = total('bP0087', 'bP0088', V); V['巳'] = total('bP0090', 'bP0090', V); V['午'] = total('bP0092', 'bP0095', V)
    V['未'] = total('bP0097', 'bP0099', V); V['申'] = total('bP0101', 'bP0104', V); return total('bP0106', 'bP0115', V), total('bP0117', 'bP0126', V)
ok = all(l == r for l, r in (p4({'子': u + v, '寅': u ** 6, '丑': v ** 9}) for u, v in ((ri(), ri()) for _ in range(200))))
x4 = root(lambda x: x + (137340 - (121750 - x ** 12)) ** (mp.mpf(1) / 6) + (121750 - x ** 12) ** (mp.mpf(1) / 9) - 12, 1, mp.mpf('2.6')); ch = 121750 - X ** 12
l, r = p4({'子': 12 - X, '丑': ch, '寅': 137340 - ch}); report(4, l - r, 107, x4, 'fourth root of the side of 丙', ok, 'sides 甲 %s, 乙 %s, 丙 %s' % (mp.nstr((137340 - 121750 + x4 ** 12) ** (mp.mpf(1) / 3), 12), mp.nstr((121750 - x4 ** 12) ** (mp.mpf(1) / 3), 12), mp.nstr(x4 ** 4, 12)))

# ---------------- Problem 5, as printed and with the sign of Takebe's commentary
def p5(x, one, two, sign):
    V = {'子': x ** 3}; V['丑'] = 3 * one + 15 * V['子'] - 7 * two; V['寅'] = sign * 9 * one + 91 * two - 255 * V['子']; return total('cP0008', 'cP0010', V), total('cP0012', 'cP0013', V)
def sums(x, d): return (x + 4 * d) ** 3 + (x + 3 * d) ** 3, (x + 2 * d) ** 3 + (x + d) ** 3 + x ** 3
for sg, w in ((1, 'as printed (add nine times the first number)'), (-1, 'with subtraction, as in Takebe')):
    ok = all(l == r for l, r in (p5(x, *sums(x, d), sg) for x, d in ((ri(), ri()) for _ in range(200))))
    d5 = lambda x: root(lambda d: sums(x, d)[1] - 500, 0, 10); x5 = root(lambda x: sums(x, d5(x))[0] - 700, 1, mp.mpf('5.5')); l, r = p5(X, 700, 500, sg); report(5, l - r, 8, x5, 'side of 戊', ok, w + '; step ' + mp.nstr(d5(x5), 12))

# ---------------- Problem 6
def p6(x, one, two):
    g = one - x ** 3; ko = g ** 2; otsu = (two - g) ** 2; hei = x ** 6; return (ko - otsu - hei) ** 3, 27 * ko * otsu * hei          # c P0020-24
ok = all(near(*p6(a, a ** 3 + mp.hypot(a, b) ** 3, b ** 3 + mp.hypot(a, b) ** 3)) for a, b in ((rf(1, 9), rf(1, 9)) for _ in range(5)))
b6 = lambda a: root(lambda b: a ** 3 + mp.hypot(a, b) ** 3 - 700, 0, 9); a6 = root(lambda a: b6(a) ** 3 + mp.hypot(a, b6(a)) ** 3 - 900, 1, 7); l, r = p6(X, 700, 900); report(6, l - r, 17, a6, 'base', bool(ok), 'altitude %s, hypotenuse %s' % (mp.nstr(b6(a6), 12), mp.nstr(mp.hypot(a6, b6(a6)), 12)))

# ---------------- Problem 7
def p7(m, a, h):
    V = {'只云數': m, '甲': a, '乙': h, '丙': a ** 2 - h ** 2}; V['丁'] = total('cP0033', 'cP0035', V); V['戊'] = total('cP0037', 'cP0039', V); V['己'] = total('cP0041', 'cP0041', V)
    return total('cP0042', 'cP0043', V), V['戊'] ** 2 + V['己'] ** 2
def tri(a, h): t = mp.sqrt(a ** 2 - h ** 2); return a * h / t, a ** 2 / t          # altitude and hypotenuse from the base and the height on the hypotenuse
S = [(a, a * rf(.2, .9)) for a in (rf(1, 9) for _ in range(5))]
ok = all(near(*p7(mp.sqrt(tri(a, h)[1]) + mp.cbrt(tri(a, h)[0]), a, h)) for a, h in S); ok2 = all(near(*p7(mp.sqrt(tri(a, h)[1]) + mp.cbrt(tri(a, h)[0] * tri(a, h)[1]), a, h)) for a, h in S)
f7 = lambda x: (lambda b, c: mp.sqrt(c) + mp.cbrt(b) - 20)(*tri(x ** 3, (5 - x) ** 4)); g7 = lambda x: (lambda b, c: mp.sqrt(c) + mp.cbrt(b * c) - 20)(*tri(x ** 3, (5 - x) ** 4)); lo = root(lambda x: x ** 3 - (5 - x) ** 4, 2, 4)
x7 = root(f7, lo * (1 + mp.mpf(10) ** -40), mp.mpf('3.5')); x7b = root(g7, lo * (1 + mp.mpf(10) ** -40), mp.mpf('3.5')); l, r = p7(20, X ** 3, (5 - X) ** 4); e7 = l - r
report(7, e7, 51, x7, 'root of the base', bool(ok), 'base %s, altitude %s, hypotenuse %s' % (mp.nstr(x7 ** 3, 12), *(mp.nstr(v, 12) for v in tri(x7 ** 3, (5 - x7) ** 4))))
report(7, e7, 51, x7b, 'the same, when the cube root is taken of altitude times hypotenuse', bool(ok2))
def p7b(m, a, h):          # our own elimination for the condition as stated: degree 36, as in the later printing
    c = a ** 2 - h ** 2; return c * (m ** 6 * c + 3 * m ** 2 * a ** 4 + a ** 2 * h ** 2 - 6 * m * a ** 3 * h) ** 2, (2 * m ** 3 * a * h * c + 3 * m ** 4 * a ** 2 * c + a ** 6) ** 2
ok3 = all(near(*p7b(mp.sqrt(tri(a, h)[1]) + mp.cbrt(tri(a, h)[0]), a, h)) for a, h in S); l, r = p7b(20, X ** 3, (5 - X) ** 4); report(7, l - r, 35, x7, 'own elimination for the condition as stated: root of the base', bool(ok3))

# ---------------- Problem 8
def p8(x, one, two):
    ko = 4 * (one - x); s = x ** 3; otsu = s ** 2 + ko; hei = 8 * two * s ** 3; return otsu ** 3 - hei, 6 * s ** 2 * ko * otsu          # d P0005-09
ok = True
for _ in range(5): a, b = rf(1, 9), rf(1, 9); S_ = a + b + mp.hypot(a, b); ok &= bool(near(*p8(mp.cbrt(S_), mp.cbrt(S_) + a * b / 2, a ** 3 + b ** 3)))
b8 = lambda a: mp.cbrt(90000 - a ** 3); h8 = lambda a: mp.cbrt(a + b8(a) + mp.hypot(a, b8(a))) + a * b8(a) / 2 - 500; a8 = root(h8, 1, mp.cbrt(45000)); x8 = mp.cbrt(a8 + b8(a8) + mp.hypot(a8, b8(a8))); l, r = p8(X, 500, 90000)
report(8, l - r, 17, x8, 'cube root of the three sides', ok, 'base %s, altitude %s, hypotenuse %s' % (mp.nstr(a8, 12), mp.nstr(b8(a8), 12), mp.nstr(mp.hypot(a8, b8(a8)), 12)))

# ---------------- Problem 9
def p9(d, rest, one, cu, di):
    ko = d ** 2 * cu; otsu = 4 * rest * di + ko; hei = d ** 2 * di + otsu; tei = 8 * one * (d * di) ** 3; return hei ** 3 - tei, 6 * d ** 2 * otsu * hei * di          # d P0014-19
ok = True
for _ in range(5): a, b = rf(1, 9), rf(1, 9); d = a + b - mp.hypot(a, b); ok &= bool(near(*p9(d, a * b / 2 - mp.pi / 4 * d ** 2, a ** 3 + b ** 3, mp.pi, 1)))
h9 = lambda a: a * b8(a) / 2 - mp.pi / 4 * (a + b8(a) - mp.hypot(a, b8(a))) ** 2 - 150; a9 = root(h9, 1, mp.cbrt(45000)); d9 = a9 + b8(a9) - mp.hypot(a9, b8(a9)); l, r = p9(P([mp.mpf(0), mp.mpf(1)]), 150, 90000, mp.pi, 1)
report(9, l - r, 5, d9, 'diameter', ok, 'base %s, altitude %s, hypotenuse %s' % (mp.nstr(a9, 12), mp.nstr(b8(a9), 12), mp.nstr(mp.hypot(a9, b8(a9)), 12)))

# ---------------- Problem 10
def p10(b, rest, one):
    ko = 5 * b; otsu = (3 * (7 * one - ko)) ** 2; hei = 196 * b ** 2 - otsu; tei = 4 * rest * hei; return (196 * b ** 4 - tei) ** 2 * otsu, 153664 * b ** 4 * rest ** 2 * hei          # d P0024-29
ok = True
for _ in range(5): a, b = rf(1, 9), rf(1, 9); y = a * b / (a + b); h = a * b / mp.hypot(a, b); ok &= bool(near(*p10(b, a * b / 2 - y ** 2, 5 * b / 7 + 2 * h / 3)))
assert 196 ** 2 * 4 * 196 == 30118144 and 784 * 196 == 153664
A10 = lambda b: root(lambda a: a * b / 2 - (a * b / (a + b)) ** 2 - 350, 1, 1000); q10 = lambda b: 5 * b / 7 + 2 * (A10(b) * b / mp.hypot(A10(b), b)) / 3 - 45
grid = [mp.mpf(k) / 2 for k in range(20, 130)]; roots = [root(q10, u, v) for u, v in zip(grid, grid[1:]) if q10(u) * q10(v) < 0]; l, r = p10(X, 350, 45)
for b in roots: report(10, l - r, 9, b, 'altitude', ok, 'base %s, hypotenuse %s, height on it %s, side of the square %s' % tuple(mp.nstr(v, 12) for v in (A10(b), mp.hypot(A10(b), b), A10(b) * b / mp.hypot(A10(b), b), A10(b) * b / (A10(b) + b))))

# ---------------- Problem 11
def p11(b, one, two):
    c = b + two; ko = one * c; otsu = (two * b + ko) ** 2; g = c ** 2 - b ** 2; hei = g * otsu; tei = b ** 2 * otsu; return (b ** 4 * g - hei - tei) ** 2, 4 * hei * tei          # d P0034-39
ok = True
for _ in range(5): a, b = rf(1, 9), rf(1, 9); c_ = mp.hypot(a, b); h = a * b / c_; s = a * h / (a + b); d = b * (a + b - c_) / c_; ok &= bool(near(*p11(b, d - s, c_ - b)))
def q11(b): c_ = b + mp.mpf('5.5'); a = mp.sqrt(c_ ** 2 - b ** 2); h = a * b / c_; return b * (a + b - c_) / c_ - a * h / (a + b) - mp.mpf('16.5')
grid = [mp.mpf(k) for k in range(1, 4000)]; roots = [root(q11, u, v) for u, v in zip(grid, grid[1:]) if q11(u) * q11(v) < 0]; l, r = p11(X, F(33, 2), F(11, 2))
for b in roots: c_ = b + mp.mpf('5.5'); a = mp.sqrt(c_ ** 2 - b ** 2); h = a * b / c_; report(11, l - r, 9, b, 'altitude', ok, 'base %s, hypotenuse %s, side of the square %s, diameter %s' % tuple(mp.nstr(v, 12) for v in (a, c_, a * h / (a + b), b * (a + b - c_) / c_)))

# ---------------- Problem 12. sl: 大斜, ko ot he: the squares of 甲斜 乙斜 丙斜
def p12(sl, ko, ot, he, ne, us):
    V = {'大斜': sl, '子': ne, '丑': us}; G = sl ** 2; V2 = {'寅': ko + ot, '卯': (G + ot - ko) * ko + (G + ko - ot) * he, '辰': (G + ko + he - ot) * ot + (G - ko) * he, '巳': ((G + he - ot) * he + (ot - he) * ko) * G}          # e P0008-11
    V.update(V2); return ko, ot, V
def fin12(V, ko, ot):
    class Q(dict): pass
    W = dict(V)
    def tot(a, z):          # 甲斜 and 乙斜 stand in even powers only; their squares are given
        k = list(R); s = 0
        for i in k[k.index(a):k.index(z) + 1]:
            n, f = R[i]; t = n
            for x, p in f.items(): t = t * ((ko if x == '甲斜' else ot) ** (p // 2) if x in ('甲斜', '乙斜') else W[x] ** p)
            s = s + t
        return s
    W['午'] = tot('eP0012', 'eP0016'); W['未'] = tot('eP0018', 'eP0021'); W['申'] = tot('eP0023', 'eP0026'); W['酉'] = tot('eP0028', 'eP0031'); W['戌'] = tot('eP0033', 'eP0039'); W['亥'] = tot('eP0041', 'eP0046')
    return tot('eP0048', 'eP0057'), tot('eP0059', 'eP0068')
def figure12():
    v = [(rf(-9, 9), rf(-9, 9)) for _ in range(3)]; w = [rf(1, 5) for _ in range(3)]; s = sum(w); p = tuple(sum(w[i] * v[i][k] for i in range(3)) / s for k in (0, 1)); d2 = lambda a, b: (a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2
    return d2(v[0], v[1]), d2(v[1], v[2]), d2(v[0], v[2]), [d2(p, q) for q in v]
good = {}
for per in itertools.permutations(range(3)):
    ok = True
    for _ in range(3): g, mi, sm, q = figure12(); k, o, h = (q[i] for i in per); k, o, V = p12(mp.sqrt(g), k, o, h, sm ** 3, mi ** 3); ok &= bool(near(*fin12(V, k, o)))
    good[per] = ok
hit = [p for p, o in good.items() if o]; print('    problem 12: the lines 甲 乙 丙 run to the corners', [' '.join({0: '大小', 1: '大中', 2: '中小'}[i] for i in p) for p in hit], '(corner between the two sides named)')
def rel12(G, M, S, q):          # zero when the six squared distances belong to four points in the plane
    a, b, c = q; return mp.det(mp.matrix([[0, 1, 1, 1, 1], [1, 0, G, S, a], [1, G, 0, M, b], [1, S, M, 0, c], [1, a, b, c, 0]]))
a, b, c = 36, 16, F(1447, 1000) ** 2; ml = lambda v: mp.mpf(v.numerator) / v.denominator if isinstance(v, F) else mp.mpf(v)
def f12(x): q = [None] * 3; q[hit[0][0]], q[hit[0][1]], q[hit[0][2]] = ml(a), ml(b), ml(c); return rel12(x ** 2, mp.cbrt(855 - x ** 3) ** 2, mp.cbrt(637 - x ** 3) ** 2, q)
grid = [mp.mpf(k) / 200 for k in range(1000, 1721)]; roots = [root(f12, u, v) for u, v in zip(grid, grid[1:]) if f12(u) * f12(v) < 0]; k, o, V = p12(X, P([a]), P([b]), P([c]), (637 - X ** 3) ** 2, (855 - X ** 3) ** 2); l, r = fin12(V, k, o)
for x in roots: report(12, l - r, 53, x, '大斜', bool(hit), '中斜 %s, 小斜 %s' % (mp.nstr(mp.cbrt(855 - x ** 3), 12), mp.nstr(mp.cbrt(637 - x ** 3), 12)))

# ---------------- Problem 13. sl: 大斜, q: the side of the square
def p13(sl, q, kyo, ki):
    V = {'大斜': sl, '方': q, '虛': kyo, '危': ki}; V['室'] = 12 * sl ** 2 - 8 * q ** 2; V['壁'] = 6 * sl ** 4 + 16 * q ** 4 - 8 * sl ** 2 * q ** 2; V['奎'] = 12 * sl ** 4 + 32 * q ** 4 - 32 * sl ** 2 * q ** 2          # f P0007-09
    V['婁'] = 4 * sl ** 6 + 32 * sl ** 2 * q ** 4 + 4 * ki - 16 * sl ** 4 * q ** 2 - kyo; V['胃'] = 6 * sl ** 4 + 32 * q ** 4 - 24 * sl ** 2 * q ** 2; V['昴'] = 24 * sl ** 4 * q ** 2 + 4 * kyo - 4 * sl ** 6 - ki          # f P0010-12
    V['畢'] = sl ** 8 + 32 * sl ** 4 * q ** 4 + 4 * sl ** 2 * ki - 8 * sl ** 6 * q ** 2 - 4 * sl ** 2 * kyo - 8 * q ** 2 * ki          # f P0013
    for n, i, j in (('觜', 14, 27), ('參', 29, 38), ('井', 40, 53), ('鬼', 55, 64), ('柳', 66, 81), ('星', 83, 94)): V[n] = total('fP%04d' % i, 'fP%04d' % j, V)
    return total('fP0096', 'fP0105', V), total('fP0107', 'fP0116', V)
ok13 = {}
for name, f in (('大中 at the corner of the square', lambda q, u, v: (q * q + v * v, q * q + u * u, (q - u) ** 2 + (q - v) ** 2)), ('大小 at the corner', lambda q, u, v: (q * q + v * v, (q - u) ** 2 + (q - v) ** 2, q * q + u * u)), ('中小 at the corner', lambda q, u, v: ((q - u) ** 2 + (q - v) ** 2, q * q + v * v, q * q + u * u))):
    ok = True
    for _ in range(40): q, u, v = ri(), ri(), ri(); G, M, S = f(q, u, v); l, r = None, None; kyo, ki = S ** 3, M ** 3; sl = mp.sqrt(G); ok &= bool(near(*p13(sl, mp.mpf(q), mp.mpf(kyo), mp.mpf(ki))))
    ok13[name] = ok
print('    problem 13:', ok13)
def sq13(G, M, S, q, kind):          # the corner of the triangle that lies in the corner of the square
    s1, s2, s3 = {'大中 at the corner of the square': (G, M, S), '大小 at the corner': (G, S, M), '中小 at the corner': (M, S, G)}[kind]
    if s1 < q * q or s2 < q * q: return None
    return (q - mp.sqrt(s1 - q * q)) ** 2 + (q - mp.sqrt(s2 - q * q)) ** 2 - s3
l, r = p13(X, 12, (3817 - X ** 3) ** 2, (5572 - X ** 3) ** 2); e13 = l - r
for kind, o in ok13.items():
    if not o: continue
    f = lambda x: sq13(x ** 2, mp.cbrt(5572 - x ** 3) ** 2, mp.cbrt(3817 - x ** 3) ** 2, 12, kind); grid = [mp.mpf(k) / 400 for k in range(4000, 6250)]
    for u, v in zip(grid, grid[1:]):
        if f(u) is not None and f(v) is not None and f(u) * f(v) < 0: x = root(f, u, v); report(13, e13, 71, x, '大斜', True, kind + '; 中斜 %s, 小斜 %s' % (mp.nstr(mp.cbrt(5572 - x ** 3), 12), mp.nstr(mp.cbrt(3817 - x ** 3), 12)))

# ---------------- Problem 15, as printed and with the step 加入云百目得數 of Takebe's commentary
def p15(x, full):
    ko = 7 * (1 + x) ** 8; ne = 100 * x + 4; otsu = 5 * (ne + (100 if full else 0)) ** 8; return (29 - ko) * ne * otsu, (28 * 100 ** 8 - otsu) * 100 * x * ko          # g P0022-25
fr = lambda x: (29 / (7 * (1 + x) ** 8) - 1) / x; fg = lambda x: (28 / (5 * (1 + x + mp.mpf('.04')) ** 8) - 1) / (x + mp.mpf('.04')); x15 = root(lambda x: fr(x) - fg(x), mp.mpf('.15'), mp.mpf('.19'))
for full, w in ((False, 'as printed'), (True, 'with the hundred me added, as in Takebe')): l, r = p15(X, full); report(15, l - r, 15, x15, 'yearly interest on silver', full or False, w + '; eight years and %s of a year' % mp.nstr(fr(x15), 12))
