# -*- coding: utf-8 -*-
"""The drawings of the Gusuryak that have no numbers in circles: the River Chart and the Luo Writing, the 22 drawings of surveying (A153 to A172), the bundles (B039, B040), the triangle and the hexagon of dots (B122, B158).
Drawn from the text: where he gives numbers the proportions are those of the numbers, otherwise as in the print; what the print has otherwise is in FAULTS. The letters stand where the print has them.
  python -B -X utf8 figures/survey.py         writes figures/survey.json {id: TikZ}      (to look at them: book/draw.py test ID ...)
Claude Opus 5.6 at effort max, 28 December 2026"""
import json, sys; from math import atan, atan2, cos, degrees, hypot, radians, sin, sqrt, tan; from pathlib import Path
sys.path.insert(0, 'classics'); from figs_jiuzhang import Pic, THIN, THICK, num, pt
DASH = THIN + ',densely dashed'; F = {}; S = 8.4      # size of the letters in points
D8 = dict(n=(0, 1), s=(0, -1), e=(1, 0), w=(-1, 0), ne=(.8, .8), nw=(-.8, .8), se=(.8, -.8), sw=(-.8, -.8), c=(0, 0))
class P(Pic):
    def __init__(s, unit): super().__init__(unit, S)
    def let(s, c, q, d, gap=1.0):      # a letter beside a point; gap 1 = just clear of it
        g = 2.75 * gap / s.unit; s.L.append("\\node at %s {%s};" % (pt(q[0] + D8[d][0] * g, q[1] + D8[d][1] * g), c)); return s
    def dot(s, x, y, r, black, style=THIN): s.L.append("\\%s[%s] %s circle [radius=%s];" % ('filldraw' if black else 'draw', style, pt(x, y), num(r))); return s
    def arc(s, x, y, r, a, b, style=THIN): s.L.append("\\draw[%s] %s arc[start angle=%s,end angle=%s,radius=%s];" % (style, pt(x + r * cos(radians(a)), y + r * sin(radians(a))), num(a), num(b), num(r))); return s
def cross(p, q, r, t):      # where the lines pq and rt meet
    a, b, c, d = q[0] - p[0], q[1] - p[1], t[0] - r[0], t[1] - r[1]; k = ((r[0] - p[0]) * d - (r[1] - p[1]) * c) / (a * d - b * c); return p[0] + k * a, p[1] + k * b
def square(p, A, phi, s, ground=None, e='戊', names='甲乙丙丁', weight=None, side=1):
    """the measuring square: corner 甲 at A, side 甲乙 along a ray that falls to the right by phi degrees, the plumb line from 甲. Gives the corners and the point where the plumb line leaves the square."""
    a = radians(phi); u = (cos(a) * side, -sin(a)); n = (-sin(a) * side, -cos(a)); B = (A[0] + s * u[0], A[1] + s * u[1]); C = (B[0] + s * n[0], B[1] + s * n[1]); D = (A[0] + s * n[0], A[1] + s * n[1])
    p.line(A, B, C, D, close=True); t = tan(a); E = C if abs(phi - 45) < .01 else (B[0] + s / t * n[0], B[1] + s / t * n[1]) if t > 1 else (D[0] + s * t * u[0], D[1] + s * t * u[1])
    for k in (.22, .78):      # the two sights
        q = (A[0] + k * s * u[0], A[1] + k * s * u[1]); h = .13 * s; w = .07 * s; f = lambda x, y: (q[0] + x * u[0] - y * n[0], q[1] + x * u[1] - y * n[1]); p.line(f(-w, 0), f(-w, h), f(w, h), f(w, 0), style=THIN)
    low = weight if weight is not None else E[1] - .8 * s; p.line(A, (A[0], low), style=THIN); w = .1 * s; p.L.append("\\fill %s -- %s -- %s -- %s -- cycle;" % (pt(A[0] - .5 * w, low), pt(A[0] + .5 * w, low), pt(A[0] + w, low - 1.3 * w), pt(A[0] - w, low - 1.3 * w)))
    return B, C, D, E
