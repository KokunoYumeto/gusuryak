# -*- coding: utf-8 -*-
"""The magic squares at the end of the Gusuryak (pages B123 to B157), joined over the pages and calculated.
  python -B -X utf8 gusuryak/squares.py [show]      writes boards/squares.json {key: {title, cells}} (rows from above, columns from the right as in the print) and says what does not come out
Claude Opus 5.6 at effort max, 28 December 2026"""
import json, re, sys; from pathlib import Path
R = Path(__file__).resolve().parent; D = {c: i for i, c in enumerate('〇一二三四五六七八九')}
def num(w):
    w = w.replace('廿', '二十').replace('卅', '三十').replace('卌', '四十').strip()
    if w in ('□', ''): return None
    if w == '一百': return 100
    if not re.fullmatch('[〇一二三四五六七八九十百]+', w): raise ValueError(w)
    if not re.search('[十百]', w): return int(''.join(str(D[c]) for c in w))
    m = re.fullmatch('(?:([一二三四五六七八九]?)百)?(?:([一二三四五六七八九]?)十)?([〇一二三四五六七八九]?)', w); return (0 if '百' not in w else (D[m[1]] if m[1] else 1) * 100) + (0 if '十' not in w else (D[m[2]] if m[2] else 1) * 10) + (D[m[3]] if m[3] else 0)
def page(p): return (R / 'text' / (p + '.txt')).read_text(encoding='utf-8').rstrip('\n').split('\n')
def text(p, a, b, n=None):      # printed columns a to b as columns of the square, from the right
    out = []
    for l in page(p)[a - 1:b]: w = re.split('　', l)[0].split(); out.append([num(x) for x in (w[:n] if n else w)])
    return out
def board(p, c, first=0, count=99):      # rows of a board that stands in the columns c, as columns of the square
    rows = [[num(x) for x in l.split('|')[1].split(';')] for l in page(p) if l.startswith('B: %s |' % c)][first:first + count]; return [list(x) for x in zip(*rows)]
def rowsq(L): return [list(x) for x in zip(*L)]
def pairs(L): return [[(None if a is None or b is None else (a % 10 * 10 + (b if b else 0)) if False else (a, b)) for a, b in zip(c[::2], c[1::2])] for c in L]
S = {}
S['luoshu'] = ('洛書', board('B123', '2-4'), 15); S['four yang'] = ('四四圖', board('B124', '2-5', 0, 4), 34); S['four yin'] = ('四四陰圖', board('B124', '2-5', 4, 4), 34)
def half(p, a, b, k, n):      # a printed column has the upper square and the lower one
    out = []
    for l in page(p)[a - 1:b]: w = [re.split('　', x)[0] if i else x for i, x in enumerate([l])][0]; q = [x.split() for x in l.split('　')]; q = [x for x in q if len(x) == n]; out.append([num(x) for x in q[k]])
    return out
