# -*- coding: utf-8 -*-
"""conv.py: a paragraph -> text for the translator, and back. Works on a Book of rv.py. Claude Opus 5.6 at effort max, 23 Dec 2026.
In the translator's text {{D1: ...}} is a displayed formula (as it stands in the English edition where the two languages have the same number of them, else as in the original), {{N1}} the call of a note, \\Pg{235} a new page, \\Br{} the end of a paragraph of the original inside this one.
   python -I -B -X utf8 conv.py BOOK self       test: the present English, taken apart and put together again, gives the edition back
   python -I -B -X utf8 conv.py BOOK list       the chosen paragraphs; what stays by hand"""
import re, sys, json, os, collections
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__))); _a = sys.argv; sys.argv = ['rv']; import rv; sys.argv = _a
ARG = r'\{(?:[^{}]|\{(?:[^{}]|\{[^{}]*\})*\})*\}'
LAY = [r'\s+', r'%[^\n]*\n', r'\\(?:par|noindent|medskip|smallskip|bigskip|leavevmode|relax|begingroup|endgroup|centering|normalsize|small|footnotesize|clearpage|newpage|nobreak|displaystyle)(?![A-Za-z])', r'\\(?:nopagebreak|pagebreak|linebreak)(?:\[\d\])?', r'\\(?:vspace|Needspace|hspace)\*?' + ARG, r'\\(?:setcounter|addtocounter|setlength|hypertarget)' + ARG + r'\s*' + ARG,
       r'\\(?:hangindent|hangafter|abovedisplayskip|belowdisplayskip|abovedisplayshortskip|belowdisplayshortskip|parindent|parskip|jot|postdisplaypenalty)\s*=?\s*-?[\d.]+\s*(?:em|pt|ex|cm)?(?:\s*(?:plus|minus)\s*[\d.]+\s*(?:em|pt|ex|cm))*', r'\\(?:provide|renew|new|NoetherNew|NoetherRenew)command\*?\s*(?:\{\\[A-Za-z@]+\}|\\[A-Za-z@]+)(?:\[\d\])?(?:\[[^\]]*\])?\s*' + ARG, r'\\makeat(?:letter|other)',
       r'\\(?:section|subsection|subsubsection|paragraph|chapter)\*?\s*' + ARG, r'\\PaperStart' + (r'\s*' + ARG) * 3, r'\\hrule(?: width [\d.]+\s*cm)?', r'\\rule' + (r'\s*' + ARG) * 2, r'\\HistoryTarget' + ARG, r'\\label' + ARG]