# ---- River Chart and Luo Writing
def chain(p, Q, black, r=.21, close=False):
    for a, b in zip(Q, Q[1:]):
        L = hypot(b[0] - a[0], b[1] - a[1]); k = r / L
        if L > 2.05 * r: p.line((a[0] + k * (b[0] - a[0]), a[1] + k * (b[1] - a[1])), (b[0] - k * (b[0] - a[0]), b[1] - k * (b[1] - a[1])), style=THIN)
    for x, y in Q: p.dot(x, y, r, black)
row = lambda n, y, d=.62: [((i - (n - 1) / 2) * d, y) for i in range(n)]; colm = lambda n, x, d=.62: [(x, ((n - 1) / 2 - i) * d) for i in range(n)]
p = P(4.6); chain(p, row(7, 3.55), 0); chain(p, row(2, 2.6), 1); chain(p, row(1, -2.6), 0); chain(p, row(6, -3.55), 1); chain(p, colm(8, -3.55), 1); chain(p, colm(3, -2.75, .8), 0); chain(p, colm(4, 2.75), 1); chain(p, colm(9, 3.55), 0)
chain(p, row(5, 1.65, .7), 1); chain(p, row(5, -1.65, .7), 1); chain(p, [(-.75, 0), (0, 0), (.75, 0)], 0); chain(p, [(0, .75), (0, 0), (0, -.75)], 0); p.line((-1.4, 1.44), (-1.4, -1.44), style=THIN).line((1.4, 1.44), (1.4, -1.44), style=THIN); F['A012.1'] = p
p = P(4.6); chain(p, row(9, 3.3, .56), 0); chain(p, [(3.05, 3.05), (3.75, 2.35)], 1); q = lambda x, y, a: [(x + cos(radians(a)) * i * .95 + -sin(radians(a)) * j * .8, y + sin(radians(a)) * i * .95 + cos(radians(a)) * j * .8) for i, j in ((-.5, .5), (.5, .5), (.5, -.5), (-.5, -.5))]
A = q(-3.45, 2.6, -45); chain(p, [A[0], A[1]], 1); chain(p, [A[3], A[2]], 1); p.line(A[0], A[3], style=THIN)
chain(p, colm(3, -3.1, 1.0), 0); chain(p, [(x, y - .25) for x, y in colm(7, 3.1, .56)], 0); chain(p, [(-1.25, 0), (0, 0), (1.25, 0)], 0); chain(p, [(0, 1.25), (0, 0), (0, -1.25)], 0); chain(p, [(0, -3.2)], 0)
def pile(p, x, y, a, n):
    c, s = cos(radians(a)), sin(radians(a)); L = [[(x + c * (i - (n - 1) / 2) * .62 - s * j * .4, y + s * (i - (n - 1) / 2) * .62 + c * j * .4) for i in range(n)] for j in (-1, 1)]
    for R in L: chain(p, R, 1)
    p.line(L[0][0], L[1][0], style=THIN)
