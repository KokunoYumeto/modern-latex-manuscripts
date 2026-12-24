# -*- coding: utf-8 -*-
"""ends.py FILE.tex [PAGE]: displayed formulas that end without a sign although a new sentence (a capital letter) or the end of the paragraph follows. A narrower test than signs.py: what it lists is nearly always a full stop that is missing in print.
   PAGE: the command of the page marks (Pg). After Eisenstein's papers, where 47 full stops were missing behind displays. Claude Opus 5.6 at effort max, 24 Dec 2026"""
import re, sys
BR = r'\{(?:[^{}]|\{(?:[^{}]|\{[^{}]*\})*\})*\}'
D = re.compile(r'\\\[(.*?)\\\]|\\begin\{(gather\*?|align\*?|equation\*?|multline\*?)\}(.*?)\\end\{\2\}', re.S); TAG = re.compile(r'\\tag\*?' + BR + r'|\\Sic\{\d+\}|\\NoteMark(?:\{\})?|\\label\{[^{}]*\}|\\nonumber|\\notag')
def bare(x):
    """the display without number, marks and closing layout"""
    x = TAG.sub('', x); x = re.sub(r"”|''|“", '', x)
    while True:
        y = re.sub(r'(?:\\[,;:! ]|\\quad|\\qquad|\\end\{\w+\*?\}|\\right\\?[.}\])|]|\\endgroup|[{}\s]|\\text|\\mathrm)+$', '', x)
        if y == x: return x
        x = y
def rows(t, page='Pg'):
    for m in D.finditer(t):
        x = bare(m[1] or m[3]); a = re.sub(r'^\\endgroup', '', t[m.end():m.end() + 400]); c = re.sub(r'\\' + page + r'\{[^{}]*\}|\\NoteText' + BR + r'|%.*?\n', '', a); p = re.match(r'\s*\n\s*\n', c); c = re.sub(r"^(?:``|„|“|\\emph\{|\\textit\{|\(|\{)+", '', c.lstrip())
        if x and x[-1] in '.,;:?!': continue
        k = 'par' if p else 'cap' if re.match(r'[A-ZÄÖÜ]', c) else ''
        if k: yield k, m, x, c
if __name__ == '__main__':
    t = open(sys.argv[1], encoding='utf-8').read(); page = sys.argv[2] if len(sys.argv) > 2 else 'Pg'; n = {'par': 0, 'cap': 0}
    for k, m, x, c in rows(t, page):
        n[k] += 1; pg = re.findall(r'\\' + page + r'\{([^{}]*)\}', t[:m.start()]); print(k, 'p.', pg[-1] if pg else '?', '|', re.sub(r'\s+', ' ', (m[1] or m[3]))[-90:], '|', re.sub(r'\s+', ' ', c)[:60])
    print('at the end of a paragraph:', n['par'], '  before a capital letter:', n['cap'])
