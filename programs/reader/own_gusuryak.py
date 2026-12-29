# -*- coding: utf-8 -*-
"""The Gusuryak (九數略) for the builder (classics.py): items(w) reads the passages (tr/units.json, punctuated in tr/pointed.json) and their English (tr/final.json; without it stand-in words of the
same length) from Documents_bulk/non_western_20261227/books/gusuryak and gives ["volume", zh, en, name] | ["chapter", zh] | ["unit", id, zh, en]. Boards, squares and drawings come from book/draw.py and
figures/survey.json, the original form on the left and the same with today's numerals on the right; tables stand side by side in both languages. All of these are tokens in w["boards"].
Ids: 007.12 = chapter 7, passage 12; 007.0 its heading. A problem or a paragraph is a passage; its working, its remarks and its table of four rates belong to it.   Claude Opus 5.6 at effort max, 28 Dec 2026."""
import importlib.util, json, re, sys; from pathlib import Path
R = Path('gusuryak')
def mod(n, p): s = importlib.util.spec_from_file_location(n, p); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
draw, req, survey = mod('gus_draw', R / 'book/draw.py'), mod('gus_req', R / 'tr/req.py'), mod('gus_survey', R / 'figures/survey.py')
HEADS = {1: 'Contents of the Print', 6: 'Works Cited', 13: '1. The Source of Numbers', 17: '2. The Names of Numbers', 25: '3. The Places of Numbers', 38: '4. The Images of Numbers', 46: '5. Tools for Reckoning', 50: '6. Methods of Reckoning',
         52: 'Overview of the Four Methods', 75: 'Overview of the Eight Methods', 121: 'Multiplication and Division: Sources and Streams', 148: 'Rules for Fractions in Brief', 178: 'Overview of the Four Images',
         180: 'The Regular Methods of the Four Images: Sun, 1', 207: 'The Regular Methods of the Four Images: Moon, 2', 283: 'The Changed Methods of the Four Images: Stars, 3', 426: 'The Changed Methods of the Four Images: Starless Sky, 4',
         596: 'What the Names of the Nine Chapters Mean', 599: 'The Nine Chapters Assigned to the Four Images', 602: 'The Methods of the Four Images Assigned to the Nine Chapters', 608: 'Mathematics Past and Present', 612: 'Written Reckoning',
         655: 'Reckoning with Beads', 661: 'Reckoning with Strips', 675: 'Changed Numbers of the River Chart and the Luo Writing'}      # as in tr/final.json; the four groups with the first words of their small print