pile(p, 2.85, -3.05, -45, 3); pile(p, -2.85, -2.95, 45, 4); F['A013.1'] = p
# ---- the mirror: 甲乙 is to 乙丙 as 戊丁 to 丁丙
p = P(21.); A, B, C, D, E = (0, 2.0), (0, 0), (1.05, 0), (1.68, 0), (1.68, 1.2); p.line(A, B).line(E, D).line(B, (C[0] - .2, 0), style=THIN).line((C[0] + .2, 0), D, style=THIN).line(A, C, E, style=THIN); p.arc(C[0], 0, .2, 180, 360).line((C[0] - .2, 0), (C[0] + .2, 0), style=THIN)
p.let('甲', A, 'n').let('乙', B, 's').let('丙', C, 's', 2.4).let('丁', D, 's').let('戊', E, 'n'); F['A153.1'] = p
# ---- a pole, on level ground: 丁己 is to 己丙 as 丙甲 to 甲乙
p = P(8.6); W, A, T, C, K = (0, 0), (1.15, 0), (0, 3.1), (1.15, 2.5), (0, 2.5); far = (1.15 + 2.5 * 1.15 / .6, 0); p.line(W, far, style=THIN).line(T, W).line(C, A).line(T, far, style=THIN).line(K, C, style=THIN); p.let('丁', T, 'n').let('丙', C, 'ne').let('己', K, 'w').let('戊', W, 's').let('甲', A, 's').let('乙', far, 's'); F['A154.1'] = p
# ---- two carpenter's squares over a valley, with his numbers: 甲己 6, 庚甲 5, 壬甲 15, 辛壬 8; so the depth is 25 and the width up to 丑 30
p = P(1.32); h = 25.; w = 36.; A, B, C, D = (0, 0), (-w, 0), (-w, -h), (0, -h); p.line(B, A, D, C, close=True); p.line(A, (0, 25.5)); p.line((-6, 15), (-6, -h), style=THIN); p.line((-6, 15), (0, 15)); p.line((0, 23), C, style=THIN).line((0, 5), C, style=THIN)
for c, y in (('辛', 23), ('子', 20), ('壬', 15), ('戊', 9), ('庚', 5), ('甲', 0)): p.line((-.5, y), (.5, y), style=THIN).let(c, (0, y), 'e', 1.05)
p.let('癸', (-6, 15), 'nw', .9).let('己', (-6, 0), 'nw', .9).let('乙', B, 'nw', .8).let('丙', C, 's').let('丑', (-6, -h), 's').let('丁', D, 's'); F['A154.2'] = p
# ---- a height with a pole
p = P(9.2); G, B, X, W, E = (0, 1.), (0, 0), (3.2, 0), (4.3, 0), (4.3, 1.); k = .66; A = (0, 1 + 4.3 * k); T = (3.2, 1 + 1.1 * k); H = (3.2, 1.); p.line(A, B).line(B, W, style=THIN).line(G, E, style=THIN).line(T, X).line(E, W).line(A, E, style=THIN)
p.let('甲', A, 'n').let('丁', T, 'n', 1.1).let('己', E, 'e').let('庚', G, 'w').let('辛', H, 'sw', .85).let('乙', B, 's').let('丙', X, 's').let('戊', W, 's'); F['A156.1'] = p
# ---- a height with two poles; the second station nearer (first drawing) or farther (second drawing)
def two(near):
    p = P(9.6); H, t, e = 3.1, .62, .95; x1, x2 = 5.4, 3.35      # far and near eye; t: height of the poles over the line of sight
    d1, d2 = x1 * t / H, x2 * t / H; A = (0, e + H); p.line(A, (0, 0)).line((0, 0), (x1, 0), style=THIN).line((0, e), (x1, e), style=THIN)
    for x, d, (eye, foot, top, base, mark) in ((x1, d1, '己戊丁丙辛' if near else '丑子癸壬寅'), (x2, d2, '丑子癸壬寅' if near else '己戊丁丙辛')):
        p.line(A, (x, e), style=THIN).line((x, e), (x, 0), style=THIN).line((x - d, e + t), (x - d, 0)); p.let(eye, (x, e), 'ne', .85).let(foot, (x, 0), 's').let(top, (x - d, e + t), 'ne', .85).let(base, (x - d, 0), 's').let(mark, (x - d, e), 'sw', .8)
    k = x1 - d2 if near else x1 - d2; p.line((k, e - .12), (k, e + .12), style=THIN).let('卯', (k, e), 's', .95); p.let('甲', A, 'n').let('庚', (0, e), 'w').let('乙', (0, 0), 's'); return p
F['A158.1'], F['A158.2'] = two(True), two(False)
# ---- the measuring square
p = P(4.6); s, b = 12., 1.25; p.line((0, 0), (s, 0), (s, -s), (0, -s), close=True); p.line((s - b, 0), (s - b, b - s), (0, b - s), style=THIN).line((s - b / 2, 0), (s - b / 2, b / 2 - s), (0, b / 2 - s), style=THIN).line((0, 0), (s, -s), style=THIN)
for i in range(1, 12):      # the degrees point to the corner 甲; the outer band has all of them, the inner one every third
    for o, q in ((0, b / 2), (b / 2, b)):
        if o and i % 3: continue
        for f in (lambda r: (s - r, -(s - r) * i / s), lambda r: ((s - r) * i / s, -(s - r))): p.line(f(o), f(q), style=THIN)
for x in (.09, .82):
    x *= s; p.line((x, 0), (x, 1.3), (x + 1.2, 1.3), (x + 1.2, 0)); p.circle(x + .6, .68, .26)
