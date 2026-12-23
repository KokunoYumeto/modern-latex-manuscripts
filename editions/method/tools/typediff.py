"""typediff.py CONF.json [--sheet=UNIT] : phrases of the print in italics or letter-spaced type that our text does not mark, and the other way round (from words.json of typeface.py). Claude Opus 5.6 at effort max, 23 Dec 2026.
   OUT/diff.tsv: number, unit, page, kind (missing = the print stresses, our text does not; extra = the other way), note?, words, measures, position in the text"""
import json, sys, re
C = json.load(open(sys.argv[1], encoding='utf8')); A = json.load(open(C['out'] + '/words.json', encoding='utf8')); rows = []; tot = {}
def flag(m):
    if m['n'] < 2: return None
    sp = (m['k'] >= 3) or (m['n'] >= 4 and m['g'] >= .13)
    if sp: return 1
    if m['a'] is None or m['n'] < 3: return None
    if m['a'] >= 9 and (m['r'] or 0) >= 1.03: return 1
    if m['a'] <= 5: return 0
    return None
for u, M in A.items():
    for p in sorted({m['p'] for m in M}):
        for note in (0, 1):
            L = sorted((m for m in M if m['p'] == p and m['note'] == note), key=lambda m: m['i']); F = [flag(m) for m in L]
            for want, kind in ((1, 'missing'), (0, 'extra')):
                i = 0
                while i < len(L):
                    if F[i] == want and (L[i]['em'] == 1) != (want == 1) and L[i]['em'] != 2:
                        j = i
                        while j + 1 < len(L) and ((F[j + 1] == want or F[j + 1] is None) and (L[j + 1]['em'] == 1) != (want == 1)) and L[j + 1]['i'] - L[j]['i'] <= 3: j += 1
                        while F[j] is None: j -= 1
                        soft = lambda q: want == 1 and 0 <= q < len(L) and L[q]['em'] == 0 and L[q]['n'] <= 3 and L[q]['a'] is not None and L[q]['a'] >= 7
                        while soft(j + 1) and L[j + 1]['i'] - L[j]['i'] <= 2: j += 1
                        while soft(i - 1) and L[i]['i'] - L[i - 1]['i'] <= 2: i -= 1
                        R = L[i:j + 1]; good = [m for m in R if m['n'] >= 4 and flag(m) == want]
                        if good: rows.append([u, p, kind, 'note' if note else '', ' '.join(m['w'] for m in R), ' '.join('%s/%s/%s' % (m['a'], m['r'], m['g']) for m in R[:6]), str(R[0]['pos']), str(R[-1]['pos'])] + [R]); tot[u, kind] = tot.get((u, kind), 0) + 1
                        i = j + 1
                    else: i += 1
open(C['out'] + '/diff.tsv', 'w', encoding='utf8', newline='\n').write('\n'.join('\t'.join([str(k)] + [str(x) for x in r[:8]]) for k, r in enumerate(rows, 1)) + '\n')
print(len(rows), tot)
json.dump([dict(k=k, u=r[0], p=r[1], kind=r[2], note=r[3], w=r[4], box=[m['box'] for m in r[8]], pos=[r[8][0]['pos'], r[8][-1]['pos']]) for k, r in enumerate(rows, 1)], open(C['out'] + '/diff.json', 'w', encoding='utf8'), ensure_ascii=False)
