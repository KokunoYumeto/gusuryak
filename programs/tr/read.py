# -*- coding: utf-8 -*-
"""The whole English of the Gusuryak beside the Chinese for a reader, with planted mistakes (the list is in tr/keys and not for the reader).
  python -B -X utf8 tr/read.py write     tr/read/part_1.txt ...; tr/read/GLOSSARY.txt; tr/keys/part_1.json ...
  python -B -X utf8 tr/read.py score     which planted mistakes the rows (tr/read/rows_1.tsv ...) name; the other rows into tr/read/found.tsv
Reads tr/sent.json, tr/first.json and tr/notes.tsv.      Claude Opus 5.6 at effort max, 28 December 2026"""
import json, random, re, sys; from pathlib import Path
R = Path(__file__).resolve().parent; D = R / 'read'; K = R / 'keys'; N = 6
P2 = [('dividend', 'divisor'), ('multiply', 'divide'), ('multiplied', 'divided'), ('multiplying', 'dividing'), ('upper', 'lower'), ('left', 'right'), ('greater', 'smaller'), ('sum', 'difference'), ('add', 'subtract'), ('added', 'subtracted'), ('before', 'after'), ('length', 'breadth'), ('height', 'depth'), ('diameter', 'circumference'), ('odd', 'even'), ('double', 'halve'),
      ('yin', 'yang'), ('sun', 'moon'), ('stars', 'starless sky'), ('numerator', 'denominator'), ('horizontal', 'vertical'), ('above', 'below'), ('base', 'height'), ('heaven', 'earth'), ('increase', 'decrease'), ('more', 'less'), ('first', 'last')]
SW = [(r'\b%s\b' % x, y) for a, b in P2 for x, y in ((a, b), (b, a))] + [(r'\bnot\b ', ''), (r'\bonly\b ', ''), (r'\ball\b', 'some'), (r'\beach\b', 'together'), (r'\bnever\b', 'often'), (r'\bsquare root\b', 'cube root'), (r'\bcube root\b', 'square root'), (r'\bnyang\b', 'jeon'), (r'\bcheok\b', 'chon'), (r'\bold\b', 'new')]
def load():
    A = json.load(open(R / 'first.json', encoding='utf-8')); S = json.load(open(R / 'sent.json', encoding='utf-8')); X = {str(x['u']): x for x in json.load(open(R / 'units.json', encoding='utf-8')) if 'u' in x}; T = {}
    for l in open(R / 'notes.tsv', encoding='utf-8'):
        r = l.rstrip('\n').split('\t'); u = str(int(re.sub(r'\D', '', r[1]) or 0)) if len(r) > 5 else None
        if u: T.setdefault(u, []).append(r[2:6])
    return A, [dict(u=u, s=s, x=X.get(u, {}), n=T.get(u, [])) for u, s in sorted(S.items(), key=lambda q: int(q[0]))]
def parts():
    A, L = load(); w = lambda x: len(x['s']) + len(A[x['u']]) / 3; tot = sum(map(w, L)); out = [[]]; s = 0
    for x in L:
        if s > tot / N * len(out) and x['x'].get('kind') in 'THSQ': out.append([])
        out[-1].append(x); s += w(x)
    return A, out
if __name__ == '__main__':
    A, P = parts()
    if sys.argv[1] == 'write':
        for n, L in enumerate(P, 1):
            rng = random.Random('gusuryak %d' % n); cand, key, used = [], {}, set()
            for x in L:
                e = A[x['u']]
                if len(re.sub(r'\\Com|[{}|‖○¶]', ' ', e).split()) < 22: continue
                for a, b in SW: cand += [(x['u'], m.start(), m.end(), b) for m in re.finditer(a, e)]
                cand += [(x['u'], m.start(), m.end(), None) for m in re.finditer(r'(?<![\d,/.])\d{2,3}(?:,\d{3})*(?![\d,]*\d|/)', e)]
            rng.shuffle(cand)
            for u, s, z, b in cand:
                w = A[u][s:z]
                if len(key) >= 8: break
                if u in key or w in used or (b is None and sum(1 for v in key.values() if v[3]) >= 2): continue
                if b is None:
                    d = list(w); j = [i for i in range(len(d) - 1) if d[i].isdigit() and d[i + 1].isdigit() and d[i] != d[i + 1] and not (i == 0 and d[1] == '0')]
                    if not j: continue
                    i = rng.choice(j); d[i], d[i + 1] = d[i + 1], d[i]; key[u] = [s, w, ''.join(d), True]
                else: key[u] = [s, w, b, False]
                used.add(w)
            t = []
            for x in L:
                e = A[x['u']]
                if x['u'] in key: s, w, b, _ = key[x['u']]; e = e[:s] + b + e[s + len(w):]
                t.append('\n'.join(['[P%04d] %s' % (int(x['u']), {'T': 'title', 'H': 'title of a chapter', 'S': 'heading', 'Q': 'problem', 'W': 'working, in small print', 'M': 'words beside a table or a figure', 'N': 'his own remark', 'R': 'table of the four rates', 'G': 'table', 'L': 'list', 'V': 'verse', 'C': 'caption'}.get(x['x'].get('kind'), 'text')), 'C: ' + x['s'], 'E: ' + e] + ['N: ' + ' | '.join(r) for r in x['n']]))
            (D / ('part_%d.txt' % n)).write_text('\n\n'.join(t) + '\n', encoding='utf-8', newline='\n'); json.dump(key, open(K / ('part_%d.json' % n), 'w', encoding='utf-8'), ensure_ascii=False); print(n, len(L), 'passages P%04d to P%04d' % (int(L[0]['u']), int(L[-1]['u'])), sum(map(len, t)), 'characters', len(key), 'planted')
        s = (R / 'instructions.txt').read_text('utf-8'); (D / 'GLOSSARY.txt').write_text(s[s.index('THE GLOSSARY'):s.index('Two examples.')].strip() + '\n', encoding='utf-8', newline='\n')
    else:
        rest = []; tot = hit = 0
        for n, L in enumerate(P, 1):
            f = D / ('rows_%d.tsv' % n)
            if not f.exists(): print(n, 'no rows'); continue
            key = json.load(open(K / ('part_%d.json' % n), encoding='utf-8')); got = set()
            for l in f.read_text('utf-8').split('\n'):
                q = [c.strip() for c in l.split('\t')] + [''] * 5
                if not q[0]: continue
                u = str(int(re.sub(r'\D', '', q[0]) or 0)); e = A.get(u, '')
                if u in key:
                    s, w, b, _ = key[u]; g = e[:s] + b + e[s + len(w):]; a = g.find(q[2])
                    if a >= 0 and a <= s <= a + len(q[2]):
                        got.add(u)
                        if q[3] and q[3] in e: continue
                rest.append(q[:5])
            tot += len(key); hit += len(got); print(n, len(got), 'of', len(key), 'planted found; missed', [(u, key[u][1:3]) for u in key if u not in got])
        (D / 'found.tsv').write_text('\n'.join('\t'.join(r) for r in rest) + '\n', encoding='utf-8', newline='\n'); print(hit, 'of', tot, 'planted mistakes found;', len(rest), 'other rows')
