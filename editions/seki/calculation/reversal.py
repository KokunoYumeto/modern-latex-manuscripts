r"""reversal.py: what the word 飜法 or 翻法, reversal method, means. Every equation is carried through the extraction of its root, figure by figure, and every coefficient is watched: which of them change their sign on the way?
   First the fourteen places in which Li Ye writes 翻 in the Ceyuan haijing (1248), with the numbers that they have in units-diplomatic.jsonl at https://github.com/KokunoYumeto/chinese-mathematical-classics/tree/main/ceyuan-haijing;
   then the equations of Seki, which come from procedures.py. Problem 14 is not here, because the book has only a sketch of its procedure.
   Claude Opus 5.6 at effort max, 28 December 2026. CC0 1.0."""
import os, io, sys, contextlib
from fractions import Fraction as F
sys.stdout.reconfigure(encoding='utf-8'); sign = lambda x: (x > 0) - (x < 0)
def shift(c, h):                                    # c from the constant term upwards; the coefficients of f(x + h)
    c = c[:]; n = len(c) - 1
    for i in range(n):
        for k in range(n - 1, i - 1, -1): c[k] += h * c[k + 1]
    return c
def turned(c, figures):                             # {power: number of the figure at which the sign of its coefficient changes}
    last, out = [sign(k) for k in c], {}
    for j, h in enumerate(figures, 1):
        if not h: continue
        c = shift(c, h)
        for k, a in enumerate(c):
            z = sign(a)
            if z and last[k] and z != last[k]: out.setdefault(k, j)
            last[k] = z or last[k]
    return out, c[0]
say = lambda t: ('the constant term' if 0 in t else 'not the constant term') + (', other coefficients: %d' % len([k for k in t if k]) if any(t) else '')
A, B, C, D = [-1, 144, -2880], [1, -60, -7200], [-63, 15792, -1336328, 46428480, -553190400], [-1, 170, -6000]
LI = [('011.25', [-1, 140, -900, -180000], 120), ('011.26', D, 120), ('011.27', D, 120), ('014.34', [1, -1200, 213600, -10080000], 120), ('015.6', [F(1, 2), -1200, 427200, -40320000], 240), ('021.6', A, 120), ('021.7', A, 120), ('021.9', B, 120), ('021.10', B, 120),
      ('022.2', C, 120), ('022.3', C, 120), ('028.27', [-4, 1600, -81600], 340), ('029.15', [8, -448, -61440], 120), ('030.24', [4, 600, 22500, -11681280, -788486400], 120)]
print('Li Ye: the coefficients that change their sign'); n0 = 0
for place, c, root in LI:
    s = str(root); t, rest = turned([F(k) for k in c[::-1]], [F(int(d)) * 10 ** (len(s) - 1 - i) for i, d in enumerate(s)]); assert rest == 0 and t; n0 += 0 in t; print('  %-7s root %d: %s' % (place, root, say(t)))
print('  %d places, a coefficient changes its sign in each, the constant term in %d' % (len(LI), n0))
H = os.path.dirname(os.path.abspath(__file__)); src = open(H + '/procedures.py', encoding='utf-8').read(); EQ = []; a = "def report(no, eq, printed, x, name, identity, note=''):\n"; assert a in src
class Quiet(io.StringIO):
    def reconfigure(s, **k): pass
g = {'__name__': 'p', '__file__': H + '/procedures.py', 'EQ': EQ}
with contextlib.redirect_stdout(Quiet()): exec(compile(src.replace(a, a + '    EQ.append((no, eq, x, identity, note))\n'), 'procedures.py', 'exec'), g)
mp = g['mp']; exact = lambda k: F(k.numerator, k.denominator) if hasattr(k, 'numerator') else F(mp.nstr(k, 40))      # problems 1 and 9 have pi in their coefficients
print('Seki: the same for the first six figures of the root')
for no, eq, x, ok, note in EQ:
    if not ok: continue                             # the equation as printed, where it does not have the root (problems 5, 7, 15)
    e = int(mp.floor(mp.log10(x))); s = str(int(mp.floor(x / mp.mpf(10) ** (e - 5)))); t, rest = turned([exact(k) for k in eq.c], [F(int(d)) * F(10) ** (e - i) for i, d in enumerate(s)]); assert t
    print('  problem %2d, degree %3d, root %-8s: %s' % (no, eq.deg(), mp.nstr(x, 6), say(t)), flush=True)
