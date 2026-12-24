# -*- coding: utf-8 -*-
"""req.py: the requests for the new English of a book (writes files, sends nothing). Claude Opus 5.6 at effort max, 23 Dec 2026.
   python -I -B -X utf8 req.py BOOK plan | write            the chosen paragraphs
   python -I -B -X utf8 req.py BOOK restplan | rest         only those that have no answer yet (a second pass); the lines in round brackets then show the new English around them -> batches/rest.jsonl
book.json: about (one sentence for the model), voice (files in ../authors), speakers {unit: who speaks there: FILE, FILE#SECTION (a part of a page with several people, headed ## SECTION), or several joined by +}, langs {unit: language, where it is not the language of the book; 'German and French' where both occur; P0123 for a single paragraph}, size (words in a request), id (short name)
text/titles.tsv: unit TAB title in English [TAB who speaks there, what the model has to know]; text/glossary.tsv: German TAB English TAB remark"""
import sys, re, json, os, collections
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__))); _a = sys.argv; sys.argv = ['rv']; import rv, conv; sys.argv = _a
HERE = os.path.dirname(os.path.abspath(__file__)) + '/'; VO = HERE + '../authors/'
def rows(f): return [l.split('\t') for l in open(f, encoding='utf8').read().split('\n') if l.strip() and l[0] != '#']
def page(name):
    if '+' in name: return '\n\n'.join(page(q) if i else page(q).replace('WHO ELSE IS TALKING', 'WHO IS TALKING', 1) for i, q in enumerate(name.split('+')))
    f, _, h = name.partition('#'); s = open(VO + f + '.md', encoding='utf8').read()
    if h: m = re.search(r'(?ms)^## %s\n(.*?)(?=^## |\Z)' % re.escape(h), s); assert m, name; return m[1].strip()
    return s.split('\n---\n')[1].strip()
def rules(): return dict(json.load(open(HERE + 'rules.json', encoding='utf8')), **MORE)
MORE = {'Latin': {'small': 'quidem, enim, autem, vero, igitur, scilicet, nimirum, plane, sane, tamen',
    'five': 'The author\'s voice is the heart of the work: see THE VOICE below. The first person singular is "I", the plural is "we"; the passive without a subject (videtur, constat, probatur) is whatever he would say today: "one", "you", "we", or an active verb.',
    'names': 'Names of persons stand in the form usual in English (Euclid, Gauss, Legendre, Euler, Viète, Cotes, De Moivre); inside titles and quotations they stay as printed. Titles of books cited by the author stay in their own language. "vir illustrissimus", "clarissimus", "celeberrimus" and the like are the courtesies of the time: "the illustrious", "the famous", as plain as English can bear them, one for one. "art." stays, "p." and "pag." are "p.", "cf." stays, "i. e." and "scilicet" are "that is".',
    'quant': '"non nisi" only, "quicunque" any, whatever, "unusquisque" each, "alteruter" one or the other, "uterque" both, "ne ... quidem" not even, "saltem" at least, "tantum" only.'},
    'Italian': {'small': 'infatti, invero, anzi, appunto, però, pure, dunque, ora, del resto, tuttavia, senonchè, comunque',
    'five': 'The author\'s voice is the heart of the work: see THE VOICE below. "Io" is "I", "noi" (nearly always only in the ending of the verb) is "we", the impersonal "si" is whatever he would say today: "one", "you", "we", a passive or an active verb.',
    'names': 'Names of persons stand in the form usual in English (Euclid, Riemann, Noether, Castelnuovo); inside titles and quotations they stay as printed. Numbers with a decimal comma get a decimal point. In English a person\'s theorem is named in the English way: "il teorema di Bertini" is "Bertini\'s theorem". Titles of books and papers cited by the author stay in their own language, and so do the names of the journals; the words and the months around them are translated. "pag." is "p.", "t." is "vol.", "cap." is "Chapter", "cfr." is "cf.", "l. c." is "loc. cit.", "cioè" is "that is" or "i.e.", "p. es." is "for example" or "e.g.", "ecc." is "etc.". Ordinal numbers with a raised letter, such as $4^{\\mathrm{o}}$, $7^\\circ$ or $1^{\\mathrm a}$, become words (fourth, first), without the dollar signs.',
    'quant': '"al più" at most, "almeno" at least, "se e soltanto se", "allora e allora soltanto" if and only if, "occorre e basta" it is necessary and sufficient, "soltanto", "non ... che" only, "qualunque", "qualsiasi", "qualsivoglia" any or arbitrary, "un solo" only one, "ciascuno" each, "in generale" in general, "di regola" as a rule. False friends: "eventuale" possible, that may be present, "eventualmente" possibly, "attualmente" at present, "sensibilmente" appreciably, "successione" sequence, "dimostrare" to prove, "porta", "importa" it implies, "risulta" it follows or it turns out, "riuscire" to turn out to be or to succeed.'}}
