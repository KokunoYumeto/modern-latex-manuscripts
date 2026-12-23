r"""hyphen_th.py TEXT.tex OUT.tsv: how to divide German words in the old spelling with th (Theil, Werth, Vermuthung), which the patterns for the spelling of 1901 break between t and h (Kreist-heilung).
Each word is divided as the same word without the h, by TeX's own patterns, and the h is put back; the result (word TAB divided word) goes into a \hyphenation{...} for German.
Greek words with th and words like ent-halten, Aufent-halt, Berühmt-heit are left to the patterns.   Needs pdflatex. Read the list before you use it.   python -I -B -X utf8 hyphen_th.py original.tex hyphenation.tsv   Claude Opus 5.6 at effort max, 23 Dec 2026"""
import re, subprocess, os, sys, tempfile
t = open(sys.argv[1], encoding='utf8').read(); t = re.sub(r'\\\[.*?\\\]|\$[^$]*\$', ' ', t, flags=re.S); t = re.sub(r'\\[A-Za-z]+', ' ', t)
W = sorted({x for x in re.findall(r'[A-Za-zÀ-ÿ]+', t) if re.search(r'[a-zäöü]th[a-zäöü]', x, re.I) and len(x) > 6}, key=str.lower)
W = [w for w in W if not re.search(r'arithm|mathe|method|theorem|theori|theoret|hypoth|biblioth|logarith|enthus|synthe|aufenth|enth[aä]|enthül|heit|mithin|joachims|gather|arithmé', w, re.I) or re.search(r'theil', w, re.I)]; W = [w for w in W if w.lower() != 'dorthin']
F = [(w, m.start() + 1) for w in W for m in [re.search(r'(?<=[a-zäöü])th(?=[a-zäöüA-Z])', w, re.I)]]          # where the h stands
def bare(w, i): return w[:i] + w[i + 1:]
d = tempfile.mkdtemp(); f = os.path.join(d, 'h.tex')
open(f, 'w', encoding='utf8').write('\\documentclass{article}\\usepackage[T1]{fontenc}\\usepackage{lmodern}\\begin{document}\\language\\csname l@german\\endcsname\\lefthyphenmin2\\righthyphenmin2\n' + '\n'.join('\\typeout{=%d}\\showhyphens{%s}' % (k, bare(w, i)) for k, (w, i) in enumerate(F)) + '\n\\end{document}\n')
subprocess.run(['pdflatex', '-no-shell-escape', '-interaction=nonstopmode', 'h.tex'], cwd=d, stdout=subprocess.DEVNULL)
L = open(os.path.join(d, 'h.log'), encoding='latin1').read(); out = []
for k, (w, i) in enumerate(F):
    m = re.search(r'\n=%d\n(.*?)(?=\n=%d\n|\Z)' % (k, k + 1), L, re.S); r = re.search(r'\\T1/lmr/m/n/10 ([^\n]*)', m[1]) if m else None
    if not r: print('no answer', w); continue
    s = re.sub(r'\^\^([0-9a-f]{2})', lambda q: chr(int(q[1], 16)), r[1]).strip(); b = bare(w, i)
    if s.replace('-', '') != b: print('differs', w, s); continue
    n = 0; q = ''          # put the h back behind the same letter
    for c in s:
        if c == '-': q += c; continue
        q += c; n += 1
        if n == i: q += w[i]
    out.append((w, re.sub(r't-h', '-th', q)))
open(sys.argv[2], 'w', encoding='utf8', newline='\n').write('\n'.join('\t'.join(x) for x in out) + '\n'); print(len(out), 'words'); print(' '.join(x[1] for x in out))
