r"""lists.py: reads the lists of products of Seki's Hatsubi sanpo out of the two texts, the kanbun and the English, as products of powers with a number in front.
   A list line such as 子位再乘羃。丑位。寅位相乘六十段 becomes 60 * 子^3 * 丑 * 寅. The program compares the two languages line by line.
   Claude Opus 5.6 at effort max, 27 December 2026."""
import re, sys, os
sys.stdout.reconfigure(encoding='utf-8')
D = dict(zip('零一二三四五六七八九', range(10))); U = {'十': 10, '百': 100, '千': 1000}
def num(s):
    """一十二萬千七百五十 = 121750"""
    tot = 0; sec = 0; d = 0
    for c in s:
        if c in D: d = D[c]
        elif c in U: sec += (d or 1) * U[c]; d = 0
        elif c == '萬': tot += (sec + d) * 10000; sec = d = 0
        else: raise ValueError(s)
    return tot + sec + d
N = '[零一二三四五六七八九十百千萬]'
NAME = r'(?:[子丑寅卯辰巳午未申酉戌亥甲乙丙丁戊己虛危室壁奎婁胃昴畢觜參井鬼柳星]位|大斜|甲斜|乙斜|丙斜|只云數|方)'
def kfac(s):
    """one factor: the name and its power"""
    m = re.fullmatch('(%s)(?:(再乘|%s+乘)?(羃))?' % (NAME, N), s)
    if not m: raise ValueError('factor ' + s)
    p = 1 if not m[3] else 2 if not m[2] else 3 if m[2] == '再乘' else num(m[2][:-1]) + 1
    if m[1] in ('大斜', '甲斜', '乙斜', '丙斜', '方') and not m[3]: raise ValueError('length without power ' + s)
    return m[1].replace('位', ''), p
def kline(s):
    s = s.replace('○', '').strip()
    m = re.fullmatch('(%s)(再|%s+)?自乘(%s+)段(?:得數寄.位)?' % (NAME, N, N), s)
    if m: return num(m[3]), {m[1].replace('位', ''): 2 if not m[2] else 3 if m[2] == '再' else num(m[2]) + 1}
    m = re.fullmatch('(.+)相乘(%s+)段(?:得數寄.位)?' % N, s)
    if not m or '。' not in m[1]: return None
    f = {}
    for x in m[1].split('。'): n, p = kfac(x); f[n] = f.get(n, 0) + p
    return num(m[2]), f
# ---- English
W = dict(zip('zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen'.split(), range(20)))
W.update(dict(zip('twenty thirty forty fifty sixty seventy eighty ninety'.split(), range(20, 100, 10))))
def enum(s):
    s = s.strip().lower()
    if s in ('once', 'twice'): return 1 if s == 'once' else 2
    s = re.sub(r'\s+times$', '', s); t = 0; c = 0
    for w in re.split(r'[\s-]+', s.replace(' and ', ' ')):
        if w == 'hundred': c = (c or 1) * 100
        elif w in ('thousand', 'million'): t += (c or 1) * {'thousand': 1000, 'million': 10 ** 6}[w]; c = 0
        elif w in W: c += W[w]
        else: raise ValueError('number ' + s)
    return t + c
EN = {'the large oblique side': '大斜', 'oblique side 甲': '甲斜', 'oblique side 乙': '乙斜', 'oblique side 丙': '丙斜', 'the first number given': '只云數', 'the side of the square': '方', 'the side': '方'}
def efac(s):
    s = s.strip(); p = 1
    m = re.fullmatch(r'the (square|cube) of (.+)', s); q = re.fullmatch(r'the power of (.+) formed by (\S+) multiplications', s)
    if m: p = {'square': 2, 'cube': 3}[m[1]]; s = m[2]
    elif q: p = enum(q[2]) + 1; s = q[1]
    m = re.fullmatch(r'the number in position (.)', s)
    if m: return [(m[1], p)]
    m = re.fullmatch(r'the numbers in positions (.+)', s)
    if m: return [(x, p) for x in re.findall(r'[\u4e00-\u9fff]', m[1])]
    if s in EN: return [(EN[s], p)]
    raise ValueError('factor ' + s)
def split(s):
    """the factors of a product, at the commas and 'and' that stand between factors"""
    s = re.sub(r'(positions )([^a-z]+?(?:, )?and .)', lambda m: m[1] + re.sub(r',? and |, ', '+', m[2]), s)
    return [x for x in re.split(r',\s+(?:and\s+)?|\s+and\s+', s) if x.strip()]
