"""gaps.py BOOK: what may have fallen out when the new paragraphs were put back into the older English. Run it after take.py BOOK put.
   1. blocks of the original or of the older English that belong to no pair: nobody translated them, and the text around them was replaced
   2. headings that the older English had in a block and the new one has not
   3. paragraphs that became much shorter than the older English or than the original
   The notes are counted by notecount.py, the formulas and numbers by mathdiff.py. In Noether's papers this found a note on a title block, a heading and a paragraph of one sentence, which six readers and the comparison of the formulas had passed over.
   Claude Opus 5.6 at effort max, 23 December 2026."""
import re, sys, io, contextlib
NAME = sys.argv[1]; sys.path[:0] = [__import__('os').path.dirname(__import__('os').path.abspath(__file__))]; sys.argv = ['x']; import take
T = take.Take(NAME); B = T.B; keep = {}; T.frame = lambda fr: keep.update({x.id: (q, b) for x, rx, q, b in fr})
with contextlib.redirect_stdout(io.StringIO()): T.put()
it = B.items(); X = {x.id: x for x in it}
def bare(b): return re.sub(r'\\(?:PaperStart\{[^{}]*\}\{[^{}]*\}\{[^{}]*\}|NFolio\{[^{}]*\}\{[^{}]*\}|setcounter\{[^{}]*\}\{[^{}]*\}|par|noindent|medskip|smallskip|bigskip|relax|clearpage|newpage|Needspace\*?\{[^{}]*\}|vspace\*?\{[^{}]*\}|nopagebreak(?:\[\d\])?)(?![A-Za-z])|(?<!\\)%[^\n]*|\s', '', b)
def words(t):
    t = re.sub(r'\\begin\{tikzpicture\}.*?\\end\{tikzpicture\}', ' ', t, flags=re.S); t = re.sub(r'\$[^$]*\$|\\\(.*?\\\)|\\\[.*?\\\]|\\begin\{(equation|align|gather|multline)(\*?)\}.*?\\end\{\1\2\}', ' ', t, flags=re.S)
    t = re.sub(r'\\(?:begin|end|vspace|hspace|setcounter|PaperStart|NFolio|Example|renewcommand|providecommand|Needspace|HistoryTarget)\*?(?:\[[^\]]*\])?(?:\{[^{}]*\})*', ' ', t); return len(re.findall(r'[A-Za-zÀ-ÿ]{2,}', re.sub(r'\\[A-Za-z]+\*?|[{}\\~]', ' ', t)))
HEAD = re.compile(r'(?:\A|\n[ \t]*\n|\\noindent|\\nopagebreak(?:\[\d\])?|\\end\{center\}|\\medskip|\\smallskip|\\par|\\leavevmode)\s*(?:\\NFolio\{\d+\}\{\d+\})?\s*(?:\d+\.\s*|[A-Za-z]\)\s*)?((?:\\(?:emph|textbf|textit|srcspaced|section\*|paragraph|subsection\*)\{(?:[^{}]|\{[^{}]*\})*\}\s*)+)')
KO = {u[0]: n for n, u in enumerate(B.UO)}; KE = {u[0]: n for n, u in enumerate(B.UE)}; ox = {}; ey = {}; n = [0, 0, 0]
for x in it: ox.setdefault(x.key, set()).update(x.x); ey.setdefault(x.key, set()).update(x.y)
for k in KO:
    for tag, U, K, S in (('original', B.UO, KO, ox), ('English', B.UE, KE, ey)):
        for i, b in enumerate(U[K[k]][2] if k in K else []):
            if i not in S.get(k, ()) and bare(b): n[0] += 1; print('no partner: unit %s, %s, block %d: %s' % (k, tag, i, ' '.join(b.split())[:240]))
for p, (q, b) in keep.items():
    a, c = HEAD.findall(q), HEAD.findall(b)
    if len(a) > len(c): n[1] += 1; print('heading: P%04d unit %s: %s | new begins: %s' % (p, X[p].key, ' | '.join(' '.join(s.split())[:70] for s in a), ' '.join(b.split())[:90]))
    d, a, c = words(X[p].o), words(q), words(b)
    if a - c > 4 and c < .8 * a or c < .8 * d - 3: n[2] += 1; print('shorter: P%04d unit %s, words of the original %d, older English %d, new %d | %s' % (p, X[p].key, d, a, c, ' '.join(b.split())[:110]))
print('blocks without a partner %d, headings %d, much shorter %d' % tuple(n))
