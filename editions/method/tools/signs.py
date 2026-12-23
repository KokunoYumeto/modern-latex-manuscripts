"""signs.py FILE.tex|FOLDER [--other]: the signs behind displayed formulas and stray signs in a finished text: two signs, a sign alone behind a display (it stands at the start of a line on the page), a full stop before a small letter, a comma before a new sentence, no sign at the end of a paragraph.
   The last four are rules of English; --other looks for the first kinds only. Many rows are false alarms: look at each.   python -I -B -X utf8 signs.py my_book/en      Claude Opus 5.6 at effort max, 23 Dec 2026"""
import re, sys, os
P = [a for a in sys.argv[1:] if not a.startswith('--')][0]; L = 'o' if '--other' in sys.argv else 'en'; FS = [P] if os.path.isfile(P) else [os.path.join(P, f) for f in sorted(os.listdir(P)) if f.endswith('.tex')]
DISP = re.compile(r'\\\[(.*?)\\\]|\$\$(.*?)\$\$|\\begin\{(equation|align|gather|multline|flalign)(\*?)\}(.*?)\\end\{\3\4\}', re.S)
MARK = re.compile(r'\\DWPage\{II\}\{[^{}]*\}|\\(?:Pg|NFolio|pagemark)(?:\{[^{}]*\})+|\\Sic\{\d+\}|\\leavevmode|\\noindent|\\par\b|~|%')
def tail(s):
    s = re.sub(r'\\tag\*?\{[^{}]*(?:\{[^{}]*\}[^{}]*)*\}|\\eqno\s*\(?[^\s]*|\\label\{[^{}]*\}|\\Sic\{\d+\}|\\(?:quad|qquad|,|;|!|:| )', '', s).rstrip()
    while s.endswith('}') or s.endswith('\\') or re.search(r'\\end\{\w+\*?\}$', s): s = re.sub(r'(\\end\{\w+\*?\}|\}|\\)$', '', s).rstrip()
    return s
n = 0; C = {}
for f in FS:
    t = open(f, encoding='utf8').read(); f = os.path.basename(f); D = list(DISP.finditer(t))
    for k, m in enumerate(D):
        body = next(x for x in (m[1], m[2], m[5]) if x is not None); e = tail(body); last = re.search(r'[.,;:]+$', e); last = last[0] if last else ''
        nx = t[m.end():(D[k + 1].start() if k + 1 < len(D) else len(t))]; blank = bool(re.match(r'\s*?\n\s*\n', nx)); a = MARK.sub(' ', nx).strip(); why = ''
        if len(last) > 1 and not last.startswith('..'): why = 'two signs ' + last
        elif re.search(r'(?<!\.)\.\.$', e): why = 'two stops'
        elif re.match(r'[.,;:](\s|$)', a): why = 'sign alone behind the display: ' + a[:12].replace('\n', ' ')
        elif a and last == '.' and re.match(r'(?:\$[^$]*\$\s*)?[a-zäöü]', a) and L == 'en': why = 'stop, then a small letter'
        elif a and last == ',' and re.match(r'(The|This|These|If|We|Here|So|But|And|Since|For|Now|It|In|Let|Thus|Hence)\b', a) and L == 'en': why = 'comma, then a new sentence'
        elif not last and a and re.match(r'(The|This|These|If|We|So|But|Since|Now|It|In|Let|Thus|Hence|From|To|Here)\b', a) and L == 'en': why = 'no sign, then a new sentence'
        if not why and L == 'en' and not last and '\\text' not in e[-14:] and (blank or not a) and (not a or re.match(r'[A-Z\\$]', a)): why = 'no sign at the end of a paragraph'
        if not why and L == 'en' and last == ',' and (blank or not a): why = 'comma at the end of a paragraph'
        if why: n += 1; C[why.split(':')[0]] = C.get(why.split(':')[0], 0) + 1; print('%-22s %-30s | %s | %s' % (f[:-4], why, e[-60:].replace('\n', ' '), a[:70].replace('\n', ' ')))
    for m in re.finditer(r'(?m)^\s*[.,;:]\s*$', t): n += 1; print('%-22s a line with nothing but a sign: %r' % (f[:-4], t[max(0, m.start() - 60):m.end() + 40]))
print(n, C)