RUNS = {121: 'Sources and Streams', 180: 'Regular Methods: Sun, 1', 207: 'Regular Methods: Moon, 2', 283: 'Changed Methods: Stars, 3', 426: 'Changed Methods: Starless Sky, 4', 599: 'The Nine Chapters and the Four Images', 602: 'The Four Images and the Nine Chapters', 675: 'River Chart and Luo Writing'}
VOLS = {12: ('九數略甲', 'Part A'), 177: ('九數略乙', 'Part B'), 425: ('九數略丙', 'Part C'), 610: ('九數略丁', 'Part D')}
HAND = '〇一二三四五六七八九'
MACROS = draw.macros() + r"""% two drawings or tables beside one another, or one under the other when the line is too short; #3 the title, #4 a remark
\newsavebox{\BdA}\newsavebox{\BdB}\newcommand{\BdCap}[1]{\nobreak\vskip 6pt{\centering\small\interlinepenalty10000\leavevmode\color{Ink}#1\par}}
\newcommand{\Boards}[4]{\par\nobreak\vskip 10pt plus 2pt\sbox\BdA{#1}\sbox\BdB{#2}\ifdim\wd\BdA>\linewidth\sbox\BdA{\resizebox{\linewidth}{!}{\usebox\BdA}}\fi\ifdim\wd\BdB>\linewidth\sbox\BdB{\resizebox{\linewidth}{!}{\usebox\BdB}}\fi\Needspace{\dimexpr\ht\BdA+\dp\BdA+3\baselineskip\relax}%
 \ifdim\wd\BdB>0pt \ifdim\dimexpr\wd\BdA+\wd\BdB+14pt\relax<\linewidth \noindent\hbox to\linewidth{\hfil\usebox\BdA\hfil\hfil\usebox\BdB\hfil}%
  \else \noindent\hbox to\linewidth{\hfil\usebox\BdA\hfil}\par\nobreak\vskip 9pt\noindent\hbox to\linewidth{\hfil\usebox\BdB\hfil}\fi\else \noindent\hbox to\linewidth{\hfil\usebox\BdA\hfil}\fi\par
 \def\BdT{#3}\def\BdR{#4}\ifx\BdT\empty\ifx\BdR\empty\else\BdCap{\color{black!75}#4}\fi\else\ifx\BdR\empty\BdCap{#3}\else\BdCap{#3. \color{black!75}#4}\fi\fi\vskip 4pt plus 2pt}
\newcommand{\TabZh}{\fontsize{10.8}{16.4}\selectfont}\newcommand{\TabEn}{\fontsize{9.8}{12.6}\selectfont}\newcommand{\TabSm}{\leavevmode\fontsize{9.4}{14.6}\selectfont\color{black!75}}\newcommand{\TabSe}{\leavevmode\color{black!75}}
% a number as the old book prints it in small signs, its units above its tens
\newcommand{\UT}[2]{\(\vcenter{\offinterlineskip\halign{\hss##\hss\cr{\fontsize{8}{8.6}\selectfont#1}\cr\noalign{\kern1.2pt}{\fontsize{8}{8.6}\selectfont#2}\cr}}\)\hskip2.4pt plus .4pt\relax\allowbreak}
"""
def small(z): return re.sub(r' *〔([^〔〕]*)〕 *', r'{\\zhsmall \1}', z)
def ut(n): d = str(n)[::-1]; return '\\UT{%s}{%s}' % (HAND[int(d[0])], ''.join(HAND[int(c)] for c in d[1:]) or '\\strut')
def marks(s):
    """rows of numbers in small print and numbers in rods: (Chinese with ⟪k⟫, what stands there in Chinese, in English)"""
    Z, E = [], []
    def f(m):
        k, v = m[1], m[2]
        if not k: Z.append('\\RodInt{%s}' % v); E.append('\\RodInt{%s}' % v)
        elif k == 'S': N = [int(x) for x in v.split()]; Z.append(''.join(map(ut, N))); E.append(', '.join(map(str, N)))
        else: a, b = [r.split() for r in v.split('/')]; Z.append(''.join('\\UT{%s}{%s}' % (draw.han(int(x)), draw.han(int(y))) for x, y in zip(a, b))); E.append('\\(\\begin{smallmatrix}%s\\\\%s\\end{smallmatrix}\\)' % ('&'.join(a), '&'.join(b)))
        return '⟪%d⟫' % len(Z)
    return re.sub(r'\{(?:([SA]):)?([^}]*)\}', f, s), Z, E
WORD = 'the rods lie on the board and one goes on with what is left then takes it away from here to there so many of them are counted again as before while two and three make five'.split()
def standin(s):
    """English of the same shape and about the same length, for looking at the pages before the translation is there"""
    n = [0]
    def f(m):
        k = max(1, round(len(m[0]) * .85)); a = [WORD[(n[0] + i) % len(WORD)] for i in range(k)]; n[0] += k; return ' '.join(a) + ' '
    e = re.sub('⟪(\\d+)⟫', r'{{S\1}}', s); e = re.sub('[㐀-鿿〇\U00020000-\U0003ffff]+', f, e); e = e.replace('〔', ' \\Com{').replace('〕', '} ')
    for a, b in zip('，、；：。？「」《》　', (', ', ', ', '; ', ': ', '. ', '? ', '“', '” ', '', '', ' / ')): e = e.replace(a, b)
    e = re.sub(r'\s+([,.;:?}”])', r'\1', e); e = re.sub(r'(^|[.?:|‖] |\{)([a-z])', lambda m: m[1] + m[2].upper(), re.sub(r' +', ' ', e)); return e.strip()