def eline(s):
    s = re.sub(r'\\footnote\{(?:[^{}]|\{[^{}]*\})*\}', '', s).replace('○', '').strip(); s = re.sub(r' Put the result in position .\.$', '', s); s = re.sub(r' and put the result in position .\.$', '.', s)
    m = re.fullmatch(r'(.+?)\. Take it ([a-z -]+)\.', s)
    if not m: return None
    n = enum(m[2]); b = m[1]; f = {}
    q = re.fullmatch(r'(Square|Cube) (.+)', b); r = re.fullmatch(r'Start with (.+?) and multiply by it (\S+) times', b); t = re.fullmatch(r'Multiply (?:together |(?=the numbers in positions .(?:,? and .)?$))(.+)', b); u = re.fullmatch(r'Multiply (.+?) by (the .+)', b)
    if q: F = [(x, {'Square': 2, 'Cube': 3}[q[1]]) for x, _ in efac(q[2])]
    elif r: F = [(x, enum(r[2]) + 1) for x, _ in efac(r[1])]
    elif t: F = [y for x in split(t[1]) for y in efac(x)]
    elif u:
        for k in re.finditer(r' by (?=the )', b[9:]):          # the place of 'by' that leaves two whole factors
            try: F = efac(b[9:9 + k.start()]) + [y for x in split(b[9 + k.end():]) for y in efac(x)]; break
            except ValueError: F = None
        if F is None: raise ValueError(b)
    else: return None
    for x, p in F: f[x] = f.get(x, 0) + p
    return n, f
HERE = os.path.dirname(os.path.abspath(__file__)).replace('\\', '/') + '/'
def units(path):
    t = open(path, encoding='utf-8').read(); M = [(m[1] + m[2], m[3], m.start(), m.end()) for m in re.finditer(r'(?m)^% (\w) (P\d+a?) · K([\d-]+)\n', t)]; out = {}
    for (i, k, a, b), nx in zip(M, M[1:] + [(0, 0, len(t), 0)]):
        s = t[b:nx[2]]; s = re.sub(r'(?s)\\begin\{tikzpicture\}.*?\\end\{tikzpicture\}', '[figure]', s); s = re.sub(r'(?m)(?<!\\)%.*$', '', s)
        s = re.sub(r'\\begin\{minipage\}\[t\]\{[^}]*\}\S*|\\end\{minipage\}|\\hfill|\\S(?:Leaf|Target)\{[^}]*\}(?:\{[^}]*\})?|\\SRelated\{[^}]*\}\{[^}]*\}|\\Needspace\{[^}]*\}|\\fontsize\{[^}]*\}\{[^}]*\}\\selectfont', '', s)
        s = re.sub(r'\\SCircle\{[^}]*\}\s?', '○', s); s = re.sub(r'\\(?:par|noindent|smallskip|medskip|bigskip|nobreak|begingroup|endgroup|centering|small|leavevmode|clearpage|raggedleft|raggedright)\b ?', '', s)
        out[i] = re.sub(r'\s+', ' ', s).strip()
    return out
def both(kan=HERE + 'kanbun.tex', eng=HERE + 'en.tex'):
    K, E = units(kan), units(eng); assert list(K) == list(E); R = {}; bad = 0
    for i in K:
        try: a = kline(K[i])
        except ValueError as x: print('?? kanbun', i, K[i], x); bad += 1; continue
        try: b = eline(E[i])
        except (ValueError, UnboundLocalError) as x: print('?? English', i, E[i], x); bad += 1; continue
        if a is None and b is None: continue
        if a != b: bad += 1; print('DIFFERENT', i, K[i], '|', E[i], '|', a, b); continue
        R[i] = a
    return K, E, R, bad
if __name__ == '__main__':
    K, E, R, bad = both(); print(len(R), 'products read in both languages,', bad, 'differences')
    for c, n in (('b', 'problems 3 and 4'), ('c', '5 to 7'), ('e', '12'), ('f', '13')): print('  ', n, sum(1 for i in R if i[0] == c))
    # the tallies 右…位相併 against the number of products before them
    cnt = 0
    for i in K:
        if i in R:
            if '○' in K[i]: cnt = 0
            cnt += 1
        m = re.match('右(%s+)位相併' % N, K[i].replace('○', ''))
        if m:
            ok = num(m[1]) == cnt; e = re.search(r'preceding ([a-z-]+) terms', E[i]); e = enum(e[1]) if e else None
            if not ok or e != cnt: print('TALLY', i, K[i], 'printed', num(m[1]), 'counted', cnt, 'English', e)
            cnt = 0
