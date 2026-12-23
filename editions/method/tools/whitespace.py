"""whitespace.py FILE.pdf [GAP=60] [FOOT=0.62]: the pages of a finished book with a white space of more than GAP points inside, or whose text ends above FOOT of the page: where to look by eye. Needs PyMuPDF.  Claude Opus 5.6 at effort max, 23 Dec 2026"""
import sys, fitz
f = sys.argv[1]; G = float(sys.argv[2]) if len(sys.argv) > 2 else 60; F = float(sys.argv[3]) if len(sys.argv) > 3 else .62
d = fitz.open(f)
for i, p in enumerate(d):
    B = sorted((b['bbox'][1], b['bbox'][3]) for b in p.get_text('dict')['blocks'] if b['type'] == 0) + sorted((x['rect'].y0, x['rect'].y1) for x in p.get_drawings()); B.sort(); y = None; gap = []
    for a, b in B:
        if y is not None and a - y > G: gap.append((round(y), round(a - y)))
        y = b if y is None else max(y, b)
    if y is None: print(i + 1, 'EMPTY'); continue
    if gap or y < F * p.rect.height: print(i + 1, 'gaps', gap, 'ends at %.2f' % (y / p.rect.height))
