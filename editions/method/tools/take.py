# -*- coding: utf-8 -*-
"""take.py: the new English of a book, received, checked, put back. Claude Opus 5.6 at effort max, 23 Dec 2026.
   python -I -B -X utf8 take.py BOOK raw FILE.jsonl    answers/ID.txt, answers/ID.notes.tsv, tokens and cost
   python -I -B -X utf8 take.py BOOK check             every paragraph against the original: marks, formulas, commands, words left in the other language -> checks/take.txt
   python -I -B -X utf8 take.py BOOK put               english/en.tex; what could not be put in, the anchors that want a place by hand, closing signs of displays that changed (checks/ends.txt),
                                                       headings, targets, links, notes, page marks and bold type that a paragraph lost or got twice (checks/structure.txt)
corrections/after.tsv: paragraph[.Nn] TAB old TAB new TAB why, entered into the answers when they are read"""
import sys, re, json, glob, collections, os
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__))); _a = sys.argv; sys.argv = ['x']; import rv, conv, req; sys.argv = _a
MARK = re.compile(r'\\Pg\{([^{}]*)\}|\\Br\{\}')
FRAME = re.compile(r'\\(?:(?:sub)*section|paragraph|chapter|HistoryTarget|hypertarget|hyperlink|href|label|ref|eqref|footnotemark|footnotetext|footnote|srcfnmark|srcfntext|srcfn|PairedNote|NoetherSrcNote|addtocounter|setcounter|textbf|bfseries|textsc|Needspace|begin\{(?:center|quote|quotation|enumerate|itemize|theorem|minipage|tabular)\})(?![A-Za-z])')
LEFT = {'de': r'\b(?:und|der|die|das|den|dem|des|nicht|wird|werden|ist|sind|eine|einer|eines|einen|durch|welche[rsnm]?|auch|oder|wenn|dass|daß|für|von|nach|über|zwischen|bzw|vgl)\b', 'fr': r'\b(?:les|une|dans|pour|avec|sur|cette|est|que|qui|des|du|par|sont|aux)\b', 'it': r'\b(?:della|che|nella|delle|degli|una|sono|per|con|questo|questa|dalla)\b', 'la': r'\b(?:quae|esse|sunt|est|autem|quod|sive|ita|ut)\b'}
def tidy(t):
    """small forms made even in the whole book ("tidy": true in book.json): § without a full stop, dashes inside a sentence without spaces (one that parts two topics keeps them), decimal points"""
    t = re.sub(r'(§|\\S(?![A-Za-z]))\s*\.\s*~?\s*', r'\1~', t); t = re.sub(r'(?<=[^\s.!?:;(])[ ~]+---[ ~]+(?=[^\s])', '---', t); return re.sub(r'(\d)\{,\}(?=\d)', r'\1.', t)