class Conv:
    def __init__(C, B):
        C.B = B; c = B.c; C.lay = re.compile(r'(?:' + '|'.join(LAY + c.get('lay', [])) + r'|\\begin\{center\}.*?\\end\{center\}|\\begin\{flush(?:left|right)\}.*?\\end\{flush(?:left|right)\})*', re.S); C.suf = re.compile(r'(?:' + '|'.join(LAY[:5]) + r')*$')
        pg = [re.escape('\\' + q[0]) + (r'\s*' + ARG) * q[1] for q in c.get('page', [])]; C.layp = re.compile(r'(?:' + ('|'.join(pg) + '|' + C.lay.pattern if pg and c.get('pagelay') else C.lay.pattern + ('|' + '|'.join(pg) if pg else '')) + r')*', re.S)          # pagelay: true in every new book (a page mark between two pieces of layout is layout; the older order stopped there)
        C.pgs = re.compile(r'(?:\s|\\leavevmode|' + '|'.join(pg) + r')+$') if pg else None
        C.names = set(c.get('names', [])); C.space = c.get('spaced', []); C.unit_page = c.get('page_unit', True); C.by = c.get('oq', ['\\glqq{}', '\\grqq{}']); C._i = {}
    def head(C, b):
        """length of the layout at the beginning of a block; page marks in front of the first word belong to the text"""
        e = C.layp.match(b).end(); m = C.pgs.search(b, 0, e) if C.pgs else None
        if e < len(b.rstrip()) and m: e = m.start()                 # a page mark directly before the first word
        return e
    def flat(C, t): return ' '.join(re.sub(r'(?<!\\)%[^\n]*(?:\n[ \t]*|$)', '', t).split())
    def tidy(C, t, orig):
        """quotation marks, spaced type, section signs for the eye of the translator"""
        t = re.sub(r'\\leavevmode(?![A-Za-z])\s*', '', t); t = re.sub(r'\\qtext\{((?:[^{}]|\{(?:[^{}]|\{[^{}]*\})*\})*)\}', r'„\1“', t); t = re.sub(r'\\guillemotleft(?:\{\}|\s+|(?![A-Za-z]))', '„', t); t = re.sub(r'\\guillemotright(?:\{\})?', '“', t)
        if orig:
            if C.by[0] == '«': t = re.sub(r'“\s*([^“„«»]*?)\s*„', r'«\1»', t); t = re.sub(r'«\s+', '«', re.sub(r'\s+»', '»', t))          # Italian: also the marks the other way round, “ ... „
            t = t.replace(C.by[0], '„').replace(C.by[1], '“')
            for w in C.space:
                out = ''; i = 0
                for m in re.finditer(r'\\' + w + r'\{', t):
                    if m.start() < i: continue
                    e = rv.end(t, m.end() - 1); x = t[m.end():e - 1]; y = x if x.strip() in C.names else '\\emph{' + x + '}'; out += t[i:m.start()] + y; i = e
                t = out + t[i:]
            t = re.sub(r'\\(?:emph|textit)\{([^{}]*)\}', lambda m: m[1] if m[1].strip() in C.names else m[0], t)
        else: t = t.replace('``', '„').replace("''", '“')
        t = re.sub(r'\\S\\S~?', '§§ ', t); t = re.sub(r'\\S~?(?![A-Za-z])', '§ ', t); t = re.sub(r'(?<!\\)\\,', ' ', t); t = re.sub(r'(?<!\\)\\ ', ' ', t); return ' '.join(t.split())
    def tidyd(C, t, orig):
        """a display for the eye of the translator: two primes stay two primes"""
        return C.tidy(t, orig) if '``' in t else C.tidy(t.replace("''", '\x03'), orig).replace('\x03', "''")
    def cut(C, t, S, D, N, P, X, orig):
        """t with marks; D, N, P, X collect displays, notes, pages, dropped marks of this text"""
        out = []; i = 0; f = []
        for q in S:
            out.append(t[i:q.a]); i = q.b
            if q.k == 'inl': f.append(t[q.a:q.b]); out.append('\x01%d\x02' % (len(f) - 1))
            elif q.k == 'disp': D.append(t[q.a:q.b]); out.append(' {{D%d}} ' % len(D))
            elif q.k == 'note': N.append((t[q.a:q.key[0]], t[q.key[0]:q.key[1]], t[q.key[1]:q.b])); out.append('{{N%d}}' % len(N))
            elif q.k == 'page': P.append((q.key, t[q.a:q.b])); out.append(' \\Pg{%s} ' % q.key if (out[-1][-1:] in ('', ' ', '\n')) else '\\Pg{%s}' % q.key)
            elif q.k == 'drop': X.append((q.key, t[q.b:q.b + 60]))
        s = C.tidy(C.flat(''.join(out + [t[i:]])), orig); return re.sub('\x01(\\d+)\x02', lambda m: C.flat(f[int(m[1])]), s)
    def side(C, blocks, orig):
        """what a translator sees of some blocks: class with s (texts, one for each block), pre, suf, D, N, P, X, Nt (texts of the notes)"""
        class Z: pass
        z = Z(); z.D, z.N, z.P, z.X, z.s, z.pre, z.suf, z.Nt = [], [], [], [], [], [], [], []
        for b in blocks:
            h = C.head(b); f = C.suf.search(b, h).start() if h < len(b) else len(b); z.pre.append(b[:h]); z.suf.append(b[f:]); t = b[h:f]; z.s.append(C.cut(t, C.B.scan(t), z.D, z.N, z.P, z.X, orig))
        z.main = len(z.D)
        for k, (a, x, e) in enumerate(list(z.N)): z.Nt.append(C.cut(x, C.B.scan(x), z.D, z.N, z.P, z.X, orig))
        return z
    def item(C, x):
        if x.id in C._i: return C._i[x.id]
        B = C.B; g = C.side([B.UO[x.uo][2][i] for i in x.x], True); e = C.side([B.UE[x.ue][2][i] for i in x.y], False)
        class Z: pass
        I = Z(); I.x, I.g, I.e = x, g, e; I.dd = len(g.D) == len(e.D) and g.main == e.main; I.nn = len(g.N) == len(e.N)
        I.D = list(e.D) if I.dd else C.match(g.D, e.D); I.own = [] if I.dd else [k for k, d in enumerate(I.D) if d is None]; I.D = [d if d is not None else g.D[k] for k, d in enumerate(I.D)]
        for k, a, b in C.own_words().get(x.id, []):
            if I.D[k - 1].count(a) < 1: print('displays.tsv: not found P%04d D%d' % (x.id, k), a[:60])
            I.D[k - 1] = I.D[k - 1].replace(a, b)
        I.plain = ' \\Br{} '.join(s for s in g.s if s); I.empty = [k for k, s in enumerate(g.s) if not s]
        show = lambda s: re.sub(r'\{\{D(\d+)\}\}', lambda m: '{{D%s: %s}}' % (m[1], C.tidyd(C.flat(I.D[int(m[1]) - 1]), int(m[1]) - 1 in I.own)), s); I.show = show(I.plain); I.notes = [(k + 1, show(s), s) for k, s in enumerate(g.Nt)]; C._i[x.id] = I; return I
    def own_words(C):
        """corrections/displays.tsv: P0167.D1 TAB words in the display TAB English words (⏎ is a line break)"""
        if not hasattr(C, '_w'):
            C._w = {}; f = C.B.dir + 'corrections/displays.tsv'
            if os.path.exists(f):
                for l in open(f, encoding='utf8').read().split('\n'):
                    if l.strip() and l[0] != '#': k, a, b = [w.replace('⏎', '\n') for w in (l.split('\t') + [''])[:3]]; p, n = k.lstrip('P').split('.D'); C._w.setdefault(int(p), []).append((int(n), a, b))
        return C._w
    def match(C, a, b):
        """for each display of the original the display of the English that is the same formula, or None"""
        import difflib
        n = lambda t: re.sub(r'\\(?:begin|end)\{[a-z*]+\}(?:\{[^{}]*\})?|\\\[|\\\]|\\tag\*?|\\src[a-z]+|\\[,;:! ]|\\q?quad|\\displaystyle|&|\\\\(?:\[[^\]]*\])?|[\s{}~.,;]', '', t); A, E = [n(x) for x in a], [n(x) for x in b]; W = [[difflib.SequenceMatcher(None, x, y, autojunk=False).ratio() for y in E] for x in A]; out = [None] * len(a); j0 = 0
        for i in range(len(a)):
            c = [(W[i][j], j) for j in range(j0, len(b))]
            if c and max(c)[0] > .8: out[i] = b[max(c)[1]]; j0 = max(c)[1] + 1
        return out
    # ---- back
    CLOSE = re.compile(r'(?:(?<!\\)%[^\n]*|\\end\{(?![a-zA-Z]*matrix)[a-z*]+\}|\\\\(?:\[[^\]]*\])?|\s|\\right\.|\\tag\*?\{(?:[^{}]|\{[^{}]*\})*\}|\\[,;:!]|\\q?quad|\\footnotemark(?:\[\d+\])?|\\srcfnmark\{[^{}]*\}|\})\Z')
    def tail(C, d):
        """the closing sign of a display and the place behind it"""
        t = re.sub(r'\\\]$|\\end\{[a-z*]+\}$', '', d.strip())
        while C.CLOSE.search(t):
            if t[-1] == '}' and C.CLOSE.search(t)[0] == '}':              # only a group that stands by itself is entered, not an exponent or the argument of a command
                n = 0; j = len(t)
                while j > 0:
                    j -= 1
                    if j and t[j - 1] == '\\' and t[j] in '{}': j -= 1; continue
                    n += (t[j] == '}') - (t[j] == '{')
                    if not n: break
                if t.endswith('\\}') or re.search(r'(?:[_^}]|\\[A-Za-z]+\*?)\s*$', t[:j]): break
            t = C.CLOSE.sub('', t)
        m = re.search(r'(?<!\\)[.,;:]$', t)
        if m and t.endswith('\\right.'): m = None
        return (m[0], len(t)) if m else ('', len(t))
    def setend(C, d, p):
        q, i = C.tail(d); lead = len(d) - len(d.lstrip()); i += lead
        if q == p or (p == '.' and not q and re.search(r'\.\}?\)?$|\.\)\}$', d[:i])): return d
        if q and p == '.' and re.search(r'\.\}?\)?$', d[:i - 1]): return d[:i - 1] + d[i:]          # "etc." ends with its own full stop
        return d[:i - 1] + p + d[i:] if q else d[:i] + p + d[i:]
    def untidy(C, t): return re.sub(r'§§[ ~]?', r'\\S\\S~', re.sub(r'(?<!§)§[ ~]?(?!§)', r'\\S~', t.replace('„', '``').replace('“', "''").replace('”', "''")))
    def fill(C, I, s, notes, log=None):
        def d(m):
            n, p = int(m[1]), m[2]; x = I.D[n - 1].strip(); rest = m.string[m.end():m.end() + 60]
            if not p and C.tail(x)[0] in ('.', ',', ';') and re.match(r'(?:\\Pg\{[^{}]*\}\s*|\\(?:emph|textit|textbf|srcspaced)\{|\$|\\\(|\(|-+\s*|—|–|\s)*[A-Za-z0-9]', rest):          # the sentence runs on: the older display kept a sign of its own
                if log is not None: log.append((n, C.tail(x)[0], ''))
                x = C.setend(x, '')
            if p and C.tail(x)[0] != p:
                if log is not None: log.append((n, C.tail(x)[0], p))
                x = C.setend(x, p)
            return '\n' + x + '\n'
        def nn(m):
            k = int(m[1]) - 1; a, x, e = (I.e if I.nn and getattr(getattr(I, 'x', None), 'id', None) not in C.B.c.get('gnotes', []) else I.g).N[k]; t = notes.get(k + 1); return a + (C.fill(I, t, {}, log) if t is not None else x) + e
        def pg(m):
            k = [y for q, y in I.e.P + I.g.P if q == m[1]]; return k[0] if k else m[0]
        s = C.untidy(s); s = re.sub(r'\s*\{\{D(\d+)\}\}([.,;:]?)[ \t]*', d, s); s = re.sub(r'\{\{N(\d+)\}\}', nn, s); return re.sub(r'\\Pg\{([^{}]*)\}', pg, s).strip()
    def put(C, I, t, notes, log=None):
        """the English blocks of an item: [text of a block, ...]"""
        T = [s.strip() for s in t.split('\\Br{}')]; E = I.e; out = []
        for k, s in enumerate(T):
            f = C.fill(I, s, notes, log); pre = E.pre[k] if k < len(E.pre) else ''; suf = E.suf[k] if k < len(E.suf) else ''
            if k == len(T) - 1 and len(E.pre) > len(T): pre = pre + ''.join(E.pre[len(T):]).strip()
            pre = re.sub(r'(?<!\\)%[ \t]*$', '%\n', pre)                        # a comment sign at the end of the layout needs its line break
            m = re.match(r'\\footnotetext(?=\{)', f)                           # the note of a title, in front of the first sentence
            if m:
                j = m.end(); n = 0
                while True:
                    if f[j] == '\\': j += 2; continue
                    n += (f[j] == '{') - (f[j] == '}'); j += 1
                    if not n: break
                f = f[:j] + '%\n' + f[j:].lstrip()
            f = re.sub(r'^((?:\\[a-z]+\{)*)(?=\\(?:' + '|'.join(q[0] for q in C.B.c.get('page', [])) + r')\{)', r'\\leavevmode \1', f); f = re.sub(r'\{de-(?=p\d|noeth)', '{en-', f); out.append(pre + (' ' if re.search(r'\\[A-Za-z]+$', pre) and re.match(r'[A-Za-z]', f) else '') + f + suf)
        return out
    def chosen(C):
        c = C.B.c; lo, r = c.get('min', 25), c.get('ratio', 4); wh = set(c.get('whole', [])); no = set(c.get('leave', [])); out = []
        for x in C.B.items():
            if x.id in no: continue
            if c.get('skip') and re.match(r'(?:%%ITEM \S+\s*)?(?:\\Pg\{[^{}]*\}\s*)*(?:' + c['skip'] + ')', x.o.strip()): continue          # skip: headings, which are translated by hand
            I = C.item(x)
            if re.search(r'\\begin\{(?:tabular|landscape|adjustbox|longtable|minipage)|\\TableHead', I.plain if c.get('tables') else x.o): continue          # tables: true where a table inside a paragraph is wrapped as a display
            if re.search(r'\\(?:begin|end)\{center\}|\\Large', I.plain) and x.id not in c.get('take', []): continue          # take: paragraphs with a centered line that belongs to the sentence
            w = C.words(I.plain) if I.plain else 0
            if w >= lo and (x.key in wh or C.words(I.plain) / (1 + x.n('inl') + 3 * x.n('disp')) >= r) or w >= c.get('also', 10 ** 6): x.pw = w; out.append(x)          # also: paragraphs with few words for their formulas, from this many words on
        return out
    def words(C, s): return len(re.findall(r"[A-Za-zÀ-ÿ]{2,}", re.sub(r'\\[A-Za-z]+\*?|\{\{[DN]\d+\}\}', ' ', C.noform(s))))
    def noform(C, s):
        out = []; i = 0
        for q in C.B.scan(s):
            if q.k == 'inl': out.append(s[i:q.a]); i = q.b
        return ' '.join(out + [s[i:]])
    def forms(C, s): return collections.Counter(re.sub(r'\s', '', '\\(' + s[q.a:q.b][1:-1] + '\\)' if s[q.a] == '$' else s[q.a:q.b]) for q in C.B.scan(s) if q.k == 'inl')
