"""mathdiff.py BOOK [ENGLISH.tex] [MIN]: compares, paragraph by paragraph, the formulas of the original with those of the finished English: a display that was put in twice or lost, a sign or a letter that differs. The signs of all formulas of a paragraph are counted together, so that a formula may stand in a display in one language and in the line in the other. Then the numbers in round brackets: a label or a reference that was lost. Lists the paragraphs in which more than MIN signs differ (3). ENGLISH.tex: a finished file with the same paragraphs, otherwise the text made by take.py put. Claude Opus 5.6 at effort max, 23 Dec 2026."""
import sys, re, json
from collections import Counter
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
A = sys.argv[1:]; sys.argv = ['x']; import rv
B = rv.Book(A[0]); MIN = int(A[2]) if len(A) > 2 else 3; conf = B.c
AL = {'\\dfrac': '\\frac', '\\tfrac': '\\frac', **conf.get('same', {})}                                  # {"\\R": "\\varrho"}: commands that mean the same sign in the two files
SKIP = set(r'\quad \qquad \, \; \: \! \  \displaystyle \textstyle \left \right \bigl \bigr \Bigl \Bigr \big \Big \biggl \biggr \nonumber \limits \nolimits \hfill \hspace \vspace \smallskip \medskip \noindent \centering \begin \end \label \tag \cdot \ldots \cdots \dots \vdots \rcdots \mathrel \mathbin \mathop \hbox \mbox \text \textrm \mathrm \mathit \mathsf \operatorname \par \small \footnotesize \scriptstyle \, \/ \linewidth \makebox \relax \NFolio \Pg \Sic \srcfn \srcfnmark \footnote \, \par \notag \modu \mod \pmod \bmod \hline \strut \mathstrut \normalsize \srcnumdisplay \srcdisplay \srcdisplaytwo \srcdisplayblock \bmod'.split()) | {'\\ '}
def brace(t, i):
    """end of the group that opens at t[i] == '{' (a backslash protects the next character)"""
    n = 0
    while i < len(t):
        if t[i] == '\\': i += 2; continue
        n += (t[i] == '{') - (t[i] == '}'); i += 1
        if not n: return i
    return len(t)
def cut(t, rx, keep=None):
    """takes out every command found by rx together with its arguments in braces and brackets"""
    out = []; i = 0
    while True:
        m = rx.search(t, i)
        if not m: return ''.join(out) + t[i:]
        out.append(t[i:m.start()]); j = m.end()
        while j < len(t) and t[j] in '{[':
            j = brace(t, j) if t[j] == '{' else (t.find(']', j) + 1 or len(t))
        out.append(keep(m[0]) if keep else ' '); i = j
DISP = r'(?:equation|align|gather|displaymath|eqnarray|multline)\*?'
def maths(t):
    t = re.sub(r'(?<![\\])%.*', '', t); t = re.sub(r'\\\\(?:\[[^\]\\]*\])?', ' ', t)
    t = re.sub(r'\\begin\{%s\}' % DISP, ' \x01 ', t); t = re.sub(r'\\end\{%s\}' % DISP, ' \x02 ', t)
    for w in conf.get('disps', []) + ['srcnumdisplay', 'srcdisplay', 'srcdisplaytwo', 'srcdisplayblock']:      # displays made by a command of the book: the last argument is the formula
        w = w if isinstance(w, str) else w[0]; i = 0
        while True:
            m = re.compile(r'\\%s(?=\s*[\[{])(?:\s*\[[^\]]*\])?' % re.escape(w.lstrip('\\'))).search(t, i)
            if not m: break
            j = m.end(); G = []
            while True:
                q = re.compile(r'\s*\{').match(t, j)
                if not q: break
                e = brace(t, q.end() - 1); G.append(t[q.end():e - 1]); j = e
            M = [g for g in G if re.search(r'\\[a-zA-Z]|[=<>]', g)] or G[-1:]; t = t[:m.start()] + ' '.join(' \x01 ' + g + ' \x02 ' for g in M) + t[j:]; i = m.start() + 1
    t = cut(t, re.compile(r'\\(?:begin|end)(?=\{)')); t = cut(t, re.compile(r'\\(?:NFolio|PaperStart|Sic|Example|hspace|vspace|Needspace|label|tag|rule|hypertarget|hyperlink|vphantom|phantom|hphantom|genfrac)\*?(?=\{)'))
    t = cut(t, re.compile(r'\\(?:text|textrm|mbox|hbox|mathrm|operatorname|emph|textit|textup|textbf|makebox|parbox|raisebox|scalebox|resizebox|Go|intertext|shortintertext)\*?(?=[{\[])'), lambda w: ' ') if False else t
    out = []; mode = 0; i = 0; rx = re.compile(r'\\\(|\\\)|\\\[|\\\]|(?<!\\)\$\$?|\x01|\x02|\\[a-zA-Z]+|\\.|[^\s\\]')
    WORDS = {'\\text', '\\textrm', '\\mbox', '\\hbox', '\\mathrm', '\\operatorname', '\\emph', '\\textit', '\\textup', '\\textbf', '\\intertext', '\\shortintertext', '\\parbox'}
    def run(t):
        nonlocal mode
        i = 0
        while True:
            m = rx.search(t, i)
            if not m: return
            w = m[0]; i = m.end()
            if w in ('\\(', '\\[', '\x01'): mode = 1; continue
            if w in ('\\)', '\\]', '\x02'): mode = 0; continue
            if w in ('$', '$$'): mode = 0 if mode else 1; continue
            if mode and w in WORDS:                         # words inside a formula: only the formulas in them count
                while i < len(t) and t[i] in ' [': i = i + 1 if t[i] == ' ' else t.find(']', i) + 1
                if i < len(t) and t[i] == '{': j = brace(t, i); mode = 0; run(t[i + 1:j - 1]); mode = 1; i = j
                continue
            if mode: out.append(w)
    run(t); C = Counter()
    for w in out:
        w = AL.get(w, w)
        if w in SKIP or w in '{}&.,;:()[]~*%@': continue
        C[w] += 1
    return C
