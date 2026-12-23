"""firstprint.py: the words of a paper in a later edition against its first printing (a machine-read text such as the Internet Archive's _djvu.txt, or a PDF with a text layer): finds the paper in the volume by itself and lists the places where the first printing has another real word, one more or one less. It shows misprints of the later edition, words of ours that are wrong, and what an editor changed; the page decides.
   python -B -X utf8 firstprint.py TEXT.tex UNIT[,UNIT...] FIRST.txt|FIRST.pdf [--all]      TEXT.tex: units behind lines %%ITEM NAME
   Claude Opus 5.6 at effort max, 23 Dec 2026"""
import sys, re, difflib, collections
A = [a for a in sys.argv[1:] if not a.startswith('--')]; ALL = '--all' in sys.argv
def unit(o, u): i = o.index('%%ITEM ' + u); j = o.find('%%ITEM ', i + 5); return o[i:j if j > 0 else len(o)]
def tex(t):
    """the running text without formulas, headings and the editors' notes; page marks stay as @123@"""
    t = re.sub(r'(?<!\\)%[^\n]*', '', t); t = re.sub(r'\\DWPage\{II\}\{(\w+)\}', r' @\1@ ', t); t = re.sub(r'\\(?:DWItemTitle|DWItemInline|DWDivTitle)(?:\{(?:[^{}]|\{[^{}]*\})*\})+', ' ', t)
    t = re.sub(r'\\begin\{(equation|align|gather|multline|alignat|flalign)(\*?)\}.*?\\end\{\1\2\}|\\\[.*?\\\]', ' ', t, flags=re.S); t = re.sub(r'\$[^$]*\$|\\\(.*?\\\)', ' ', t, flags=re.S)
    o = []; i = 0
    for m in re.finditer(r'\\footnote(?:text)?(?=\{)', t):
        if m.start() < i: continue
        j = m.end(); n = 0
        while True:
            if t[j] == '\\': j += 2; continue
            n += (t[j] == '{') - (t[j] == '}'); j += 1
            if not n: break
        s = t[m.end():j]; o += [t[i:m.start()], ' ' if re.search(r'\b(?:K|F|E\.\s*Sch|D)\.\s*\}\s*$|dieser Ausgabe|Werke', s) else ' ' + s + ' ']; i = j
    t = ''.join(o + [t[i:]]); t = re.sub(r'\\(?:DWSection|label|hspace\*?|vspace\*?|Needspace|DWHistTo\{[^}]*\}|begin|end|DWCrossNote)\{[^{}]*\}', ' ', t); return re.sub(r'\\[a-zA-Z]+\*?|[{}~\\]', ' ', t)
def norm(w): return w.replace('ß', 'ss').replace('ſ', 's').replace('fs', 'ss').replace('th', 't').replace('y', 'i').replace('ae', 'ä').replace('oe', 'ö').replace('ue', 'ü').replace('ii', 'ü').replace('é', 'e').replace('è', 'e').replace('ê', 'e').replace('â', 'a').replace('ç', 'c').replace('î', 'i').replace('c', 'k')
def bare(x): return re.sub(r'(.)\1', r'\1', re.sub(r'e', '', ''.join(x)))
W = re.compile(r"@\w+@|[A-Za-zÀ-ÿſ]{2,}")
def words(s): return [w for w in W.findall(s.replace('’', "'"))]
def read(f):
    if f.endswith('.pdf'):
        import fitz
        s = '\n'.join(p.get_text() for p in fitz.open(f))
    else: s = open(f, encoding='utf8', errors='replace').read()
    return re.sub(r'(\w)[-¬]\s*\n\s*(\w)', r'\1\2', s)
if __name__ == '__main__':
    o = open(A[0], encoding='utf8').read(); f = read(A[2]); V = [w for w in words(f) if w[0] != '@']; vn = [norm(w.lower()) for w in V]; cv = collections.Counter(vn); co = collections.Counter(norm(w.lower()) for w in words(tex(o))); pos = collections.defaultdict(list)
    for i, w in enumerate(vn): pos[w].append(i)
    for u in A[1].split(','):
        T = words(tex(unit(o, u))); page = ''; a = []; pg = []
        for w in T:
            if w[0] == '@': page = w.strip('@'); continue
            a.append(w); pg.append(page)
        an = [norm(w.lower()) for w in a]; H = collections.Counter()                          # the stretch of the volume: rare words vote for the distance
        for i, w in enumerate(an):
            if len(w) > 5 and len(pos.get(w, [])) in range(1, 9):
                for p in pos[w]: H[(p - i) // 400] += 1
        if not H: print(u, 'not found'); continue
        k = max(H, key=lambda x: H[x] + H[x + 1]); s = max(0, k * 400 - 300); e = min(len(V), s + len(a) + 1600); m = difflib.SequenceMatcher(None, an, vn[s:e], autojunk=False); B = m.get_matching_blocks(); hit = sum(x.size for x in B); lo = B[0].b; big = [x for x in B if x.size > 4]
        print('=====', u, len(a), 'words;', hit, 'the same in the first printing', '%.0f%%' % (100 * hit / max(1, len(a)))); n = 0
        for tag, i1, i2, j1, j2 in m.get_opcodes():
            if tag == 'equal' or not big or j2 < big[0].b or j1 > big[-1].b + big[-1].size: continue
            x, y = an[i1:i2], vn[s + j1:s + j2]
            if ''.join(x) == ''.join(y): continue
            known = lambda w: co[w] > 1 or cv[w] > 2 and len(w) > 5
            if bare(x) == bare(y): continue                                              # anderen/andern, Entwickelung/Entwicklung
            if not ALL:
                y2 = [w for w in y if known(w) and len(w) > 2]; x2 = [w for w in x if len(w) > 2]
                if tag == 'insert' and all(w in an[max(0, i1 - 14):i1 + 14] for w in y2): continue          # only moved
                if tag == 'delete' and all(w in vn[max(0, s + j1 - 14):s + j1 + 14] for w in x2): continue
                if tag == 'insert' and not (y2 and len(y2) >= .6 * len(y)): continue
                if tag == 'replace' and not (y2 and len(y2) >= .5 * len(y)): continue
                if tag == 'delete' and not x2: continue
                if i2 - i1 > 25 or j2 - j1 > 25: print('  p. %s  long stretch: %d words here, %d there: %s | %s' % (pg[min(i1, len(pg) - 1)], i2 - i1, j2 - j1, ' '.join(a[i1:i1 + 8]), ' '.join(V[s + j1:s + j1 + 8]))); continue
            n += 1; print('  p. %-4s %-34s | %-38s | ... %s' % (pg[min(i1, len(pg) - 1)], ' '.join(a[i1:i2])[:60] or '-', ' '.join(V[s + j1:s + j2])[:70] or '-', ' '.join(a[max(0, i1 - 5):i2 + 5])[:130]))
        print('  ', n, 'places')