p.L.append("\\draw[line width=.55pt] (0,0) .. controls (1.6,-1.2) and (.6,-3.4) .. (3.2,-4.2) .. controls (6.6,-5.2) and (5.6,-7) .. (5.4,-8.6) -- (5.4,-13.4);\\fill (5.25,-13.4) -- (5.55,-13.4) -- (5.8,-14) -- (5,-14) -- cycle;"); F['A161.1'] = p
# ---- height and shadow
def shadow(high, long, unit, e='戊', s=None, at=.47):
    p = P(unit); m = max(high, long); s = s or .24 * m; phi = degrees(atan2(high, long)); T, G, X = (0, high), (0, 0), (long, 0); A = (at * long, high * (1 - at)); p.line(T, G).line(G, X, style=THIN).line(T, X, style=THIN); B, C, D, E = square(p, A, phi, s, weight=.06 * m)
    p.let('己', T, 'n').let('庚', G, 's').let('辛', X, 's').let('甲', A, 'ne', .85).let('乙', B, 'ne', .8).let('丁', D, 'w', .95)
    if abs(phi - 45) < .01: p.let('丙', C, 'se', .75)
    elif phi > 45: p.let('丙', C, 'sw', .75).let('戊', E, 'se', .75)
    else: p.let('丙', C, 'se', .75).let('戊', E, 'sw', .75)
    return p
F['A162.1'] = shadow(40, 40, .86); F['A163.1'] = shadow(45, 30, .86); F['A164.1'] = shadow(36, 60, .72); F['A165.1'] = shadow(40, 40, .86); F['A165.2'] = shadow(45, 30, .86); F['A165.3'] = shadow(36, 60, .72)
# ---- a height by eye: 乙 is at the eye, over 辛
def eye(H, far, unit, stations=None, h=None, s=None, mid=True, ab=True):
    p = P(unit); m = max(H, max(far)); h = h or .3 * m; s = s or .2 * m; T, G = (0, h + H), (0, 0); p.line(T, G).line(G, (max(far), 0), style=THIN).line((0, h), (max(far), h), style=THIN); p.let('己', T, 'n').let('庚', G, 's')
    for x, foot in zip(far, stations or '辛'):
        phi = degrees(atan2(H, x)); a = radians(phi); B = (x, h); A = (x - s * cos(a), h + s * sin(a)); p.line(T, A, style=THIN).line(B, (x, 0)); B, C, D, E = square(p, A, phi, s, weight=.1 * h); p.let(foot, (x, 0), 's').let('甲', A, 'n', .95).let('乙', B, 'e', .95).let('丁', D, 'w' if x == min(far) else 'nw', .85)
        if abs(phi - 45) < .01: p.let('丙', C, 'sw', .75)
        elif phi > 45: p.let('丙', C, 'sw', .75).let('戊', E, 'se', .7)
        else: p.let('丙', C, 'se', .7).let('戊', E, 'sw', .7)
    if stations: p.let('壬', (0, h), 'w')
    return p
F['A166.1'] = eye(36, [24], 1.02); F['A166.2'] = eye(27, [45], .92); F['A167.1'] = eye(34, [34], 1.0); F['A167.2'] = eye(24, [10, 20], 2.0, '辛癸', 5.2, 4.3)
# ---- a distance on level ground: 甲 is at the eye, 甲己 the height
def level(high, far, unit):
    p = P(unit); m = max(high, far); s = .24 * m; A, G, X = (0, high), (0, 0), (far, 0); phi = degrees(atan2(high, far)); p.line(G, X, style=THIN).line(A, X, style=THIN); B, C, D, E = square(p, A, phi, s, weight=E_low(high, s)); p.line((0, E_low(high, s) - .2 * s), G)
    p.let('甲', A, 'n').let('乙', B, 'ne', .8).let('丁', D, 'w', .95).let('己', G, 's').let('庚', X, 's')
    if abs(phi - 45) < .01: p.let('丙', C, 'se', .75)
    elif phi > 45: p.let('丙', C, 'sw', .75).let('戊', E, 'se', .75)
    else: p.let('丙', C, 'se', .75).let('戊', E, 'sw', .75)
    return p
