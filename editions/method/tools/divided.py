"""divided.py FILE.pdf [FROM TO]: the words divided at the ends of lines, for the pages FROM to TO, to be read through once: a book in another language whose LaTeX sets no language is divided by English rules, and no warning shows it (relati-ven, Coordinatena-xen).
   Needs PyMuPDF.   python -B -X utf8 divided.py book.pdf 5 243      Claude Opus 5.6 at effort max, 23 Dec 2026"""
import fitz, re, sys
d = fitz.open(sys.argv[1]); a, b = (int(sys.argv[2]), int(sys.argv[3])) if len(sys.argv) > 3 else (1, len(d)); W = []
for p in d.pages(a - 1, b):
    L = [''.join(s['text'] for s in l['spans']) for q in p.get_text('dict')['blocks'] if q['type'] == 0 for l in q['lines']]
    for x, y in zip(L, L[1:]):
        m = re.search(r'([A-Za-zÀ-ÿ]+)-\s*$', x); n = re.match(r'\s*([a-zà-ÿ]+)', y)
        if m and n: W.append(m[1] + '-' + n[1])
print(len(W)); print(' '.join(W))
