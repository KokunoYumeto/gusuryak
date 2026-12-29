# -*- coding: utf-8 -*-
"""The Gusuryak in numbered passages: reads the columns (text/), the division (tr/divide_A.txt, divide_B.txt) and writes tr/units.json: [{u, kind, zh, at, to, vol} | {board: id, at}].
Small print stands in 〔 〕; in tables the rows are divided by ‖ and the cells by |. Where the division gives the words of a passage in another order than the columns, the program checks that they are the same words.
  python -B -X utf8 tr/units.py [show FROM TO]
Claude Opus 5.6 at effort max, 28 December 2026"""
import collections, json, re, sys; from pathlib import Path
R = Path(__file__).resolve().parent; sys.path[:0] = [str(R)]; import lines
small = lambda t: re.sub(r'\(([^()]*)\)', lambda m: '〔' + m[1].replace('/', '') + '〕', t)
bare = lambda t: collections.Counter(re.sub(r'[()/〔〕|‖ 　{}]', '', t))
RATE = re.compile(r'(?:日一率|月二率|星三率|辰四率|[一二三四])　')
def load():
    """the columns, small print as (right half/left half)"""
    return [[p, c, t] for p, c, t, w in lines.lines()]
SERIES = [      # numbers in small print, the units above and the tens (hundreds) below: as printed (right half/left half) -> {S:the numbers}; {A:upper row/lower row}
    ('(一 二 三 四 五 六 七 八 九)(〇 一 二 三 四 五 六/一 一 一 一 一 一 一)', range(1, 17)), ('(三 五 七/)', (3, 5, 7)), ('(一 四 七/一 一 一)', (11, 14, 17)), ('(四 八 二/二 二 三)', (24, 28, 32)), ('(三 五 七 九)', (3, 5, 7, 9)),
    ('(一三五七九/)(一三五七九/一一一　一)', range(1, 20, 2)), ('(二四六八/)(〇二四六八〇二四/一一一一一二二二)', range(2, 25, 2)), ('(三一九七五三一九七/　一一二三四五五六)(五/七)', range(3, 76, 8)), ('(一七三九/七七八八)', range(71, 90, 6)),
    ('(八四〇六二八/四〇六二八四)(〇六七八八九九〇一一二/二三四一一一一一一一)', range(68, 141, 6)), ('(一四七〇三六九二五/一一一二二二二三三)', range(11, 36, 3)), ('如一二四八(六二四/一三六)此', None), ('(二四六八〇二四六八〇二四/一一一一一二二一)', range(2, 25, 2)),
    ('〔一三五七九一三五七九一一一一一〕', range(1, 20, 2)), ('(一二三四五/十九八七六)', '1 2 3 4 5/10 9 8 7 6'), ('(一 二 三 四 五 六 七 八/十六 十五 十四 十三 十二 十一 十 九)', '1 2 3 4 5 6 7 8/16 15 14 13 12 11 10 9')]
def series(t, used):
    for a, n in SERIES:
        if a in t: assert t.count(a) == 1, a; used.append(a); t = t.replace(a, '如{S:1 2 4 8 16 32 64}此' if n is None else '{A:%s}' % n if isinstance(n, str) else '{S:%s}' % ' '.join(map(str, n)))
    return t
def table(L):
    """rows of a table from its columns: a wide gap divides the cells, small print stays with the cell before it"""
    return ' ‖ '.join(' | '.join(x for x in re.split('　+', small(t)) if x) for t in L)