def signs_in(t, cmds=()):
    """a full stop, comma or semicolon that landed behind a display goes into it; where the display has one already, it gets the sign of the new sentence and the second one goes"""
    def close(i):
        n = 0
        while i < len(t):
            if t[i] == '\\': i += 2; continue
            n += (t[i] == '{') - (t[i] == '}'); i += 1
            if not n: return i
        return len(t)
    names = '|'.join(sorted({re.escape((c if isinstance(c, str) else c[0]).lstrip('\\')) for c in cmds} | {'srcnumdisplay', 'srcdisplay', 'srcdisplaytwo', 'srcdisplayblock'}, key=len, reverse=True)); R = []
    for m in re.finditer(r'(?<!\{)\\(?:%s)(?![A-Za-z])(?:\[[^\]]*\])?' % names, t):
        j = m.end(); a = None
        while True:
            q = re.compile(r'(?:%[^\n]*\n)?[ \t]*\{').match(t, j)
            if not q: break
            a = q.end(); j = close(q.end() - 1)
        if a: R.append((a, j - 1, j))
    for m in re.finditer(r'\\\[(.*?)\\\]|\\begin\{(equation|align|gather|multline|displaymath)(\*?)\}(.*?)\\end\{\2\3\}', t, re.S): k = 1 if m[1] is not None else 4; R.append((m.start(k), m.end(k), m.end()))
    TAIL = re.compile(r'(?:\s+|\\end\{(?:aligned|gathered|array|cases|split|alignedat|adjustbox)\}|\\right\.|\\tag\*?\{(?:[^{}]|\{(?:[^{}]|\{[^{}]*\})*\})*\}|(?:\\text\{)?\\srcfnmark\{[^{}]*\}\}?|\\footnotemark(?:\[\d+\])?|\\hyperlink\{[^{}]*\}\{\\textsuperscript\{[^{}]*\}\}|\\q?quad|(?<!\\)\\[,; ]|~|(?<!\\)%[^\n]*\n|\\\\(?:\[[^\]]*\])?|\})\Z')
    n = 0
    for a, b, j in sorted(R, reverse=True):
        m = re.compile(r'((?:%[^\n]*\n|\s|\\endgroup|\\par\b|\\noindent\b|\{\}|\\NFolio\{\d+\}\{[^{}]*\}|\\srcfntext\{[^{}]*\}\{(?:[^{}]|\{(?:[^{}]|\{(?:[^{}]|\{[^{}]*\})*\})*\})*\}|\\footnotetext(?:\[\d+\])?\{(?:[^{}]|\{(?:[^{}]|\{(?:[^{}]|\{[^{}]*\})*\})*\})*\})*)([.,;:])(?=[\s\\]|$)').match(t, j)
        if not m or '\n\n' in m[1]: continue
        p = b
        while True:
            q = TAIL.search(t, a, p)
            if not q or q.start() < a or q[0] == '}' and t[a:p].count('{') >= t[a:p].count('}'): break
            p = q.start()
        rest = t[:m.start(2)] + t[m.end(2):]                    # the sign behind the display goes
        if t[p - 1] in '.,;:' and t[p - 2] != '\\': t = rest[:p - 1] + m[2] + rest[p:]
        elif re.search(r'(?:\\vdots|&)\Z|\\end\{(?:center|tabular|tabularx|picture|tikzpicture|figure|table)\*?\}\Z', t[a:p]): t = rest          # a table or drawing takes no sign
        else: t = rest[:p] + m[2] + rest[p:]
        n += 1
    return t, n