def numbers(t):
    """the numbers in round brackets of a paragraph, labels of displays and references together, and how many displays LaTeX numbers by itself"""
    t = re.sub(r'(?<![\\])%.*', '', t); auto = 0
    for m in re.finditer(r'\\begin\{(equation|align|gather|multline)\}(.*?)\\end\{\1\}', t, re.S): auto += not re.search(r'\\(?:tag|notag|nonumber)', m[2])
    t = re.sub(r'\\tag\*?\{\(?([^{}()]*)\)?\}', r'¦(\1)¦', t); t = re.sub(r'\\srcnumdisplay(?:\[[^\]]*\])?\{(?:\\[a-z]+\{)?\(([^{}()]*)\)\}+', r'¦(\1)¦', t); t = re.sub(r'\\(?:srcfn|srcfnmark|srcfntext|NoetherSrcNote|textsuperscript|footnotemark|footnotetext|hyperlink|hypertarget)(?:\[[^\]]*\])?\{[^{}]*\}', '', t)
    t = re.sub(r'\\(?:mathrm|textrm|textup|textnormal|textit|textbf|emph|text|rm|it|bf)(?![A-Za-z])|\\[,;!: ]|\\q?quad|[{}\s$~]', '', t); return Counter(re.findall(r'(?<![A-Za-z\d}\])])\((\d{1,3}(?:\^?[a-z])?)\.?\)', t)), auto
if __name__ == '__main__':
    import take
    T = take.Take(A[0]); keep = {}; old = T.frame; T.frame = lambda fr: keep.update({x.id: b for x, rx, q, b in fr}); T.put(); n = 0                 # the finished English of every new paragraph
    for x in B.items():
        e = keep.get(x.id, x.e); a, b = maths(x.o), maths(e); d1, d2 = a - b, b - a; k = sum(d1.values()) + sum(d2.values())
        if k > MIN: n += 1; print('P%04d %s %s differ %d of %d  only original: %s   only English: %s' % (x.id, x.key, 'new' if x.id in keep else 'old', k, sum(a.values()), dict(d1.most_common(7)), dict(d2.most_common(7))))
    print(n, 'paragraphs'); n = 0                      # labels of the displays and references to them
    for x in B.items():
        (a, i), (b, j) = numbers(x.o), numbers(keep.get(x.id, x.e)); lo, mo = a - b, b - a; k, l = sum(lo.values()), sum(mo.values())
        if k > j or l > i: n += 1; print('P%04d %s numbers: only original %s%s   only English %s%s' % (x.id, x.key, dict(lo), ' and %d by LaTeX' % i if i else '', dict(mo), ' and %d by LaTeX' % j if j else ''))
    print(n, 'paragraphs with other numbers')