def units():
    C = load(); out = []; i = 0; faults = []; used = []
    for f in ('divide_A.txt', 'divide_B.txt'):
        D = [l.rstrip('\n') for l in open(R / f, encoding='utf-8') if l.strip() and l[0] != '#']; vol = f[7]; S = []
        for l in D:                                                      # where each passage begins: (column, place in the column)
            k, x = l.split(' ', 1)
            if k == 'B': S.append((None, None, k, x.strip(), None)); continue
            a, _, o = x.partition(' ::: '); q = a.startswith('+'); a = a[1:] if q else a; last = [s for s in S if s[0] is not None][-1:] or [(-1, 0)]
            j = last[0][0] + (0 if q else 1); j = max(j, 0)
            while j < len(C) and not (C[j][0][0] == vol and (a in C[j][2][(last[0][1] + 1 if j == last[0][0] else 0):] if q else C[j][2].startswith(a))): j += 1
            if j == len(C) and q:                                        # words that run over the end of a column
                j = max(last[0][0], 0)
                while j < len(C) - 1 and not (C[j][0][0] == vol and a in C[j][2] + C[j + 1][2]): j += 1
                assert j < len(C) - 1, ('not found', l); pos = (C[j][2] + C[j + 1][2]).index(a)
            else: assert j < len(C), ('not found', l); pos = C[j][2].index(a, last[0][1] + 1 if q and j == last[0][0] else 0) if q else 0
            if not q and any(re.match(re.escape(a), C[m][2]) for m in range(last[0][0] + 1, j)): faults.append('?')
            S.append((j, pos, k, o, l))
        T = [s for s in S if s[0] is not None]; ends = {}
        for a, b in zip(T, T[1:] + [None]): ends[id(a)] = (b[0], b[1]) if b else (max(m for m in range(len(C)) if C[m][0][0] == vol) + 1, 0)
        if T[0][0] != min(m for m in range(len(C)) if C[m][0][0] == vol): faults.append('text before the first passage of volume ' + vol)
        for s in S:
            if s[0] is None: out.append(dict(board=s[3])); continue
            j, pos, k, o, l = s; e, epos = ends[id(s)]; L = [C[m][2] for m in range(j, e)] + ([C[e][2][:epos]] if epos else []); L[0] = L[0][pos:] if len(L) > 1 or not (epos and e == j) else C[j][2][pos:epos]
            if e == j: L = [C[j][2][pos:epos]]
            at = '%s.%d' % (C[j][0], C[j][1]); m = e - 1 if not epos else e; to = '%s.%d' % (C[m][0], C[m][1])
            if o:
                P = [x.strip() for x in o.split(' ;;; ')]; P = [[k, P[0]]] + [x.split(' ', 1) for x in P[1:]]
                a, b = bare(''.join(L)), bare(''.join(x for kk, x in P if x != '*'))
                if ['X', '*'] in P: b += a - b if not b - a else collections.Counter()
                P = [[kk, series(x, used)] for kk, x in P]
                if a != b: faults.append('%s %s: only in the print %s, only in the division %s' % (at, l.split(' ::: ')[0], dict(a - b), dict(b - a)))
                for kk, x in P: out.append(dict(kind=kk, zh=x, at=at, to=to, vol=vol))
            elif k in 'RGL' and all('　' in t for t in L) and RATE.match(L[0]): out.append(dict(kind='R' if k == 'R' else 'G', zh=table(L), at=at, to=to, vol=vol))
            elif k == 'G': out.append(dict(kind=k, zh=table(L), at=at, to=to, vol=vol))
            elif k == 'L': out.append(dict(kind=k, zh='　'.join(map(small, L)), at=at, to=to, vol=vol))
            else: out.append(dict(kind=k, zh=re.sub('〕〔', '', small(series(''.join(L), used))) if k != 'V' else '　'.join(map(small, L)), at=at, to=to, vol=vol))
    faults += ['series not found: ' + a for a, n in SERIES if a not in used]; n = 0
    for x in out:
        if 'kind' in x and x['kind'] != 'X':
            n += 1; x['u'] = n; x['zh'] = re.sub('〇$', '', x['zh'])      # a circle at the end only divides
    return out, faults
if __name__ == '__main__':
    U, F = units(); json.dump(U, open(R / 'units.json', 'w', encoding='utf-8', newline='\n'), ensure_ascii=False, indent=0)
    print(len([x for x in U if 'u' in x]), 'passages', dict(collections.Counter(x.get('kind', 'board') for x in U)), sum(len(re.findall(r'[㐀-鿿〇𠀀-𯿿]', x['zh'])) for x in U if 'u' in x), 'characters')
    for f in F: print('  ', f)
    if 'show' in sys.argv:
        a, b = map(int, sys.argv[sys.argv.index('show') + 1:][:2]); on = False
        for x in U:
            if 'u' in x: on = a <= x['u'] <= b
            if on: print('%s %s %s' % (x.get('u', ''), x.get('kind', 'BOARD'), x.get('at', '')), x.get('zh', x.get('board')))