if __name__ == '__main__':
    B = rv.Book(sys.argv[1]); C = Conv(B); S = C.chosen()
    if sys.argv[2] == 'self':
        bad = 0; sp = lambda s: ' '.join(s.replace('\\S~', '§').replace('\\S', '§').replace('\\,', ' ').replace('\\ ', ' ').replace('~', ' ').split()); sp2 = lambda s: re.sub(r'\s*%\s*|\s+', '', re.sub(r'(?:\\protect\s*)?\\Example\{\d+\}', '', sp(s)).replace('§', ''))
        for x in S:
            I = C.item(x)
            class J: pass
            j = J(); j.D, j.e, j.g, j.nn = I.e.D, I.e, I.e, True; out = C.put(j, ' \\Br{} '.join(I.e.s), {k + 1: s for k, s in enumerate(I.e.Nt)}); a = sp2(''.join(out)).replace('\\leavevmode', ''); b = sp2(''.join(re.sub(r'(?<!\\)%[^\n]*(?:\n|$)', '', B.UE[x.ue][2][i]) for i in x.y).replace('\\leavevmode', ''))
            a = re.sub(r'(?<!\\)%[^\n]*', '', a)
            if a != b:
                bad += 1; k = next((i for i, (p, q) in enumerate(zip(a, b)) if p != q), min(len(a), len(b)))
                if bad <= 12: print(x.key, x.id, '\n   ', a[max(0, k - 50):k + 60], '\n   ', b[max(0, k - 50):k + 60])
        print(len(S), 'paragraphs;', bad, 'do not come back')
    if sys.argv[2] == 'list':
        print(len(S), 'paragraphs', sum(x.pw for x in S), 'words, notes', sum(len(C.item(x).notes) for x in S), 'words in them', sum(C.words(n[2]) for x in S for n in C.item(x).notes)); W = [x for x in S if not C.item(x).dd or not C.item(x).nn]; print('displays or notes differ:', len(W))
        for x in W: I = C.item(x); print('  ', x.key, x.id, 'D', len(I.g.D), len(I.e.D), 'own', [k + 1 for k in I.own], 'N', len(I.g.N), len(I.e.N), [C.flat(I.D[k])[:90] for k in I.own if re.search(r'\\(?:text|mbox|hbox|textrm)\{[^{}]*[a-zäöü]{3}', I.D[k])])
        c = collections.Counter()
        for x in S: c.update(re.findall(r'\\[A-Za-z]+\*?|\\[^A-Za-z\s]', C.noform(re.sub(r'\{\{D\d+\}\}', ' ', C.item(x).plain + ' ' + ' '.join(n[2] for n in C.item(x).notes)))))
        print(c.most_common(90))