class Req:
    def __init__(R, name):
        R.B = rv.Book(name); R.C = conv.Conv(R.B); c = R.c = R.B.c; R.S = R.C.chosen(); f = R.B.dir + 'text/titles.tsv'; R.title = {r[0]: r[1] + (' [' + r[2] + ']' if len(r) > 2 and r[2] else '') for r in rows(f)} if os.path.exists(f) else {}
        R.gl = [(r + [''])[:3] for r in rows(R.B.dir + 'text/glossary.tsv')]; R.now = {}; R.cutat = 600
    def rest(R, N):
        """only what has no answer in N yet"""
        R.now = {k[0]: t for k, t in N.items() if k[1] == 0}; R.cutat = R.c.get('rest_context', 330); R.S = [x for x in R.S if x.id not in R.now]; R.c['size'] = R.c.get('rest_size', R.c.get('size', 7500))
    def speaker(R, x): d = R.c.get('speakers', {}); return d.get('P%04d' % x.id, d.get(x.key, (R.c['voice'] or [''])[0]))
    def lang(R, x): d = R.c.get('langs', {}); return d.get('P%04d' % x.id, d.get(x.key, R.B.lang))
    def nw(R, x): return x.pw + sum(R.C.words(n[2]) for n in R.C.item(x).notes)
    def parts(R):
        Q = []; size = R.c.get('size', 7500); sp = []
        for x in R.S:
            if (R.speaker(x), R.lang(x)) not in sp: sp.append((R.speaker(x), R.lang(x)))
        for g in sp:
            L = [x for x in R.S if (R.speaker(x), R.lang(x)) == g]; W = sum(R.nw(x) for x in L); n = max(1, round(W / size), -(-sum(len(R.C.item(x).show) for x in L) // 100000)); goal = W / n; cur = []; w = 0; k = 0; key = None
            for x in L:
                new = x.key != key; cw = sum(R.nw(y) for y in cur)
                if cur and k < n - 1 and W - w - cw >= goal * .5 and (cw >= goal * 1.13 or (new and cw >= goal * .84)): Q.append((g, cur)); w += cw; cur = []; k += 1
                cur.append(x); key = x.key
            Q.append((g, cur))
        return Q
    def instructions(R, g):
        g, lang = g if isinstance(g, tuple) else (g, R.B.lang); L = rules(); L = {k: ' '.join(L[q][k] for q in lang.split(' and ')) for k in ('small', 'five', 'names', 'quant')}; s = open(HERE + 'instructions_paragraphs.txt', encoding='utf8').read(); gl = '\n'.join('%s -> %s%s' % (a, b, '   (%s)' % c if c.strip() else '') for a, b, c in R.gl)
        s = s.replace('<<BOOK>>', R.c['about']).replace('<<LANGUAGE>>', lang).replace('<<FIVE>>', L['five']).replace('<<NAMES>>', L['names']).replace('<<QUANT>>', L['quant']).replace('<<ENGLISH>>', open(HERE + 'voice.txt', encoding='utf8').read().strip().replace('<<SMALL>>', L['small'])).replace('<<AUTHOR>>', '\nWHO SPEAKS HERE, AND HOW\n' + '\n\n'.join(page(v) for v in ([g] + [v for v in R.c['voice'] if v != g and R.c.get('all_voices')])) + '\n' if g else '').replace('<<GLOSSARY>>', gl).replace('<<LANGUAGE>>', lang)
        a = 'Words inside a display follow it as {{W3: das Product | und}}: translate each of them, in the same order, and write {{W3: the product | and}}.'
        assert s.count(a) == 1; lo = 'Here you translate the paragraphs that hold many formulas; the others have their English already. A line in round brackets shows you that English, often only its beginning and its end, or the head of a paper: read it, so that yours joins on, sounds the same and uses the same words for the same things; do not translate or repeat it.' if R.now else 'Paragraphs that hold hardly anything but formulas are left out; they have their English. A line in round brackets shows you that English, or the head of a paper: read it, so that yours joins on and uses the same words for the same things; do not translate or repeat it.'
        s = s.replace(a, 'Words inside a display are in English already. Words in \\text{...} or \\hbox{...} inside a formula of the running text are translated there; n^{\\text{ten}} is n^{\\text{th}}.\n<<LEFTOUT>>\nMarks inside a paragraph: \\Pg{235} is the beginning of page 235 of the print, \\Br{} the end of a paragraph of the print, {{N1}} the call of a footnote. Each stays exactly once, at the place in the English sentence that corresponds. The text of a footnote follows its paragraph under its own number, such as [P0894.N1], and is translated under that number.').replace('<<LEFTOUT>>', lo)
        a = '[P02] the translation of paragraph P02, on one line\n'; assert s.count(a) == 1; s = s.replace(a, a + '[P02.N1] the translation of the footnote, on one line\n')
        a = '2. Mathematics in the text ($...$) is copied'; assert s.count(a) == 1; s = s.replace(a, '2. Mathematics in the text ($ ... $ or \\( ... \\)) is copied')
        a = '3. Commands. \\emph{...}, \\textit{...}, \\so{...} (emphasis), \\Fn{1}{...} and \\footnote{...} (notes at the foot of the page) and other commands stay around the corresponding English words.'
        assert s.count(a) == 1; s = s.replace(a, '3. Commands. \\emph{...} and \\textit{...} are what the author stresses, \\textbf{...} is bold; they and other commands (\\item, \\textup{...}, \\textsc{...}, \\hyperlink{...}{...}, \\textsuperscript{8)}) stay around the corresponding English words. Quotation marks are „...“ in the text; write them so. The section sign stays: § 5 is § 5, §§ 4 und 5 is §§ 4 and 5. The ending of an ordinal number after a formula, $n$-te or $(n-1)$ter, is $n$th, $(n-1)$th.' + R.c.get('commands', ''))
        if g in R.c.get('she', []):                                 # the general text speaks of the author as he
            h, y = s.split('\nWHO SPEAKS HERE, AND HOW\n'); y0, y1 = y.split('\nBEFORE YOU ANSWER\n'); f = lambda t: re.sub(r'\b(he|his|him|himself|He|His|Him)\b', lambda m: {'he': 'she', 'his': 'her', 'him': 'her', 'himself': 'herself', 'He': 'She', 'His': 'Her', 'Him': 'Her'}[m[1]], t); f0 = f; f = lambda t: f0(re.sub(r'\bhis\b(?=\s*[.,;:)])', 'hers', t)); s = f(h) + '\nWHO SPEAKS HERE, AND HOW\n' + y0 + '\nBEFORE YOU ANSWER\n' + f(y1)
        assert '<<' not in s, re.findall('<<.*?>>', s); return s
    def between(R, a, b):
        it = R.B.items(); out = []
        for i in range(a, b):
            I = R.C.item(it[i])
            if it[i].id in R.now: out.append(re.sub(r'\{\{D(\d+)\}\}', lambda m: R.C.flat(I.D[int(m[1]) - 1]) if int(m[1]) <= len(I.D) else '', re.sub(r'\{\{N\d+\}\}|\\Pg\{[^{}]*\}|\\Br\{\}', '', R.now[it[i].id]))); continue
            if re.search(r'\\(?:begin|end)\{(?:center|landscape|tabular)|\\Large|\\TableHead', ' '.join(I.e.s)) or R.C.words(' '.join(I.e.s)) < 2: continue
            t = ' '.join(re.sub(r'\{\{D(\d+)\}\}', lambda m: R.C.flat(I.e.D[int(m[1]) - 1]), re.sub(r'\{\{N\d+\}\}', '', s)) for s in I.e.s if s)
            if t: out.append(t)
        t = ' / '.join(out); n = R.cutat; return t if len(t) <= 2 * n + 100 else t[:n] + ' [...] ' + t[-n:]
    def user(R, L):
        u = 'THE TEXT\n'; key = None; last = None; it = R.B.items()
        for x in L:
            if x.key != key: key = x.key; u += '\n(%s%s)\n' % ('%s %s: ' % (R.c.get('unit_name', 'Paper'), key) if key not in R.c.get('bare', []) else '', R.title.get(key, '')); first = next(y.id for y in it if y.key == key); last = first if last is None or it[last - 1].key != key else last
            if x.id > last:
                t = R.between(last, x.id)
                if t: u += '\n(%s)\n' % t
            I = R.C.item(x); u += '\n[P%04d] %s\n' % (x.id, I.show)
            for n in I.notes:
                if R.C.words(n[2]) >= 1: u += '[P%04d.N%d] %s\n' % (x.id, n[0], n[1])
            last = x.id + 1
        return u + '\nEND OF THE TEXT\n\nTranslate every one of these %d paragraphs and every footnote, each under its own number.' % len(L)
if __name__ == '__main__' and sys.argv[2] in ('plan', 'write', 'restplan', 'rest'):
    R = Req(sys.argv[1]); more = sys.argv[2].startswith('rest')
    if more: import take; R.rest(take.Take(sys.argv[1]).N)
    Q = R.parts(); tot = 0; out = []; os.makedirs(R.B.dir + 'requests', exist_ok=True); os.makedirs(R.B.dir + 'batches', exist_ok=True)
    for k, (g, L) in enumerate(Q, 1):
        i = '%s_%s%02d' % (R.c['id'], 'r' if more else '', k); w = sum(R.nw(x) for x in L); ins = R.instructions(g); u = R.user(L); inp = (len(ins) + len(u)) / 2.7; o = 38000 + sum(len(R.C.item(x).plain) + sum(len(n[2]) for n in R.C.item(x).notes) for x in L) / 2.8; c = inp * 1e-6 + o * 5e-6; tot += c
        print('%-8s %-8s %4d paragraphs %6d words  units %s - %s  input ~%6d  output ~%6d  ~$%.2f' % (i, g[0][:30] + ' ' + g[1][:2], len(L), w, L[0].key, L[-1].key, inp, o, c))
        open(R.B.dir + 'requests/%s.txt' % i, 'w', encoding='utf8', newline='\n').write(ins + '\n\n######## USER\n\n' + u)
        out.append(json.dumps({'custom_id': i, 'method': 'POST', 'url': '/v1/responses', 'body': {'model': 'gpt-6.2-sol', 'reasoning': {'effort': 'max'}, 'instructions': ins, 'input': [{'role': 'user', 'content': [{'type': 'input_text', 'text': u}]}], 'max_output_tokens': 128000}}, ensure_ascii=False))
    print('%d requests, %d words, about $%.2f; at most $%.2f' % (len(Q), sum(R.nw(x) for x in R.S), tot, sum((len(json.loads(o)['body']['instructions']) + len(json.loads(o)['body']['input'][0]['content'][0]['text'])) / 2.2e6 + 128000 * 5e-6 for o in out)))
    if sys.argv[2] in ('write', 'rest'): open(R.B.dir + 'batches/%s.jsonl' % ('rest' if more else 'voice'), 'w', encoding='utf8', newline='\n').write('\n'.join(out) + '\n')