class Take:
    def __init__(T, name):
        T.R = req.Req(name); T.B = T.R.B; T.C = T.R.C; T.S = T.R.S; T.d = T.B.dir; T.N = T.answers(); T.lang = {'German': 'de', 'French': 'fr', 'Italian': 'it', 'Latin': 'la'}.get(T.B.lang, T.B.lang)
    def answers(T):
        N = {}
        for f in sorted(glob.glob(T.d + 'answers/*.txt')):
            t = open(f, encoding='utf8').read(); a, z = t.find('=====BEGIN====='), t.find('=====END=====')
            if a < 0 or z < 0: print('no BEGIN/END in', f); z = len(t) if z < 0 else z; a = max(a, 0)
            for m in re.finditer(r'(?ms)^\[P(\d+)(?:\.N(\d+))?\] ?(.*?)(?=^\[P\d+(?:\.N\d+)?\]|\Z)', t[a + 15:z]): N[int(m[1]), int(m[2] or 0)] = ' '.join(m[3].split())
        if T.B.c.get('tidy'): N = {k: tidy(t) for k, t in N.items()}
        fx = T.d + 'corrections/after.tsv'
        if os.path.exists(fx):
            for l in open(fx, encoding='utf8').read().split('\n'):
                if not l.strip() or l[0] == '#': continue
                k, a, b = l.split('\t')[:3]; p, _, n = k.lstrip('P').partition('.'); key = int(p), int(n.lstrip('N') or 0); c = N.get(key, '').count(a)
                if c != 1: print('correction', k, 'occurs', c, 'times:', a[:80]); continue
                N[key] = N[key].replace(a, b)
        return N
    def cmds(T, t): t = T.C.noform(t); return collections.Counter(re.findall(r'\\[A-Za-z]+\*?|\{\{[DN]\d+\}\}|\\\\', t))
    def check(T):
        N, C = T.N, T.C; out = []; n = 0; K = collections.Counter(); IGN = ('\\textsuperscript', '\\Pg', '\\Br', '\\srcspaced', '\\textemdash', '\\S', '\\emph', '\\textit')
        for x in T.S:
            I = C.item(x); t = N.get((x.id, 0)); a = I.plain; say = lambda *z: (out.append('P%04d %s %s' % (x.id, x.key, ' '.join(map(str, z)))), K.update([z[0]]))
            if t is None: say('MISSING'); continue
            n += 1; m0, m1 = [m[0] for m in MARK.finditer(a)], [m[0] for m in MARK.finditer(t)]
            if m0 != m1: say('PAGE MARKS', m0, m1)
            d0, d1 = re.findall(r'\{\{[DN]\d+\}\}', a), re.findall(r'\{\{[DN]\d+\}\}', t)
            if d0 != d1: say('DISPLAYS' if sorted(d0) != sorted(d1) else 'ORDER', d0, d1)
            f0, f1 = C.forms(a), C.forms(t)
            if f0 != f1: say('FORMULAS -%s +%s' % (list((f0 - f1).elements())[:5], list((f1 - f0).elements())[:5]))
            c0, c1 = T.cmds(a), T.cmds(t); [c.pop(q, 0) for c in (c0, c1) for q in IGN]
            if c0 != c1: say('COMMANDS -%s +%s' % (dict(c0 - c1), dict(c1 - c0)))
            e0, e1 = [sum(T.cmds(q)[w] for w in ('\\emph', '\\textit')) for q in (a, t)]
            if e0 != e1: say('STRESS %d -> %d' % (e0, e1))
            if t.count('{') - t.count('}') != a.count('{') - a.count('}') or t.count('\\(') != t.count('\\)') or len(re.findall(r'(?<!\\)\$', t)) % 2: say('BALANCE')
            p = re.sub(r'„[^“]*“|\\(?:emph|textit)\{[^{}]*\}', ' ', C.noform(t)); w = re.findall(LEFT.get({'German': 'de', 'French': 'fr', 'Italian': 'it', 'Latin': 'la'}.get(T.R.lang(x), T.lang), '$^'), p)
            if len(w) > 1: say('OTHER LANGUAGE', w[:8])
            r = C.words(t) / max(1, x.pw)
            if x.pw > 24 and not .85 < r < 1.65: say('LENGTH %.2f (%d words)' % (r, x.pw))
            for q in I.notes:
                u = N.get((x.id, q[0]))
                if C.words(q[2]) and u is None: say('NOTE MISSING', q[0])
                if u and C.forms(u) != C.forms(q[2]): say('NOTE FORMULAS', q[0], dict(C.forms(q[2]) - C.forms(u)), dict(C.forms(u) - C.forms(q[2])))
                if u and re.findall(r'\{\{D\d+\}\}', u) != re.findall(r'\{\{D\d+\}\}', q[2]): say('NOTE DISPLAYS', q[0])
        os.makedirs(T.d + 'checks', exist_ok=True); open(T.d + 'checks/take.txt', 'w', encoding='utf8', newline='\n').write('\n'.join(out) + '\n'); print(n, 'of', len(T.S), 'paragraphs;', dict(K)); return out
    def anchor(T, x, new):
        """the marks taken out for the translator (examples of the glossary) go back in front of their word; what finds no place is reported"""
        I = T.C.item(x); left = []
        for key, after in I.e.X:
            cmd = next(q for q in T.B.c.get('drop', [])); s = '\\protect\\%s{%s}' % (cmd[0], key)
            if any(s in b for b in new): continue                   # placed by hand in after.tsv
            w = re.sub(r'\s+', ' ', after).strip(); w = re.sub(r'^(?:``|\\emph\{|\\textit\{|\\srcspaced\{)', '', w); W = re.findall(r"[A-Za-zÀ-ÿ'-]+", re.split(r'[$\\({]', w)[0]); ok = False
            for n in range(min(4, len(W)), 0, -1):
                rx = re.compile(r'(?<![A-Za-z{\\])' + r'\s+'.join(map(re.escape, W[:n])), re.I)
                if n == 1 and len(W[0]) < 5: continue
                for k, b in enumerate(new):
                    S = T.B.scan(b); hit = [m for m in rx.finditer(b) if not any(q.a <= m.start() < q.b for q in S if q.k != 'note')]
                    if hit: m = hit[0]; new[k] = b[:m.start()] + s + b[m.start():]; ok = True; break
                if ok: break
            if not ok: left.append((x.id, x.key, key, w[:50]))
        return left
    def put(T):
        N, C, B = T.N, T.C, T.B; log = []; done = 0; left = []; anc = []; fr = []; E = [list(u[2]) for u in B.UE]
        for x in T.S:
            t = N.get((x.id, 0)); I = C.item(x)
            if t is None: left.append((x.id, 'no answer')); continue
            if sorted(re.findall(r'\{\{[DN]\d+\}\}', t)) != sorted(re.findall(r'\{\{[DN]\d+\}\}', I.plain)) or t.count('\\Br{}') != I.plain.count('\\Br{}') and x.id not in B.c.get('moved', []): left.append((x.id, 'marks')); continue          # moved: a part of the paragraph was put into its neighbor by hand
            nt = {q[0]: N[x.id, q[0]] for q in I.notes if (x.id, q[0]) in N}; l = []; new = C.put(I, t, nt, l); log += [(x.id, x.key) + y for y in l]; anc += T.anchor(x, new); U = E[x.ue]; y = x.y
            fr.append((x, FRAME, '\n\n'.join(U[j] for j in y), '\n\n'.join(new)))
            for k, j in enumerate(y): U[j] = new[k] if k < len(new) else ''
            if len(new) > len(y): U[y[-1]] = '\n\n'.join(new[len(y) - 1:])
            done += 1
        s = ''.join(''.join(b + q for b, q in zip(bl, u[3] + [''])) for bl, u in zip(E, B.UE)); s = re.sub(r'\n[ \t]*\n(?:[ \t]*\n)+', '\n\n', s); s, moved = conv.signs_in(s, B.c.get('disps', [])); print('closing signs moved into their displays:', moved); T.balance(''.join(''.join(b + q for b, q in zip(u[2], u[3] + [''])) for u in B.UE), s); os.makedirs(T.d + 'english', exist_ok=True); open(T.d + 'english/en.tex', 'w', encoding='utf8', newline='\n').write(s)
        open(T.d + 'checks/ends.txt', 'w', encoding='utf8', newline='\n').write('\n'.join('P%04d %s D%d %r -> %r' % y for y in log) + '\n'); print(done, 'paragraphs put in,', len(left), 'left as they were', left[:20], '; closing signs of displays changed:', len(log)); print('anchors without a place:', len(anc)); [print('  ', a) for a in anc[:80]]; T.frame(fr)
    def balance(T, a, b):
        """braces and groups, paper by paragraph group: what the older English has balanced has to be balanced in the new one"""
        def cnt(t): t = re.sub(r'(?<!\\)%[^\n]*|\\[{}]', '', t.replace('\\\\', '')); return t.count('{') - t.count('}'), len(re.findall(r'\\(?:begingroup|bgroup)\b', t)) - len(re.findall(r'\\(?:endgroup|egroup)\b', t))
        rx = re.compile(T.B.c['unit'], re.M) if isinstance(T.B.c.get('unit'), str) else None; P = lambda t: ([t[i:j] for i, j in zip([m.start() for m in rx.finditer(t)], [m.start() for m in rx.finditer(t)][1:] + [len(t)])] if rx else [t]) or [t]
        for k, (x, y) in enumerate(zip(P(a), P(b)), 1):
            if cnt(x) != cnt(y): print('UNBALANCED part %d (braces, groups): before %s, now %s: %s' % (k, cnt(x), cnt(y), y[:60].replace('\n', ' ')))
    def frame(T, fr):
        """the commands that carry the frame of the page, paragraph by paragraph: older English against the new one; what the original has too is no loss"""
        out = []; K = collections.Counter(); W = {r.split('\t')[0] for r in open(T.d + 'corrections/frame_ok.tsv', encoding='utf8').read().split('\n') if r.strip()} if os.path.exists(T.d + 'corrections/frame_ok.tsv') else set()
        for x, rx, a, b in fr:
            c0, c1, c2 = [collections.Counter(rx.findall(re.sub(r'(?<!\\\\)%[^\n]*', '', q))) for q in (a, b, x.o)]
            lo, mo = c0 - c1, c1 - c0
            if (lo or mo) and 'P%04d' % x.id not in W:
                same = c1 == c2; K.update((('-' if same else '-- ') + k for k in lo)); K.update((('+' if same else '++ ') + k for k in mo)); out.append('P%04d %s\tlost %s\tmore %s\t%s' % (x.id, x.key, dict(lo), dict(mo), 'as in the original' if same else 'original %s' % dict(c2)))
        open(T.d + 'checks/structure.txt', 'w', encoding='utf8', newline='\n').write('\n'.join(out) + '\n'); print('frame changed in', len(out), 'paragraphs (checks/structure.txt):', dict(K))