def table(z, e):
    """the two tables as LaTeX; the last cell of a row that has fewer cells than the table runs through to its end"""
    out, raw = [], []
    for lang, s, big, sm in (('z', z, 3.9, 3.35), ('e', e, 1.72, 1.72)):
        T = [[c.strip() for c in r.split('|')] for r in s.split('‖')]; n = max(map(len, T)); one = [r for r in T if len(r) == 1 and n > 1]
        def width(c): t = re.sub(r'\\RodInt\{\d+\}', '四四' if lang == 'z' else 'four', c); a = re.sub(r'\{\\Tab\w+ [^}]*\}', '', t); b = ''.join(re.findall(r'\{\\Tab\w+ ([^}]*)\}', t)); return len(re.sub(r'\\\w+|[{}]', '', a)) * big + len(b) * sm
        T0, W0 = T, (lambda c, width=width: width(re.sub(r'〔([^〔〕]*)〕' if lang == 'z' else r'\\Com\{([^{}]*)\}', r'{\\TabSm \1}', c))); T = [[re.sub(r'〔([^〔〕]*)〕' if lang == 'z' else r'\\Com\{([^{}]*)\}', r'{\\Tab%s \1}' % ('Sm' if lang == 'z' else 'Se'), c) for c in r] for r in T]
        w = [max([W0(r[j]) for r in T0 if j < len(r) and not (len(r) < n and j == len(r) - 1)] + [3]) for j in range(n)]
        for r in T0:      # a cell that runs through may still need more room than the columns under it have
            if len(r) < n: k = len(r) - 1; q = min(W0(r[k]), 78) - sum(w[k:]) - 4.6 * (n - 1 - k); w[-1] += max(q, 0)
        out.append([T, w, n]); raw.append((T0, W0))
    room = 160 - 8; a, b = (sum(o[1]) + 4.6 * (o[2] - 1) for o in out)
    def fit(o, W):      # the widest columns are broken until the table is no wider than W
        T, w, n = o[:3]; w = list(w); lim = [None] * n
        while sum(w) + 4.6 * (n - 1) > W:
            j = max(range(n), key=lambda i: w[i]); k = sorted(w)[-2] if n > 1 else 0; w[j] = lim[j] = max(min(w[j] - 2, W - 4.6 * (n - 1) - (sum(w) - w[j])), k - 2, 14)
            if w[j] <= 14: break
        return lim
    def high(o, lim, h):      # the height of a table in points when its columns are broken like this
        T, w, n = o[:3]; Q = 0
        for r in T:
            m = 1
            for j, c in enumerate(r):
                W = sum(q if q is not None else v for q, v in zip(lim[j:], w[j:])) + 4.6 * (n - 1 - j) if j == len(r) - 1 and len(r) < n else (lim[j] or 1e9); m = max(m, -(-o[3](c) // (W * .93)))
            Q += m * h
        return Q
    for o_, (T0, W0) in zip(out, raw): o_.append(lambda c, W0=W0, big=3.9 if W0 is raw[0][1] else 1.72: len(re.sub(r'\\\w+|[{}]', '', c)) * (3.6 if big > 2 else 1.7))
    if a + b <= room: la, lb = [None] * out[0][2], [None] * out[1][2]
    elif a <= 74: la, lb = [None] * out[0][2], fit(out[1], room - a)
    elif max(a, b) <= 158 and b > 95 and out[0][2] > 4: la, lb = [None] * out[0][2], [None] * out[1][2]      # one under the other
    else: la, lb = fit(out[0], 63), fit(out[1], 87)
    if any(la + lb) and out[1][2] > 2:      # three columns or more: one under the other, unless that is much higher
        na, nb = fit(out[0], 156), fit(out[1], 156)
        if high(out[0], na, 16.4) + high(out[1], nb, 12.6) + 10 <= 1.6 * max(high(out[0], la, 16.4), high(out[1], lb, 12.6)): la, lb = na, nb
    R_ = []
    for (T, w, n, _), lim, f, (T0_, W0_) in ((out[0], la, '\\TabZh', raw[0]), (out[1], lb, '\\TabEn', raw[1])):
        col = '@{}' + '@{\\hskip 13pt}'.join('l' if q is None else '>{\\raggedright\\arraybackslash}p{%.1fmm}' % q for q in lim) + '@{}'; L = []
        W1 = lambda r: W0_(r[0])      # the natural width of a heading that runs through the whole table
        for i, r in enumerate(T):
            k = len(r) - 1; c = r[k]
            if len(r) < n: W = sum(q if q is not None else v for q, v in zip(lim[k:], w[k:])) + 4.6 * (n - 1 - k); c = '\\multicolumn{%d}{@{}%s@{}}{%s}' % (n - k, 'l' if W1(T0_[i]) <= W else '>{\\raggedright\\arraybackslash}p{%.1fmm}' % W, c) if not k else '\\multicolumn{%d}{@{}>{\\raggedright\\arraybackslash}p{%.1fmm}@{}}{%s}' % (n - k, W, c)
            L.append(' & '.join(r[:k] + [c]))
        R_.append('{%s\\arrayrulecolor{Hairline}\\renewcommand{\\arraystretch}{1}\\begin{tabular}[t]{%s}\\hline\\noalign{\\vskip 2.5pt}%s\\\\[2pt]\\hline\\end{tabular}}' % (f, col, '\\\\'.join(L)))
    return R_
def items(w):
    import classics; U = json.load(open(R / 'tr/units.json', encoding='utf-8')); P = json.load(open(R / 'tr/pointed.json', encoding='utf-8')); f = R / 'tr/final.json'; EN = json.load(open(f, encoding='utf-8')) if f.exists() and not w.get('standin') else {}
    V = json.load(open(R / 'figures/survey.json', encoding='utf-8')); B = w['boards'] = {}; H = w['heads'] = {}; w['chapters'] = {}; w['headed'] = set(); w['runs'] = {}; w['macros'] = MACROS; w['_missing'] = [x['u'] for x in U if 'u' in x and str(x['u']) not in EN]; w['places'] = {}; w['need'] = {}
    for k, m in (('C:B138.1', 708), ('C:B149.1', 734), ('C:B149.3', 738)):      # two charts beside one another in the print, both titles above them
        x = U.pop(next(i for i, q in enumerate(U) if q.get('board') == k)); U.insert(next(i for i, q in enumerate(U) if q.get('u') == m) + 1, x)
    n = [0]; out = []; ch = j = 0; cur = None; after = False
    def token(raw): n[0] += 1; t = 'z%d' % n[0]; B[t] = dict(raw=raw); return '⟦%s⟧' % t
    def conv(x):
        s, Z, E = marks(P.get(str(x['u']), x['zh'])); s = req.circles(x['u'], s).strip().strip('　'); e = EN.get(str(x['u'])) or standin(s)
        put = lambda t, L, q: re.sub(q, lambda m: L[int(m[1]) - 1], t); e = classics.tex24(e)
        if x['kind'] in 'RG' or '‖' in s: a, b = table(put(s, Z, '⟪(\\d+)⟫'), put(e, E, r'\{\{S(\d+)\}\}')); return token('\\Boards{%s}{%s}{}{}\n' % (a, b)), None
        e = re.sub(r'\[this edition: [^\[\]]*\]', lambda m: '{\\zhsmall %s}' % m[0], e)
        if x['kind'] == 'V': e = e.replace(' / ', '\\unskip\\hfil\\break ' if e.count(' / ') < 17 else '\\Gap ')
        z = re.sub('　', '\\\\Gap ', small(s)).replace('¶', '\\par '); e = re.sub(r'\s*\\Com\{', r' {\\zhsmall ', e).replace(' / ', '\\Gap ').replace('¶', '\\par ')
        return put(z.replace('⟫⟪', '⟫\\hskip .7em ⟪'), Z, '⟪(\\d+)⟫'), put(e, E, r'\{\{S(\d+)\}\}')
    def split(z, e):
        """a heading and the small print behind it"""
        i, k = z.find('{\\zhsmall'), e.find('{\\zhsmall'); a = (z, e, '', '') if i < 1 else (z[:i].strip(), e[:k].strip() if k > 0 else e, z[i:], e[k:] if k > 0 else '')
        return re.sub('。$', '', a[0]), re.sub(r'\.$', '', a[1]), a[2], a[3]
    def new(z, e, head=False):
        nonlocal j, cur; j += 1; cur = ['unit', 'gusuryak-%03d.%d' % (ch, j), z, e]; out.append(cur)
        if head: w['headed'].add(cur[1])
        return cur
    vol = None
    for x in U:
        if 'board' in x:
            k = x['board']
            if k in draw.SKIP: continue
            if k in V: raw = '\\Boards{%s}{}{}{%s}\n' % (V[k], classics.tidyen(survey.FAULTS.get(k, '')))
            else: a, b, c, r = draw.draw(k); raw = '\\Boards{%s}{%s}{%s}{%s}\n' % (a.tex(), b.tex() if b else '', classics.tidyen(c or ''), classics.tidyen(' '.join(r)))
            t = token(raw); w['places'][k] = None
            if cur is None: new('', '')
            if after: h = 45 if k in V else a.height() if not b else max(a.height(), b.height()) if a.width() + b.width() + 5 < 160 else a.height() + b.height() + 4; w['need'][cur[1]] = '%dmm' % min(h + 34, 226)      # the heading stays with its drawing
            cur[2] += t; cur[3] += t; w['places'][k] = cur[1]; after = False; continue
        if x['kind'] == 'X': continue
        u, k = x['u'], x['kind']; z, e = conv(x)
        if u in VOLS: vol = [z, e]; continue
        if u == 611: vol = [vol[0] + '\\quad ' + z, vol[1] + ' \\quad ' + e]; continue                # 附録 stands with the title of the last part
        if u in HEADS:
            if vol: out.append(['volume', re.sub(r'\{\\zhsmall ([^{}]*)\}', r' {\\VolBy \1}', vol[0]).replace('\\Gap ', '\\quad '), re.sub(r'\{\\zhsmall ([^{}]*)\}', r'{\\VolBy \1}', vol[1]).replace('\\Gap ', '\\quad '), [q for q in VOLS.values()][sum(1 for q in out if q[0] == 'volume')][1]]); vol = None
            ch += 1; j = 0; cur = None; z1, e1, z2, e2 = split(z, e); q = 'gusuryak-%03d.0' % ch; H[q] = HEADS[u]; w['runs'][HEADS[u]] = RUNS.get(u, HEADS[u]); w['places'][u] = q; out.append(['unit', q, z1, e1])
            if z2: new(z2, e2); w['places'][u] = cur[1]
            continue
        if k in 'SHT':
            z1, e1, z2, e2 = split(z, e); new(z1, e1, True); w['places'][u] = cur[1]
            if z2: t = token(''); cur[2] += t + z2; cur[3] += t + e2
            after = True; continue
        if k in 'PQ' or cur is None and e is not None: new(z, e)
        elif e is None: cur = cur or new('', ''); cur[2] += z; cur[3] += z                          # a table
        else: t = '' if cur[2].endswith('⟧') else token(''); cur[2] += t + z; cur[3] += t + e
        w['places'][u] = cur[1]; after = after and k == 'M'      # a remark between a heading and its drawing
    assert ch == len(HEADS), ch; w['uplace'] = {str(k): v for k, v in w['places'].items()}
    f = lambda k: (lambda u: (u, re.sub(r'^\w+-0*', '', u)))(w['uplace'][k]); w['subst'] = dict(zip(('@LATIN@', '@LATINNO@', '@TURTLE@', '@TURTLENO@', '@O1@', '@O1NO@', '@O2@', '@O2NO@', '@O3@', '@O3NO@'), f('Q:Latin pairs yang') + f('C:B145.1') + f('113') + f('119') + f('137')))
    import slips_gusuryak, terms_gusuryak; slips_gusuryak.PLACE.update(w['uplace']); terms_gusuryak.fill(out, w)
    return out, []
