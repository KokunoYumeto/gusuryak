# -*- coding: utf-8 -*-
"""The boards, tables, squares and circle figures of the Gusuryak as TikZ: draw(ID) -> (TikZ of the original form, TikZ of the same with today's numerals or None, title in English, remark in English).
Rods stand as in the print (upright in the places of units, hundreds, ten thousands of the board, lying in the others; where the print follows the number and not the board, SHIFT says so).
Data: boards/final.json, boards/more.json, boards/meant.tsv, boards/squares.json, figures/*.json.      Claude Opus 5.6 at effort max, 28 December 2026"""
import csv, json, re, sys; from pathlib import Path
R = Path(__file__).resolve().parent.parent; sys.path[:0] = ['classics']
J = {b['id']: b for f in ('final', 'more') for b in json.load(open(R / ('boards/%s.json' % f), encoding='utf-8'))}; SQ = json.load(open(R / 'boards/squares.json', encoding='utf-8'))
MEANT = {}
for r in csv.DictReader(open(R / 'boards/meant.tsv', encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE): MEANT.setdefault('%s.%s' % (r['page'], r['board']), {})[int(r['line']) - 1, int(r['cell']) - 1] = (r['print'], r['meant'], r['why'])
SHIFT = {'A096.1': {2: 1}, 'A135.1': {2: 1, 3: 1}, 'A104.1': {0: 1, 1: 1, 2: 1, 3: 1}, 'A101.1': {0: -2, 1: -2, 2: -2, 3: -2}}      # row -> how many places the units of the number stand to the right of the last column of rods (parity counts)
D = {c: i for i, c in enumerate('〇一二三四五六七八九')}; D.update({'十': 10, '廿': 20, '卅': 30, '卌': 40, '百': 100, '千': 1000, '萬': 10000, '万': 10000, '億': 10 ** 8})
def num(t):
    """a number in characters: with places (二十四), or digit by digit (二四〇〇)"""
    t = t.strip()
    if not t or any(c not in D for c in t): return None
    if all(D[c] < 10 for c in t): return int(''.join(str(D[c]) for c in t))
    tot = sec = d = 0; seen = False
    for c in t:
        v = D[c]
        if v < 10: d = d * 10 + v if seen else v; seen = True
        elif v in (20, 30, 40): sec += v; d = 0; seen = False
        elif v < 10000: sec += (d if seen else 1) * v; d = 0; seen = False
        else: tot = (tot + sec + d) * v; sec = d = 0; seen = False
    return tot + sec + d
com = lambda n: '{:,}'.format(n) if isinstance(n, int) else n
f2 = lambda v: ('%.3f' % v).rstrip('0').rstrip('.').replace('-0', '0') if abs(v) < 5e-4 else ('%.3f' % v).rstrip('0').rstrip('.')
WORDS = {'元數': 'original number', '元': 'original number', '法數': 'multiplier', '法': 'divisor', '實': 'dividend', '實積': 'product', '商': 'quotient', '餘實': 'what is left', '積': 'area', '星': 'stars', '辰': 'starless sky', '日': 'sun', '月': 'moon', '左': 'left', '右': 'right', '中': 'middle', '位數': 'place', '倍數': 'doubled', '實位': 'its place', '倍位': 'times doubled', '互乗': 'cross-multiply', '相減': 'subtract', '盈': 'excess', '虛': 'empty', '不足': 'shortfall', '立': 'price', '銀': 'silver', '椒': 'pepper', '丁': 'cloves', '桂': 'cinnamon', '魏': 'asafoetida', '砂': 'cardamom', '差積': 'sum of the differences', '超四位': 'four more each time', '超三位': 'three more each time', '陰數': 'yin numbers', '陽數': 'yang numbers', '超加': 'two more each time',
         '重': 'weight', '彛': 'jars', '鼎': 'tripods', '彛重': 'weight of a jar', '共重': 'weight together', '價負': 'price, negative', '價正': 'price, positive', '筆負': 'brushes, negative', '硯正': 'inkstones, positive', '筆價': 'price of a brush', '共價': 'price together', '筆': 'brushes', '硯': 'inkstones', '足': 'exactly enough', '豕負': 'pigs, negative', '豕正': 'pigs, positive', '羊正': 'sheep, positive', '羊負': 'sheep, negative', '牛正': 'oxen, positive', '牛負': 'oxen, negative', '豕價': 'price of a pig', '價': 'price', '豕': 'pigs', '羊': 'sheep', '人': 'people', '物': 'goods', '較': 'difference',
         '同減異加': 'like less, unlike more', '異減同加': 'unlike less, like more', '差數相併': 'the differences together', '乗數相併': 'the products together', '千位': 'thousands', '百位': 'hundreds', '十位': 'tens', '零位': 'units', '石': 'seok', '十': 'tens', '斗': 'du', '升': 'seung', '合': 'hap', '初商': 'first digit'}
S = 9.0      # size of the characters in points
class T:
    """a drawing: x to the right, y downwards, both in millimeters"""
    def __init__(s): s.L = []; s.y = [0, 0]; s.x = [0, 0]
    def wide(s, *x): s.x = [min(s.x[0], *x), max(s.x[1], *x)]
    def width(s): return s.x[1] - s.x[0] + 1
    def see(s, *y): s.y = [min(s.y[0], *y), max(s.y[1], *y)]
    def height(s): return s.y[1] - s.y[0] + 4      # in millimeters
    def line(s, *p, w=.3, dash=''): s.see(*(q[1] for q in p)); s.wide(*(q[0] for q in p)); s.L.append('\\draw[line width=%spt%s] %s;' % (w, dash, ' -- '.join('(%s,%s)' % (f2(x), f2(-y)) for x, y in p))); return s
    def text(s, x, y, t, size=S, at='', color=''): s.see(y); s.L.append('\\node%s at (%s,%s) {\\fontsize{%s}{%s}\\selectfont %s};' % ('[%s]' % ','.join(q for q in (at, color) if q) if at or color else '', f2(x), f2(-y), f2(size), f2(size * 1.15), t)); return s
    def rod(s, x, y, d, up, neg=False): s.see(y); s.L.append('\\node at (%s,%s) {%s\\RodOne{%s}};' % (f2(x), f2(-y), '\\RodNeg' if neg else '', ('u%d' if up else 'f%d') % d if d else '0')); return s
    def ring(s, x, y, r, w=.3): s.see(y - r, y + r); s.wide(x - r, x + r); s.L.append('\\draw[line width=%spt] (%s,%s) circle [radius=%s];' % (w, f2(x), f2(-y), f2(r))); return s
    def tex(s): return '\\begin{tikzpicture}[baseline=0pt,x=1mm,y=1mm,line cap=round,line join=round,every node/.style={inner sep=0pt,outer sep=0pt}]\n%s\n\\end{tikzpicture}' % '\n'.join(s.L)
EN = lambda t: WORDS.get(t, t)
def digits(b, dx=7.2, dy=8.2, rules=()):
    """boards with one digit in every cell and a label at one side"""
    rows = b['rows']; lab = 0 if not re.fullmatch(r'\{-?\d+\}|\.', rows[-1][0]) and rows[-1][0] != '.' or any(r[0] in WORDS for r in rows) and not any(r[-1] in WORDS for r in rows) else -1
    n = max(len(r) for r in rows) - 1; Z, E = T(), T(); bad = MEANT.get(b['id'], {}); rem = []
    for i, r in enumerate(rows):
        cells = r[1:] if lab == 0 else r[:-1]; L = r[0] if lab == 0 else r[-1]; y = i * dy
        if L != '.':
            x = -dx * .95 if lab == 0 else n * dx - dx * .1; Z.text(x, y, L, at='anchor=east' if lab == 0 else 'anchor=west'); E.text(x, y, label(b['id'], L), 8.4, 'anchor=east' if lab == 0 else 'anchor=west', 'color=Ink')
        for j, c in enumerate(cells):
            m = re.fullmatch(r'\{(-?)(\d)\}', c)
            if m:
                k = (len(cells) - 1 - j) - 0 + SHIFT.get(b['id'], {}).get(i, 0); Z.rod(j * dx, y, int(m[2]), k % 2 == 0, bool(m[1])); o = bad.get((i, j + (lab == 0)))
                v = o[1].strip('{}') if o else m[2]; E.text(j * dx, y, ('\\(-\\)' if m[1] else '') + v, 9.4)
                if o: rem.append('In the print %s stands for %s.' % (m[2], v))
            elif c != '.': Z.text(j * dx, y, c); E.text(j * dx, y, EN(c), 8.4, color='color=Ink')
    return Z, E, rem
MUL = {'A047.1', 'A048.1', 'A048.2', 'A049.1', 'A049.2', 'A057.1', 'A058.1', 'A059.1', 'A062.1', 'A063.1', 'A065.1', 'A065.2'}
def label(k, L):
    if k in MUL: return {'元數': 'original number', '元': 'original number', '實': 'product', '實積': 'product', '法數': 'multiplier', '法': 'multiplier', '積': 'product'}.get(L, EN(L))
    return EN(L)
def grid(rows, dx=8.4, dy=8.2, lines=True, char=9.4, conv=num, own=None):
    """a ruled table of numbers in characters; the same in numerals"""
    n, m = len(rows), len(rows[0]); Z, E = T(), T()
    for P in (Z, E):
        if lines:
            for i in range(n + 1): P.line((-dx / 2, i * dy - dy / 2), (m * dx - dx / 2, i * dy - dy / 2), w=.6 if i in (0, n) else .25)
            for j in range(m + 1): P.line((j * dx - dx / 2, -dy / 2), (j * dx - dx / 2, n * dy - dy / 2), w=.6 if j in (0, m) else .25)
    for i, r in enumerate(rows):
        for j, c in enumerate(r):
            if c == '.': continue
            z, e = own(c) if own else (c, com(conv(c))); stack(Z, j * dx, i * dy, z, char, dy); E.text(j * dx, i * dy, str(e), char)
    return Z, E
def stack(P, x, y, t, size, H=0):      # characters one above the other, smaller when the cell of height H is too low for them
    h = size * .36
    if H and len(t) * h > H * .93: size *= H * .93 / (len(t) * h); h = size * .36
    for k, c in enumerate(t): P.text(x, y + (k - (len(t) - 1) / 2) * h, c, size)
def han(n):      # 46 -> 四六, 20 -> 二十, 100 -> 一百, as in the squares of the print
    d = '〇一二三四五六七八九'
    return d[n] if n < 10 else '一百' if n == 100 else '十' + (d[n % 10] if n % 10 else '') if n < 20 else {2: '廿', 3: '卅'}.get(n // 10, d[n // 10]) + (d[n % 10] if n % 10 else '') if n % 10 and n // 10 in (2, 3) else d[n // 10] + (d[n % 10] if n % 10 else '十')
SQFIX = {'six yin': {(5, 0): 33}, 'seven yin': {(4, 5): 28}, 'eight yang': {(7, 2): 26}, 'nine yin': {(0, 4): 5, (2, 4): 37, (7, 4): 1}, 'ten': {(9, 3): 31}, 'ten pure': {(6, 7): [0, 5]}, 'ten crossed': {(9, 0): [0, 10]}}      # (row, column from the right): what is meant
SQSAY = {'six yin': 'In the print 31 stands for 33.', 'seven yin': 'In the print 38 stands for 28.', 'eight yang': 'In the print 36 stands for 26.', 'nine yin': 'In the print 37 and 5 have changed places, and the cell of the 1 is empty.', 'ten': 'In the print 30 stands for 31.', 'ten pure': 'In the print 0 7 stands for 0 5.', 'ten crossed': 'In the print 0 6 stands for 0 10.', 'ten joined': 'One row and three columns do not come out: 21 stands twice, and 31 is missing. No single change repairs it.'}
def square(name):
    q = SQ[name]; F = SQFIX.get(name, {}); C = [[(w, F.get((i, j), c)) for j, (c, w) in enumerate(zip(r, z))][::-1] for i, (r, z) in enumerate(zip(q['cells'], q['printed']))]; pair = isinstance(q['cells'][0][0], list); n = len(C); d = 8.6 if n < 7 else 7.6 if not pair else 8.0
    for (i, j), v in F.items(): assert q['cells'][i][j] != v
    if name == 'nine yin': assert q['cells'][0][4] == 37 and q['cells'][2][4] == 5
    own = (lambda c: (''.join(c[0]), '%d\\kern2pt %d' % tuple(c[1]))) if pair else (lambda c: (c[0] or '', str(c[1])))
    return grid(C, d, d, own=own, char=8.6 if n > 6 else 9.4)
RFIX = {'B146.1': {48: 51}, 'B147.1': {7: 36, 30: 38}, 'B148.1': {79: 40}, 'B151.1': {36: 33}}      # circle (from 0): what is meant
RSAY = {'B146.1': 'In the print 23 stands for 51.', 'B147.1': 'In the print 31 stands for 36 and 28 for 38. Four of the nine squares still do not come out: they have 163, 160, 165, and 168 instead of 164.', 'B148.1': 'In the print 44 stands for 40.', 'B151.1': 'In the print 35 stands for 33.'}
def rings(k, w=70.0):
    """a circle figure at the places of the print"""
    q = json.load(open(R / ('figures/%s.json' % k), encoding='utf-8')); from PIL import Image
    W, H = Image.open(R / ('pages/%s.png' % q['page'])).size; N = [(x * W, y * H, v, a) for x, y, v, a in q['nodes']]; x0, x1 = min(p[0] for p in N), max(p[0] for p in N); y0 = min(p[1] for p in N); f = 1
    near = min(((a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2) ** .5 for i, a in enumerate(N) for b in N[:i]); y1 = max(p[1] for p in N); f = max(w / (x1 - x0), 6.4 / near); f = min(f, 78 / (x1 - x0), max(104 / (y1 - y0), 6.4 / near)); r = min(3.1, near * f * .47); Z, E = T(), T(); P = [((x - x0) * f, (y - y0) * f) for x, y, v, a in N]
    big = {g[0] for g in q['groups']} if k == 'B148.1' else set()
    for X in (Z, E):
        for a, b in q['edges']:
            (xa, ya), (xb, yb) = P[a], P[b]; L = ((xa - xb) ** 2 + (ya - yb) ** 2) ** .5; t = r / L; X.line((xa + (xb - xa) * t, ya + (yb - ya) * t), (xb - (xb - xa) * t, yb - (yb - ya) * t), w=.25)
        for i, (x, y) in enumerate(P):
            if i not in big: X.ring(x, y, r)
    for i, (x, y) in enumerate(P):
        v = N[i][2]; t = han(v)
        for j, c in enumerate(t): Z.text(x, y + (j - (len(t) - 1) / 2) * r * .92, c, (13 if i in big else 8.2 if len(t) == 1 else 6.0) * (r / 3.1) ** .5)
        E.text(x, y, str(RFIX.get(k, {}).get(i, v)), (13 if i in big else 8.4) * (r / 3.1) ** .5)
    return Z, E
# ---- words and numbers of a cell in English
PRE = {'乗得': 'product', '減餘': 'difference', '積': 'sum', '甲': 'A', '乙': 'B', '丙': 'C', '丁': 'D', '共': 'together', '差積': 'sum of the differences', '餘': 'left'}
def word(t):
    """a cell of a scheme in English"""
    t = t.strip()
    if t in WORDS: return WORDS[t]
    n = num(t)
    if n is not None: return com(n)
    m = re.fullmatch(r'\{(-?)(\d+)\}\s*(.*)', t)
    if m: r = m[3].strip('()').replace('/', ''); return ('\\(-\\)' if m[1] else '') + com(int(m[2])) + (' ' + word(r) if r else '')
    m = re.fullmatch(r'\(([^/()]*)/([^/()]*)\)', t)
    if m: return word(m[1]) + ', ' + word(m[2]) if re.match('[甲乙丙丁]', m[1]) else word(m[1] + m[2])
    m = re.fullmatch(r'(\S+?) \((.*)\)', t)
    if m: return PRE.get(m[1]) or word(m[1]) if not m[2] else (PRE.get(m[1]) or word(m[1])) + ' ' + word('(%s)' % m[2])
    m = re.fullmatch(r'(\S+) (\{-?\d+\})', t)
    if m: return word(m[1]) + ' ' + word(m[2])
    m = re.fullmatch(r'價\(([^/]*)/([^)]*)\)', t)
    if m: return 'price ' + word(m[1] + m[2])
    for a, b in dict(碌='green', 黃='yellow', 硃='vermilion').items():
        if t.startswith(a): return b + ' ' + word(t[1:])
    for a, b in PRE.items():
        if t.startswith(a) and num(t[len(a):]) is not None: return b + ' ' + com(num(t[len(a):]))
        if t.endswith(a) and num(t[:-len(a)]) is not None: return b + ' ' + com(num(t[:-len(a)]))
    MISS.add(t); return '??'
MISS = set()
def put(P, x, y, t, size=S, side='z', at=''):
    """a cell: rods with their word, or characters; small print in two lines"""
    if side == 'e': P.text(x, y, word(t) if t not in OWN_EN else OWN_EN[t], 8.4, at, 'color=Ink' if num(t) is None and not t.startswith('{') else ''); return
    m = re.fullmatch(r'\{(-?)(\d+)\}\s*(.*)', t)
    if m: P.text(x, y, '\\RodInt{%s%s}%s' % (m[1], m[2], '\\kern3pt ' + small(m[3]) if m[3] else ''), size, at); return
    m = re.fullmatch(r'(\S+) \{(-?\d+)\}', t)
    if m: P.text(x, y, '%s\\kern3pt\\RodInt{%s}' % (m[1], m[2]), size, at); return
    m = re.fullmatch(r'(.*?)\(([^/()]*)/([^/()]*)\)', t); P.text(x, y, (m[1].strip() + '\\kern2pt ' if m[1].strip() else '') + '\\TwoSmall{%s}{%s}' % (m[2], m[3]) if m else t, size, at)
def small(t):
    m = re.fullmatch(r'\(([^/()]*)/([^/()]*)\)', t); return '{\\fontsize{7.6}{8.6}\\selectfont %s}' % (m[1] + m[2] if m else t)
OWN_EN = {'餘': 'left'}
def cross(b, W=44.0, dy=7.6):
    """two columns with crossing strokes between the upper and the lower numbers"""
    q = {r[0]: r[1:] for r in b['rows']}; Z, E = T(), T(); L, X, M = q['left'], q['right'], q.get('middle', []); k = b['id']
    if k in ('B108.1', 'B108.2', 'B108.3'):
        for P, sd in ((Z, 'z'), (E, 'e')):
            for i in range(3): put(P, 0, i * dy + (i == 2) * 2, L[i], side=sd); put(P, 16, i * dy + (i == 2) * 2, X[i], side=sd)
            P.line((3, 1), (13, dy - 1)).line((13, 1), (3, dy - 1)); P.line((-4, -dy * .6), (20, -dy * .6), (20, dy * 1.6), (-4, dy * 1.6), (-4, -dy * .6)); P.line((-4, dy * 1.6), (-4, dy * 2 + 5.4), (20, dy * 2 + 5.4), (20, dy * 1.6))
        return Z, E
    if k == 'B110.1':
        for P, sd in ((Z, 'z'), (E, 'e')):
            for i in range(3): put(P, 0, i * dy, L[i], side=sd); put(P, 16, i * dy, X[i], side=sd)
            P.line((2.4, 1.2), (13.6, 2 * dy - 1.2)).line((13.6, 1.2), (2.4, 2 * dy - 1.2))
            for i, c in enumerate(q['far left']): P.text(-10, i * dy, c if sd == 'z' else {'元': 'original', '積': 'product', '法': 'multiplier'}[c], S if sd == 'z' else 8.4, 'anchor=east' if sd == 'e' else '', 'color=Ink' if sd == 'e' else ''); (P.ring(-10, i * dy, 2.6, .25) if sd == 'z' else None)
        return Z, E
    n = max(len(L), len(X)); a = 0 if k != 'B050.1' else 2; u = 0 if k not in ('B059.2',) else 0
    names = [i for i, t in enumerate(L) if t in ('盈', '不足', '虛', '〇') or t.startswith('盈')]; hi = min([i for i, t in enumerate(L) if num(re.sub('[甲乙丙丁]', '', t)) is not None or t.startswith('{')] + [0]); lo = names[-1] + 1 if names and k != 'B050.1' else 3
    for P, sd in ((Z, 'z'), (E, 'e')):
        for i in range(n):
            if i < len(L) and L[i] != '〇': put(P, 0, i * dy, L[i], side=sd)
            if i < len(X) and X[i] != '〇': put(P, W, i * dy, X[i], side=sd)
        y0, y1 = (hi if k != 'B050.1' else 2) * dy, lo * dy; g = 7.5 if sd == 'z' else 9; P.line((g, y0 + .8), (W - g, y1 - .8), w=.25).line((W - g, y0 + .8), (g, y1 - .8), w=.25)
        if M:
            c = [m for m in M if m]; put(P, W / 2, y0 - (0 if len(c) > 1 or k == 'B050.1' else 0) - 1.2, c[0], side=sd) if k != 'B050.1' else put(P, W / 2, y1 + 3.4, c[0], side=sd)
            if len(c) > 1: yb = n * dy + 1.5; P.line((0, (n - 1) * dy + 3), (0, yb), (W, yb), (W, (n - 1) * dy + 3), w=.25); put(P, W / 2, yb + 4, c[1], side=sd)
    return Z, E
def scheme(b, dy=8.6):
    """columns of numbers in rods with their words, as in the chapter on equations"""
    rows = [r for r in b['rows']]; n = max(len(r) for r in rows); Z, E = T(), T()
    for P, sd in ((Z, 'z'), (E, 'e')):
        w = []
        for j in range(n):
            X = [r[j] for r in rows if j < len(r)]; f = lambda t: 0 if t in ('.', '^') else 1.9 * len(re.sub(r'\\\(-\\\)', '-', word(t) if t not in OWN_EN else OWN_EN[t])) if sd == 'e' else 3.4 * len(re.sub(r'[{}() /-]', '', t)) + (2 if '{' in t else 0)
            w.append(max([f(t) for t in X] + [5]) + 6)
        x = [sum(w[:j]) + w[j] / 2 for j in range(n)]; tot = sum(w)
        for i, r in enumerate(rows):
            for j, t in enumerate(r):
                if t not in ('.', '^'): put(P, x[j], i * dy, t, side=sd)
        P.line((0, -dy * .62), (tot, -dy * .62), (tot, (len(rows) - 1) * dy + dy * .62), (0, (len(rows) - 1) * dy + dy * .62), (0, -dy * .62), w=.4)
        for i in RULES.get(b['id'], ()): P.line((0, (i + .5) * dy), (tot, (i + .5) * dy), w=.25)
    return Z, E
RULES = {'B071.1': (0, 1), 'B072.2': (0,), 'B073.1': (0,), 'B073.x2': (0, 1), 'B074.3': (0, 1), 'B077.1': (0, 1), 'B077.2': (0, 1), 'B077.3': (0,), 'B077.4': (0, 1), 'B078.1': (0,), 'B078.2': (0, 1), 'B072.1': (0,), 'B073.x1': (0,)}
def table(b, groups, heads=None, dy=5.2, last=False, dx=4.4):
    """numbers written with their places beside one another; groups = the columns of digits of each number, heads = names of the columns"""
    rows = b['rows']; Z, E = T(), T(); x = 0; bad = MEANT.get(b['id'], {}); rem = []; body = rows[:-1] if last else rows[1:] if heads else rows
    for gi, g in enumerate(groups):
        w = max(len(g) * dx + 6, 13); e = 17 if heads else 14; X = [x + w / 2 + (k - (len(g) - 1) / 2) * dx for k in range(len(g))]
        for i, r in enumerate(body):
            t = ''
            for k, c in enumerate(g):
                o = bad.get((i + (0 if last or not heads else 1), c))
                if o: t += o[1]; rem.append('In the print %s stands for %s.' % (num(o[0]), num(o[1])) if o[0] != '.' else 'The print leaves out the %d.' % num(o[1]))
                elif r[c] != '.': t += r[c]
                if r[c] != '.': Z.text(X[k] if len(r[c]) == 1 else x + w / 2, i * dy, r[c], 9)
            m = re.fullmatch('(.+)之一', t); v = '1/%d' % num(m[1]) if m else com(num(t)) if t else ''; E.text(gi * e + e / 2 + (e / 2 - 2.5 if not m else e / 2 - 2.5), i * dy, v, 9, 'anchor=east')
        x += w
        if gi < len(groups) - 1:
            for P, q in ((Z, x), (E, (gi + 1) * e)): P.line((q, -dy * .6), (q, (len(body) - .4) * dy), w=.25)
    for P, W in ((Z, x), (E, len(groups) * (17 if heads else 14))): P.line((0, -dy * .7), (W, -dy * .7), w=.6).line((0, (len(body) - .3) * dy), (W, (len(body) - .3) * dy), w=.6)
    return Z, E, rem, x
def lattice(b, top, right, left, bottom, a=9.6, hook=None):
    """a box of cells cut by slanting lines: tens above, units below"""
    q = [r[1:] for r in b['rows'] if r[0] == 'row']; o = {k: [r[1:] for r in b['rows'] if r[0] == k] for k in ('top', 'right', 'left', 'bottom')}; n, m = len(q), len(q[0]); Z, E = T(), T()
    for P, sd in ((Z, 0), (E, 1)):
        for i in range(n + 1): P.line((0, i * a), (m * a, i * a), w=.6 if i in (0, n) else .3)
        for j in range(m + 1): P.line((j * a, 0), (j * a, n * a), w=.6 if j in (0, m) else .3)
        for i in range(n):
            for j in range(m):
                P.line(((j + 1) * a, i * a), (j * a, (i + 1) * a), w=.25); u, v = q[i][j].split('/')
                if u: P.text((j + .3) * a, (i + .32) * a, str(num(u)) if sd else u, 9)
                if v: P.text((j + .7) * a, (i + .7) * a, str(num(v)) if sd else v, 9)
        lab = lambda L: L if sd else None
        for j in range(m): t = top[j] if sd else o['top'][0][j].split()[0]; (two(P, (j + .5) * a, -2.9, t, -1) if sd else [P.text((j + .5) * a, -3.2 - 3.4 * (len(t) - 1 - q_), c, 9) for q_, c in enumerate(t)])
        h0 = o['top'][0][0][0]
        if sd and h0 in '實法': P.text(0, -10.2, 'multiplicand' if h0 == '實' else 'divisor', 8.2, 'anchor=west', 'color=Ink')
        for i in range(n):
            if o['right']: t = right[i] if sd else o['right'][0][i]; P.text(m * a + 1.6, (i + .5) * a, t, 8.2 if sd else 9, 'anchor=west', 'color=Ink' if sd else '')
            if o['left']: t = left[i] if sd else o['left'][0][i]; P.text(-1.6, (i + .5) * a, t, 8.2 if sd else 9, 'anchor=east', 'color=Ink' if sd else '')
        if len(o['top'][0]) and ' ' in o['top'][0][-1] or len(o['top'][0]) > m: t = o['top'][0][-1].split()[-1]; P.text(m * a + 1.6, -3.2, dict(法='multiplier', 商='quotient')[t] if sd else t, 8.2 if sd else 9, 'anchor=west', 'color=Ink' if sd else '')
        for r, B in enumerate(o['bottom']):
            for j, t in enumerate(B):
                if t == '.': continue
                y = n * a + 3.4 + 5 * r; k = t.endswith('¬'); t = t.rstrip('¬'); (two(P, (j + .5) * a, y, bottom[r][j], 1) if sd and ' ' in bottom[r][j] else P.text((j + .5) * a, y, bottom[r][j] if sd else t, 8.2 if sd else 9, color='color=Ink' if sd and num(t) is None else '')); strike(P, (j + .5) * a, y) if k else None
    return Z, E
def two(P, x, y, t, way):
    """'8 seung' as 8 above seung; way -1 grows upwards from y, 1 downwards"""
    w = t.split(' '); n = len(w)
    for i, c in enumerate(w): P.text(x, y + 3.1 * (i - n + 1 if way < 0 else i), c, 8.2 if c[0].isdigit() else 6.8, color='color=Ink')
def strike(P, x, y): P.line((x - 1.9, y + 1.9), (x + 1.9, y - 1.9), w=.45)
def calc(b, frame=None, words=None, dx=7.0, dy=6.2, rules=()):
    """written reckoning: digits in their places, struck-out ones with a slanting line; words = English for the row of names"""
    Z, E = T(), T(); bad = MEANT.get(b['id'], {}); rem = []; rows = b['rows']; n = len(rows[0])
    for i, r in enumerate(rows):
        for j, t in enumerate(r):
            if t == '.': continue
            k = t.endswith('¬'); c = t.rstrip('¬'); o = bad.get((i, j)); v = o[1].rstrip('¬') if o else c
            if o: rem.append('In the print %s stands for %s in row %d.' % (num(c), num(v), i + 1))
            nm = i == len(rows) - 1 and (v == '萬' or any(x not in D and x != '.' for x in r)); Z.text(j * dx, i * dy, c, 9); E.text(j * dx, i * dy, '10,000' if v == '萬' else EN(v) if nm or num(v) is None else str(num(v)), 7.4 if (nm and v not in '〇') or num(v) is None else 9, color='color=Ink' if (nm and v not in '〇') or num(v) is None else '')
            if k: strike(Z, j * dx, i * dy); strike(E, j * dx, i * dy)
    for P in (Z, E):
        for i in rules: P.line((-dx * .55, (i + .5) * dy), ((n - .45) * dx, (i + .5) * dy), w=.3)
        if frame: a, c = frame; P.line((-dx * .55, (a - .5) * dy), ((n - .45) * dx, (a - .5) * dy), ((n - .45) * dx, (c + .5) * dy), (-dx * .55, (c + .5) * dy), (-dx * .55, (a - .5) * dy), w=.4)
    if len(rem) > 2: q = [re.search(r'(\d+) stands for (\d+) in row (\d+)', x).groups() for x in rem]; rem = ['Wrong digits of the print, put right in the second drawing: ' + ', '.join('row %s, %s for %s' % (z, b_, a_) for a_, b_, z in q) + '.']
    return Z, E, rem
def bones(ids, a=6.6, diag=None, gap=1.6):
    """strips with nine cells: units above on the right, tens below on the left"""
    Z, E = T(), T(); x = 0; rem = []
    for k in ids:
        bad = MEANT.get(k, {})
        for si, r in enumerate(J[k]['rows']):
            C = r[1:]; w = a * (1.0 if any('/' in c for c in C) else .72)
            for P, sd in ((Z, 0), (E, 1)):
                P.line((x, 0), (x + w, 0), (x + w, 9 * a), (x, 9 * a), (x, 0), w=.5)
                for i, c in enumerate(C):
                    if i: P.line((x, i * a), (x + w, i * a), w=.25)
                    o = bad.get((si, i + 1)); v = o[1] if o and sd else c
                    if o and sd: rem.append('In the print %s stands for %s.' % (num(o[0]), num(o[1])))
                    f = lambda t: (str(num(t)) if sd else t)
                    if '/' in v:
                        u, t = v.split('/'); P.line((x, i * a), (x + w, (i + 1) * a), w=.2)
                        if u: P.text(x + w * .7, (i + .3) * a, f(u), 7.6)
                        if t: P.text(x + w * .3, (i + .72) * a, f(t), 7.6)
                    elif sd: P.text(x + w / 2, (i + .5) * a, f(v), 8)
                    else: stack(P, x + w / 2, (i + .5) * a, v, 7.6)
            x += w + gap
    return Z, E, rem
def abacus(b, dx=8.0):
    """frame, bar, and beads; two beads above the bar, five below"""
    Z = T(); n = len(b['rows']); W = n * dx; h = 2.15; y1 = 3 * h + 1; y2 = y1 + 7.2 * h
    Z.line((0, 0), (W, 0), (W, y2), (0, y2), (0, 0), w=1.1).line((0, y1), (W, y1), w=.9); bead = lambda x, y: Z.L.append('\\filldraw[fill=black!14,line width=.3pt] (%s,%s) ellipse [x radius=2.9,y radius=%s];' % (f2(x), f2(-y), f2(h * .5)))
    N = dict(萬='10,000', 千='1,000', 百='100', 十='10', 單='1', 錢='coins', 人='people')
    for j, (_, name, up, down) in enumerate(b['rows']):
        x = (j + .5) * dx; Z.line((x, 0), (x, y2), w=.3); a, c = map(int, up.split(',')); d, e = map(int, down.split(','))
        for i in range(a): bead(x, y1 - h * (i + .62))
        for i in range(c): bead(x, h * (i + .62))
        for i in range(d): bead(x, y1 + h * (i + .62))
        for i in range(e): bead(x, y2 - h * (i + .62))
        Z.text(x, y2 + 3.4, name, 9); Z.text(x, y2 + 7.0, N[name], 6.0 if len(N[name]) > 5 else 6.8, color='color=Ink')
    return Z
def names(b, en, dy=6.4, W=27.0):
    """the two little tables of names and differences (A140, A141)"""
    Z, E = T(), T(); R = b['rows']
    for P, sd in ((Z, 0), (E, 1)):
        for i, r in enumerate(R):
            for j, t in enumerate(r):
                if t == '.': continue
                v = en[i][j] if sd else re.sub(r' ?\(([^/]*)/([^)]*)\)', lambda m: '\\kern2pt ' + m[1] + m[2], t); P.text((j + .5) * W, i * dy, v, 8.6 if sd else 9, color='color=Ink' if sd and not re.fullmatch(r'[\d,]+', v) else '')
        P.line((W, -dy * .5), (W, (len(R) - .5) * dy), w=.25).line((0, (len(R) - .5) * dy), (2 * W, (len(R) - .5) * dy), w=.4).line((0, -dy * .5), (2 * W, -dy * .5), w=.4)
    return Z, E
def pairs(k):
    b = J[k]
    if k == 'A040.1' or k == 'A042.1':
        Z, E = T(), T(); dx, dy = 8.9, 8.2; rem = []
        for P in (Z, E):
            for i in range(10): P.line((-dx / 2, (i - .5) * dy), (8.5 * dx, (i - .5) * dy), w=.6 if i in (0, 9) else .25).line(((i - .5) * dx, -dy / 2), ((i - .5) * dx, 8.5 * dy), w=.6 if i in (0, 9) else .25)
        for i, r in enumerate(b['rows']):
            for j, t in enumerate(r):
                o = MEANT.get(k, {}).get((i, j)); d = re.findall(r'\d+', t)
                if len(d) == 2: Z.rod(j * dx - 2.1, i * dy, int(d[0]), True); Z.rod(j * dx + 2.1, i * dy, int(d[1]), True); E.text(j * dx, i * dy, '%s\\kern3pt %s' % tuple(d), 9)
                else:
                    Z.text(j * dx, i * dy, '\\RodInt{%s}' % d[0], 9); v = o[1].strip('{}') if o else d[0]; E.text(j * dx, i * dy, v, 9)
                    if o: rem.append('In the print %s stands for %s.' % (d[0], v))
        return Z, E, rem
    if k == 'A039.1': return grid(b['rows'], 8.6, 8.6, own=lambda c: (c, '%d\\kern3pt %d' % (num(c[0]), num(c[1]))), char=9) + ([],)
    return grid(b['rows'], 8.6, 8.6, own=lambda c: (c, com(num(c))), char=9) + ([],)
# ---- every board with its drawing, its title and what is to be said about it
CAP = {
 'A039.1': 'The two factors in characters', 'A040.1': 'The two factors in rods', 'A041.1': 'The products in characters', 'A042.1': 'The products in rods',
 'A047.1': '12 times 30, first step', 'A048.1': '12 times 30, second step', 'A048.2': '300 times 16', 'A049.1': '36 times 24, first step', 'A049.2': '36 times 24, second step',
 'A051.1': '384 divided by 6, first step', 'A051.2': '384 divided by 6, second step', 'A052.1': '5,475 divided by 15, first step', 'A052.2': '5,475 divided by 15, second step', 'A053.1': '74,589 divided by 345, first step', 'A053.2': '74,589 divided by 345, second step',
 'A057.1': '64 times 6', 'A058.1': '365 times 15', 'A059.1': '216 times 345', 'A059.2': '360 divided by 30', 'A060.1': '4,800 divided by 16', 'A060.2': '864 divided by 24', 'A062.1': '12 times 30 by adding over and over, after three steps', 'A063.1': '12 times 30, with the place fixed',
 'A063.2': '4,800 divided by 16 by taking away over and over, after the first step', 'A064.1': '4,800 divided by 16, with the place fixed', 'A065.1': '354 times 4, taking away 6', 'A065.2': '274 times 48, taking away 52', 'A066.1': '4,416 divided by 6, adding 4', 'A066.2': '2,967 divided by 69, adding 31',
 'A092.1': '30 times 12', 'A094.1': '360 divided by 30', 'A096.1': '240 times 16', 'A098.1': '864 divided by 30', 'A101.1': '56 times 27 times 8.25', 'A104.1': '3 seok 6 du divided by 15 and by 12', 'A107.1': '4 : 12 = 20 : the hidden number', 'A108.1': '180 : 97 = 2,160 : the hidden number',
 'A116.1': '3 : 90 = 2 : the hidden number', 'A116.2': '9 : 54 = 8 : the hidden number', 'A123.1': '20 times 20', 'A126.1': 'The root of 144, first step', 'A129.1': 'The cube root of 32,768, first step', 'A135.1': '480 : 6,000 = 60 : 750', 'A140.1': 'Silver and gold against 904', 'A141.1': 'Five spices against the price 7',
 'B005.1': 'Leaps of 2, 2, 3, and 4', 'B006.1': 'Leaps of 6, 8, and 9', 'B022.1': 'Halving, from 512 to 1/16', 'B023.1': 'Doubling, from 3 to 384', 'B024.1': 'Four times each time, from 3 to 49,152', 'B026.1': 'Doubling, from 1 to 1,024', 'B028.1': 'Doubled numbers and their places', 'B030.1': 'Doubled numbers from 5 on, and their places', 'B031.1': 'Doubled numbers and their places', 'B033.1': 'Doubled numbers with two ways to count their places',
 'B050.1': 'Excess and shortfall', 'B050.2': 'The four rates', 'B055.1': 'Shortfall and shortfall', 'B056.1': 'Excess and excess', 'B057.1': 'Excess and shortfall', 'B059.1': 'Excess and excess', 'B059.2': 'The shares of the three', 'B061.1': 'Excess and shortfall', 'B062.1': 'Excess and shortfall', 'B063.1': 'Shortfall and excess', 'B064.1': 'Excess and shortfall', 'B066.1': 'Shortfall and excess', 'B067.1': 'Shortfall and shortfall',
 'B071.1': 'First diagram. Multiply left and right crosswise: the second diagram', 'B072.2': 'Second diagram. Take left and right from each other: the third diagram', 'B072.1': 'Third diagram: the sun becomes stars', 'B073.1': 'First diagram. Multiply left and right crosswise: the second diagram', 'B073.x2': 'Second diagram. Like signs are taken from each other, unlike ones added: the third diagram', 'B073.x1': 'Third diagram', 'B074.3': 'The three colors', 'B077.2': 'First diagram', 'B077.1': 'Second diagram: multiply the left and the middle column crosswise', 'B077.4': 'Third diagram', 'B078.2': 'Fourth diagram. Multiply left and right crosswise: the fifth diagram', 'B077.3': 'Fifth diagram. Take left and right from each other: the sixth diagram', 'B078.1': 'Sixth diagram: the sun becomes stars',
 'B096.1': '654 + 87 + 1,205', 'B097.1': '1,200 less 729 less 384', 'B098.1': 'Six amounts of grain together', 'B099.1': 'Three amounts of grain taken away', 'B100.1': '436 times 62', 'B100.2': 'Adding along the slanting lines', 'B101.1': '230 nyang 4 jeon times 4 du 8 seung', 'B101.2': 'Adding along the slanting lines', 'B101.3': '864 divided by 36, the first digit of the quotient', 'B102.1': 'The divisor 8,192 times each digit of the quotient', 'B102.2': 'The dividend and what is left of it, step by step, from the bottom up',
 'B108.1': '8 times 9', 'B108.2': '6 times 7', 'B108.3': '3 times 3', 'B109.1': '72 divided by 8', 'B109.2': '42 divided by 6', 'B110.1': '6 times 9', 'B111.1': '56 divided by 8', 'B112.1': 'The abacus', 'B113.1': '360 times 12, first diagram', 'B114.1': '360 times 12, second diagram', 'B115.1': 'The strips of 9 to 0 for multiplying and dividing', 'B116.2': 'The two strips for roots: on the left for cubes, on the right for squares',
 'B124.3': 'The sixteen numbers in order', 'B124.4': 'Every second column turned upside down'}
SQUARES = {'luoshu': 'The Luo Writing', 'four yang': 'Fours, yang chart', 'four yin': 'Fours, yin chart', 'five yang': 'Fives, yang chart', 'five yin': 'Fives, yin chart', 'six yang': 'Sixes, yang chart', 'six yin': 'Sixes, yin chart', 'seven yang': 'The number of the expansion, yang chart', 'seven yin': 'The number of the expansion, yin chart', 'eight yang': 'The number of the Changes, yang chart', 'eight yin': 'The number of the Changes, yin chart', 'nine yang': 'The nine numbers, yang chart', 'nine yin': 'The nine numbers, yin chart', 'ten': 'The hundred numbers', 'ten units': 'The hundred numbers: the units', 'ten tens': 'The hundred numbers: the tens', 'ten pure': 'The hundred numbers: generating and completing, pure', 'ten crossed': 'The hundred numbers: generating and completing, crossed', 'ten joined': 'The hundred numbers: tens and units together', 'Latin pairs yang': 'Nine times nine, mother numbers in new palaces, yang chart', 'Latin pairs yin': 'Nine times nine, mother numbers in new palaces, yin chart', 'products yang': 'Nine times nine, child numbers in new palaces, yang chart', 'products yin': 'Nine times nine, child numbers in new palaces, yin chart'}
def order(k):      # B124: the sixteen numbers in four columns, the fourth stands on the next page of the print
    C = [[13, 9, 5, 1], [14, 10, 6, 2], [15, 11, 7, 3], [16, 12, 8, 4]] if k == 'B124.3' else [[12, 5, 16, 1], [11, 6, 15, 2], [10, 7, 14, 3], [9, 8, 13, 4]]; bad = k == 'B124.4'
    Z, E = grid(C, 9, 8.4, lines=False, own=lambda c: ('七' if bad and c == 11 else han(c), str(c))); return Z, E, ['In the print 7 stands for 11.'] if bad else []
def draw(k):
    """(left, right or None, title, remarks)"""
    if k.startswith('Q:'):
        n = k[2:]
        Z, E = square(n); return Z, E, SQUARES[n], [SQSAY[n]] if n in SQSAY else []
    if k.startswith('C:'): Z, E = rings(k[2:]); return Z, E, None, [RSAY[k[2:]]] if k[2:] in RSAY else []
    if k in ('B124.3', 'B124.4'): Z, E, r = order(k); return Z, E, CAP[k], r
    b = J[k]; c = CAP.get(k); r = []
    if k[:4] in ('A039', 'A040', 'A041', 'A042'): Z, E, r = pairs(k)
    elif k == 'A140.1': Z, E = names(b, [['', 'price 904'], ['difference 210', 'silver 768'], ['sum of the differences 256', '']])
    elif k == 'A141.1': Z, E = names(b, [['', 'price 7 jeon'], ['1', 'pepper 4'], ['3', 'cloves 3'], ['1', 'cinnamon 6'], ['4', 'asafoetida 10'], ['3, 1', 'cardamom 8'], ['sum of the differences 13', '']])
    elif k in ('B005.1', 'B006.1'):
        n = len(b['rows'][0]) // 2; Z, E, r, x = table(b, [[2 * i, 2 * i + 1] for i in range(n)], last=True); y = (len(b['rows']) - 1) * 5.2 + 1.5; H = ('超四位', '超三位', '超加|陰數', '超加|陽數') if n == 4 else ('超九遍加', '超八遍加', '超六遍加'); G = ('leaps of 4', 'leaps of 3', 'leaps of 2,|yin', 'leaps of 2,|yang') if n == 4 else ('leaps of 9', 'leaps of 8', 'leaps of 6')
        for i in range(n):
            for j, t in enumerate(H[i].split('|')): Z.text((i + .5) * x / n, y + 4.2 * j, t, 7.8)
            for j, t in enumerate(G[i].split('|')): E.text((i + .5) * 14, y + 4.2 * j, t, 7.2, color='color=Ink')
    elif k in ('B022.1', 'B023.1', 'B024.1', 'B026.1'): Z, E, r, x = table(b, [list(range(len(b['rows'][0])))])
    elif k in ('B028.1', 'B030.1', 'B031.1', 'B033.1'):
        n = len(b['rows'][0]); g = [[0], [1], list(range(2, n))] if k == 'B033.1' else [[0], list(range(1, n))]; Z, E, r, x = table(b, g, heads=True); H = b['rows'][0]; H = [re.sub(r'\((.)/(.)\)', r'\1\2', t) for t in H if t != '.']; w = [13, 13, x - 26] if len(g) == 3 else [13, x - 13]; q = 0
        for i, t in enumerate(H): Z.text(q + w[i] / 2, -6.2, t, 8.4); q += w[i]; E.text((i + .5) * 17, -6.2, EN(t), 7.4, color='color=Ink')
    elif b['kind'] == 'cross': Z, E = cross(b)
    elif k in RULES or k == 'B050.2': Z, E = scheme(b)
    elif k == 'B100.1': Z, E = lattice(b, ['400', '30', '6 pil'], ['60', '2 nyang'], ['20,000', '7,000'], [['0', '30', '2 nyang']])
    elif k == 'B101.1': Z, E = lattice(b, ['200', '30', '0 nyang', '4 jeon'], ['4 du', '8 seung'], ['1,000', '100'], [['0', '5 du', '9 seung', '2 hap']])
    elif k == 'B101.3': Z, E = lattice(b, ['30', '6 bo'], ['20'], [], [['1', '4', ''], ['8', '6', '4'], ['dividend', '', '']])
    elif k == 'B102.1': Z, E = lattice(b, ['8 seung', '1 hap', '9 jak', '2 cho'], ['30,000', '6,000', '600', '20', '1 du', '0', '9 hap', '3 jak', '7 cho', '5 chwal'], [], [], a=8.2)
    elif k in ('B100.2', 'B101.2'): Z, E, r = calc(dict(b, rows=b['rows'][:3]), frame=(0, 2))
    elif k == 'B102.2': Z, E, r = calc(b, rules=(1, 3, 5, 8, 11), dy=5.6)
    elif k in ('B096.1', 'B098.1'): Z, E, r = calc(b, rules=(len(b['rows']) - 3,), dx=14 if k == 'B096.1' else 9.5)
    elif k in ('B097.1', 'B099.1'):
        Z, E, r = calc(b, rules=(1,), dx=14 if k == 'B097.1' else 9.5)
        if k == 'B099.1': r.append('The upper 1 in the place of the tens has no part in the reckoning.')
    elif k in ('B109.1', 'B109.2', 'B111.1'):
        Z, E, r = calc(dict(b, rows=b['rows'] if k != 'B111.1' else [q[1:] for q in b['rows']]), dx=9 if k != 'B111.1' else 7, dy=7)
        for P in (Z, E):
            if k == 'B111.1':
                for i in (0, 1): P.line((-3.6, (i + .5) * 7), (24.6, (i + .5) * 7), w=.3)
                for i, t in enumerate(('商', '實', '法')): P.text(-11, i * 7, t if P is Z else ('quotient', 'dividend', 'divisor')[i], 9 if P is Z else 8.4, 'anchor=east' if P is E else '', 'color=Ink' if P is E else '')
            else: P.ring(9, 0, 2.7, .25).ring(9, 14, 2.7, .25)
    elif b['kind'] == 'abacus': return abacus(b), None, c, []
    elif k == 'B115.1': Z, E, r = bones(['B116.1', 'B115.1'])
    elif k == 'B116.2': Z, E, r = bones(['B116.2'])
    else: Z, E, r = digits(b)
    return Z, E, c, r
SKIP = {'B116.1': 'B115.1'}      # drawn together with another board
def macros(): return r"""% ---- one digit in rods, and small print in two lines, for the drawings of the boards
\makeatletter
\newcommand{\RodOne}[1]{\hbox{\RodText#1\relax\csname rod@#1\endcsname}}
\def\RodText#1#2\relax{\edef\RodDig{\ifx\relax#2\relax0\else#2\fi}\pdfliteral direct{/Span<</ActualText<FEFF003\RodDig>>>BDC}\rlap{\pdfliteral direct{3 Tr}.\pdfliteral direct{0 Tr}}\pdfliteral direct{EMC}}
\newcommand{\TwoSmall}[2]{\(\vcenter{\hbox{\fontsize{6.8}{7}\selectfont #1}\kern1pt\hbox{\fontsize{6.8}{7}\selectfont #2}}\)}
\makeatother
"""
def sheet(out, name, extra=''):
    """a test page of its own: build/NAME.pdf"""
    import subprocess; C = Path('classics'); B = R / 'book/build'; B.mkdir(exist_ok=True); body = '\n'.join(out); import rods_tex, boards_tex, works, classics
    ch = ''.join(sorted(set(re.findall('[\u3400-\u9fff\uf900-\ufaff\U00020000-\U0003ffff]', body))) + list('，。、：；〇○（）「」《》！？'))
    f = B / (name + '_chars.txt'); g = B / (name + '_glyphs.tex')
    if not g.exists() or not f.exists() or f.read_text(encoding='utf-8') != ch:
        f.write_text(ch, encoding='utf-8'); q = subprocess.run([sys.executable, '-B', '-X', 'utf8', str(C / 'make_glyph_source.py'), 'TC', str(classics.FONTS / 'NotoSerifCJKsc-Regular.otf'), str(g), 'ZHT', str(f)] + ['--fall=' + str(C.parent / 'fonts_jigmo' / x) for x in ('Jigmo.ttf', 'Jigmo2.ttf', 'Jigmo3.ttf')], capture_output=True, text=True, encoding='utf-8'); print(q.stdout.strip()[-300:], q.stderr[-300:])
    t = r"""\documentclass[10pt]{article}\usepackage[a4paper,margin=18mm]{geometry}\usepackage{cmap}\usepackage[T1]{fontenc}\usepackage[utf8]{inputenc}\usepackage{lmodern}\usepackage{amsmath}\usepackage{xcolor}\usepackage{tikz}\usepackage{glyphsource}
\definecolor{Ink}{HTML}{2B4C5E}\definecolor{Hairline}{gray}{.7}\newcommand{\zhsmall}{\small}
\input{@N@_glyphs}
""".replace('@N@', name) + rods_tex.tex() + boards_tex.tex() + macros() + extra + '\\GlyphFace{TC}\\begin{document}\\raggedright\n' + body + '\n\\end{document}\n'
    (B / (name + '.tex')).write_text(t, encoding='utf-8', newline='\n'); (B / 'glyphsource.sty').write_text((C / 'glyphsource.sty').read_text(encoding='utf-8'), encoding='utf-8', newline='\n')
    q = subprocess.run(['pdflatex', '-interaction=nonstopmode', name + '.tex'], cwd=B, capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=200, creationflags=0x4000); print(re.findall(r'Output written.*', q.stdout), 'errors', len(re.findall(r'(?m)^!', q.stdout)), 'overfull', len(re.findall('Overfull', q.stdout))); [print(x[:400]) for x in re.findall(r'(?m)^!.*(?:\n.*){0,6}', q.stdout)[:4]]
if __name__ == '__main__':      # python -B -X utf8 draw.py test [ID ...]: a sheet with all of them, build/sheet.pdf
    import subprocess
    A = [x['board'] for x in json.load(open(R / 'tr/units.json', encoding='utf-8')) if 'board' in x]; V = json.load(open(R / 'figures/survey.json', encoding='utf-8')); A = [k for k in A if k not in V and k not in SKIP and (len(sys.argv) < 3 or k in sys.argv[2:])]; out = []
    for k in A:
        Z, E, c, r = draw(k); out.append('\\par\\noindent{\\tiny\\ttfamily %s} %s %s\\par\\nobreak\\noindent %s\\hfil %s\\par\\bigskip' % (k.replace('_', '\\_'), c or '', ' '.join(r), Z.tex(), E.tex() if E else ''))
    sheet(out, 'sheet'); print(len(A), 'drawn | without English', sorted(MISS))
