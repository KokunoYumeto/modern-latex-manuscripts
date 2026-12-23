# -*- coding: utf-8 -*-
"""macros.py: the author's formulas come from the original; is every private command in them defined, with the same meaning, where they now stand in the English? Claude Opus 5.6 at effort max, 23 Dec 2026.
   missing(B, en) -> {command: definition of the original} that the English lacks, and a list of commands with another meaning
   python -I -B -X utf8 macros.py BOOK [FILE of the English]"""
import re, sys
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__))); _a = sys.argv; sys.argv = ['x']; import rv; sys.argv = _a
DEF = re.compile(r'\\((?:Noether)?[Nn]ewcommand|(?:Noether)?[Rr]enewcommand|providecommand|DeclareMathOperator)\*?\s*(?:\{(\\[A-Za-z@]+)\}|(\\[A-Za-z@]+))\s*(\[\d\])?(\[[^\]]*\])?\s*')
def defs(t):
    out = []
    for m in DEF.finditer(t):
        if m.end() < len(t) and t[m.end()] == '{':
            e = rv.end(t, m.end()); out.append((m.start(), m[2] or m[3], m[1], (m[4] or '') + (m[5] or ''), re.sub(r'\s+', '', t[m.end():e]), t[m.start():e]))
    return out
def state(D, pos):
    """the meaning of every command at a place: a later definition counts, a \\providecommand only when nothing is there"""
    s = {}
    for a, n, k, ar, body, src in D:
        if a > pos: break
        if k == 'providecommand' and n in s: continue
        s[n] = (ar + body, src)
    return s
def missing(B, en):
    D, E = defs(B.to), defs(en); UE = {u[0]: u for u in B.units(en)}; add = {}; other = []; pos = [m for m in re.finditer(B.c['unit'], en, re.M)]; at = {m[1]: m.start() for m in pos}; end = {m[1]: (pos[i + 1].start() if i + 1 < len(pos) else len(en)) for i, m in enumerate(pos)}
    for u in B.UO[1:]:
        k = u[0]; z = u[1] + sum(len(b) + 0 for b in u[2]); sd, se = state(D, z), state(E, end[k] - 1); t = '\n\n'.join(UE[k][2]); used = set()
        for q in B.scan(t):
            if q.k in ('inl', 'disp'): used |= set(re.findall(r'\\[A-Za-z@]+', t[q.a:q.b]))
        for n in sorted(used):
            if n in sd and n not in se: add.setdefault(n, sd[n][1])
            elif n in sd and n in se and sd[n][0] != se[n][0]: other.append((k, n, sd[n][0], se[n][0]))
    return add, other
if __name__ == '__main__':
    B = rv.Book(sys.argv[1]); en = rv.load(sys.argv[2]) if len(sys.argv) > 2 else B.te; a, o = missing(B, en); print(len(a), 'to add', a); print(len(o), 'with another meaning', o[:20])