E_low = lambda high, s: high - 1.75 * s
F['A170.1'] = level(40, 40, .86); F['A171.1'] = level(45, 30, .86); F['A171.2'] = level(36, 54, .78)
# ---- the depth of a well: 己 the near edge, 辛 the far edge of the water; mouth 12, with 乙戊 3 the depth is 48, with 丁戊 3 it is 3
def well(mouth, deep, unit, s, back):
    p = P(unit); K, G, X, J = (0, 0), (mouth, 0), (mouth, -deep), (0, -deep); a = atan2(deep, mouth); A = (-back * cos(a), back * sin(a)); p.line(G, K, J, X, close=True).line(A, X, style=THIN); phi = degrees(a); B, C, D, E = square(p, A, phi, s, weight=min(0, A[1] - 2.0 * s))
    p.let('甲', A, 'n').let('乙', B, 'ne', .8).let('丁', D, 'w', .95).let('己', K, 'ne', .8).let('庚', G, 'n').let('壬', J, 's').let('辛', X, 's')
    if phi > 45: p.let('丙', C, 'sw', .75).let('戊', E, 'se', .7)
    else: p.let('丙', C, 'se', .75).let('戊', E, 'sw', .75)
    return p
F['A172.1'] = well(12, 48, .92, 8.5, 13); F['A172.2'] = well(40, 10, .92, 8.5, 13)
# ---- bundles, triangle, hexagon
p = P(5.2); p.dot(0, 0, .42, 1); [p.dot(cos(radians(60 * i + 90)), sin(radians(60 * i + 90)), .42, 0) for i in range(6)]; F['B039.1'] = p
p = P(5.2); [p.dot(i, j, .42, i == j == 0) for i in (-1, 0, 1) for j in (-1, 0, 1)]; F['B040.1'] = p
p = P(5.2); [p.dot(i, j, .42, 0) for i in range(4) for j in range(4)]; F['B040.2'] = p
p = P(5.6)
for n in range(1, 11):
    y = -(n - 1) * .92; [p.dot((i - (n - 1) / 2) * 1.02, y, .34, n % 2 == 0) for i in range(n)]; p.let('天地'[n % 2 == 0], ((n - 1) / 2 * 1.02 + .3, y), 'e', .9)
    if n > 1: p.let('二三四五六七八九十'[n - 2], (-(n - 1) / 2 * 1.02 - .3, y), 'w', .9)
F['B122.1'] = p
p = P(4.1); [p.dot((i - (n - 1) / 2) * 1.0, (9 - r) * .866, .34, 1) for r, n in enumerate(list(range(10, 20)) + list(range(18, 9, -1))) for i in range(n)]; F['B158.1'] = p; assert sum(list(range(10, 20)) + list(range(18, 9, -1))) == 271
FAULTS = {'A154.2': '甲乙 is 36, not 30: his 30 is the width from the end of the base, 丑丙.', 'A158.2': 'The print lacks 己 and has 寅 and 辛 in each other’s place.', 'A165.1': 'In the print the plumb line passes beside 丙, and there is a 戊; by the text it passes through 丙.', 'B122.1': 'In the third row the print has 一, a worn 三.', 'A172.1': 'In the text the first stroke of 三 in 乙戊三度 is worn away.'}
if __name__ == '__main__':
    H = Path(__file__).resolve().parent; json.dump({k: v.tex() for k, v in F.items()}, open(H / 'survey.json', 'w', encoding='utf-8', newline='\n'), ensure_ascii=False, indent=0); print(len(F), 'figures', *F)
    if 'tex' in sys.argv:
        o = sys.argv[sys.argv.index('tex') + 1]; ids = sys.argv[sys.argv.index('tex') + 2:] or list(F); open(o, 'w', encoding='utf-8', newline='\n').write('\\documentclass{article}\\usepackage[a3paper,margin=8mm]{geometry}\\usepackage{tikz,fontspec}\\setmainfont{SimSun}\\pagestyle{empty}\\parindent0pt\\begin{document}\\raggedright\n' + '\n'.join('\\fbox{\\begin{tabular}{c}%s\\\\[1mm]{\\small %s}\\end{tabular}}\\hskip 3mm' % (F[k].tex(), k) for k in ids) + '\n\\end{document}\n')