if __name__ == '__main__':
    name, act = sys.argv[1:3]; d = rv.R + name + '/'
    if act == 'raw':
        tot = 0; os.makedirs(d + 'answers', exist_ok=True)
        for l in open(sys.argv[3], encoding='utf8'):
            r = json.loads(l); i = r['custom_id']; b = r['response']['body']; u = b['usage']; t = ''.join(c['text'] for o in b['output'] if o['type'] == 'message' for c in o['content']); ca = u['input_tokens_details'].get('cached_tokens', 0)
            c = (u['input_tokens'] - ca) * 1e-6 + ca * 1e-7 + u['output_tokens'] * 5e-6; tot += c; open(d + 'answers/%s.txt' % i, 'w', encoding='utf8', newline='\n').write(t)
            m = re.search(r'=====NOTES=====\n(.*?)\n?=====END NOTES=====', t, re.S); open(d + 'answers/%s.notes.tsv' % i, 'w', encoding='utf8', newline='\n').write((m[1] if m else '') + '\n')
            print('%-12s %-10s in %6d (cached %6d) out %6d (thinking %6d) $%.3f' % (i, b['status'], u['input_tokens'], ca, u['output_tokens'], u['output_tokens_details']['reasoning_tokens'], c), b.get('incomplete_details') or '')
        print('together $%.2f' % tot)
    if act == 'check': print('\n'.join(Take(name).check()[:200]))
    if act == 'put': Take(name).put()
