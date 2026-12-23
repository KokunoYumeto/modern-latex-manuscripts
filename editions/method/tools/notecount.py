"""notecount.py ORIGINAL.tex ENGLISH.tex [PATTERN]: counts the texts of the notes, and the marks that stand apart from their texts, unit by unit (PATTERN, one group = the number of the unit; default \\PaperStart{N}). A note that hangs on a title block is not in the request, so it can vanish when the paragraphs are put back; this finds it. Claude Opus 5.6 at effort max, 23 Dec 2026."""
import re, sys
PAT = sys.argv[3] if len(sys.argv) > 3 else r'\\PaperStart\{(\d+)\}'
K = {'srcfntext': 2, 'srcfn': 2, 'footnotetext': 1, 'footnote': 1, 'NoetherSrcNote': 2, 'PairedNote': 3}
def units(f):
    t = open(f, encoding='utf8').read(); P = [(m[1], m.start()) for m in re.finditer(PAT, t)] + [('', len(t))]
    return {a[0]: t[a[1]:b[1]] for a, b in zip(P, P[1:])} if len(P) > 1 else {'all': t}
def count(t):
    n = [m for m in re.finditer(r'\\(%s)(?![A-Za-z])' % '|'.join(sorted(K, key=len, reverse=True)), t) if not re.search(r'command\{?\\?$|command\{$', t[max(0, m.start() - 12):m.start()])]
    return len(n), sum(1 for m in n if m[1] in ('srcfntext', 'footnotetext')), len(re.findall(r'\\(?:srcfnmark|footnotemark)(?![A-Za-z])', t))
A, B = units(sys.argv[1]), units(sys.argv[2]); bad = 0
for u in A:
    a, b = count(A[u]), count(B.get(u, ''))
    if a[0] != b[0] or b[1] != b[2]: bad += 1; print('unit %s: notes %d in the original, %d in the English; there %d marks and %d texts apart (original %d and %d)' % (u, a[0], b[0], b[2], b[1], a[2], a[1]))
print(bad, 'units differ of', len(A))