S['five yang'] = ('五五圖', half('B125', 5, 9, 0, 5), 65); S['five yin'] = ('五五陰圖', half('B125', 5, 9, 1, 5), 105)
S['six yang'] = ('六六圖', half('B126', 2, 7, 0, 6), 111); S['six yin'] = ('六六陰圖', half('B126', 2, 7, 1, 6), 111)
S['seven yang'] = ('衍數圖', half('B126', 9, 9, 0, 7) + half('B127', 1, 6, 0, 7), 175); S['seven yin'] = ('衍數陰圖', half('B126', 9, 9, 1, 7) + half('B127', 1, 6, 1, 7), 175)
def lead(p, a, b, n): return [[num(x) for x in re.sub('^陰啚 ', '', l).split()][:n] for l in page(p)[a - 1:b]]
S['eight yang'] = ('易數圖', lead('B127', 8, 9, 8) + lead('B128', 1, 6, 8), 260); S['eight yin'] = ('易數陰圖', lead('B128', 7, 9, 8) + lead('B129', 1, 5, 8), 260)
S['nine yang'] = ('九數圖', lead('B129', 7, 9, 9) + lead('B130', 1, 6, 9), 369); S['nine yin'] = ('九數陰圖', text('B130', 8, 9) + [[None if x == '　' else num(x) for x in re.sub('　(?=[^　]*陽|啚故|啚條|視輝)', '|', l).split('|')[0].replace(' 　 ', ' □ ').split()] for l in page('B131')[:7]], 369)
S['ten'] = ('百子圖', lead('B131', 9, 9, 10) + lead('B132', 1, 9, 10), 505)
S['ten units'] = ('百子子數陰陽錯綜圖', board('B133', '2-9') + board('B134', '1-2'), 55); S['ten tens'] = ('百子母數陰陽錯綜圖', board('B134', '4-9') + board('B135', '1-4'), 45)
S['ten pure'] = ('百子生成純數圖', pairs(board('B135', '6-9') + board('B136', '1-3')), 505); S['ten crossed'] = ('百子生成交數圖', pairs(board('B136', '6-9') + board('B137', '1-3')), 505)
S['ten joined'] = ('百子陰陽子母錯綜圖', board('B137', '6-9') + board('B138', '1-4'), 505)
S['Latin pairs yang'] = ('九九母數變宮陽圖', text('B153', 2, 9) + text('B154', 1, 1), None); S['Latin pairs yin'] = ('九九母數變宮陰圖', board('B154', '3-9') + board('B155', '1-2'), None)
S['products yang'] = ('九九子數變宮陽圖', board('B155', '4-9') + board('B156', '1-3'), 225); S['products yin'] = ('九九子數變宮陰圖', board('B156', '5-9') + board('B157', '1-4'), 225)
def printed():      # the same squares with the numbers as the print writes them (四八, 三十七, 廿四)
    src = Path(__file__).read_text(encoding='utf-8'); a, b = src.index('S = {}\n'), src.index('def printed()'); G = {'__file__': __file__, '__name__': 'x'}; exec(src[:a], G); G['num'] = lambda w: None if w.strip() in ('□', '') else w.strip(); exec(src[a:b], G); return G['S']
if __name__ == '__main__':
    out = {}; W = printed()
    for k, (t, L, s) in S.items():
        n = len(L); sq = rowsq(L) if len({len(c) for c in L}) == 1 else None
        if not sq or len(sq) != n: print(k, t, 'NOT SQUARE', n, [len(c) for c in L]); continue
        v = lambda x: x if not isinstance(x, tuple) else None if None in x else x
        out[k] = dict(title=t, sum=s, cells=sq, printed=rowsq(W[k][1])); assert [[x if x is None or isinstance(x, tuple) else num(x) for x in r] for r in out[k]['printed']] == [[x if not isinstance(x, tuple) else y for x, y in zip(a, b)] for a, b in zip(sq, out[k]['printed'])], k
        if isinstance(sq[0][0], tuple): print(k, t, 'pairs'); continue
        if s is None: print(k, t, 'digit sums rows', {sum(x // 10 + x % 10 for x in r) for r in sq}, 'columns', {sum(x // 10 + x % 10 for x in c) for c in L}); continue
        f = lambda r: '?' if None in r else sum(r); rs, cs = [f(r) for r in sq], [f(c) for c in L]; d = f([sq[i][i] for i in range(n)]), f([sq[i][n - 1 - i] for i in range(n)]); a = [x for r in sq for x in r if x is not None]
        dup = sorted({x for x in a if a.count(x) > 1}); full = sorted(a) == list(range(1, n * n + 1))
        print(k, t, 'sum', s, 'rows', 'all' if set(rs) == {s} else rs, 'columns', 'all' if set(cs) == {s} else cs, 'diagonals', d, '1 to %d each once' % (n * n) if full else 'range %d to %d, double %s, missing %s' % (min(a), max(a), dup[:20], [x for x in range(1, n * n + 1) if x not in a][:20]))
    json.dump(out, open(R / 'boards/squares.json', 'w', encoding='utf-8', newline='\n'), ensure_ascii=False)
    if 'show' in sys.argv:
        for k, o in out.items(): print('\n' + k, o['title']); [print('  ', *('%4s' % (x if not isinstance(x, tuple) else '%s.%s' % x) for x in r[::-1])) for r in o['cells']]
