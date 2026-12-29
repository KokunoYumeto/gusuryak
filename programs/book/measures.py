# -*- coding: utf-8 -*-
"""The page "Measures and Numbers" of the Gusuryak reader -> classics/measures_gusuryak.tex. The sizes are those that Choi gives in his chapter on the names of numbers (passages 20, 21, 22, 24, 35, 36 of tr/units.json).
  python -B -X utf8 book/measures.py      Claude Opus 5.6 at effort max, 28 December 2026"""
import sys; from pathlib import Path
C = Path('classics'); sys.path[:0] = [str(C)]
import own_gusuryak as O
w = {}
if not (C / 'measures_gusuryak.tex').exists(): (C / 'measures_gusuryak.tex').write_text('', encoding='utf-8')
O.items(w); at = lambda u: (lambda i: '\\Go{u-%s}{%s}' % (i, i.split('-')[1].lstrip('0')))(w['uplace'][str(u)])
e = '\\emph{%s}'
LEFT = [('Length', 20, [('忽', 'hol', 'the thread that a silkworm spins'), ('絲', 'sa', '10 *hol*'), ('毫', 'ho', '10 *sa*'), ('釐', 'li', '10 *ho*'), ('分', 'pun', '10 *li*'), ('寸', 'chon', '10 *pun*'), ('尺', 'cheok', '10 *chon*'), ('丈', 'jang', '10 *cheok*'), ('引', 'in', '10 *jang*'),
  ('步', 'bo', '5 or 6 *cheok*'), ('尋', 'sim', '8 *cheok*'), ('常', 'sang', '2 *sim*'), ('端', 'dan', 'a length of cloth, 5 or 4 *jang*'), ('匹', 'pil', 'a bolt of cloth, 32 or 24 *cheok*, in Korea 40 or 35'), ('里', 'ri', '360 or 300 *bo*')]),
 ('Fields', 20, [('畝', 'myo', '240 square *bo*, in China'), ('把', 'pa', '1 *cheok* of the Korean field foot, square'), ('束', 'sok', '10 *pa*'), ('負', 'bu', '100 *pa*'), ('結', 'gyeol', '10,000 *pa*')]),
 ('Money', 22, [('文', 'mun', 'one coin'), ('貫', 'gwan', '1,000 *mun*'), ('錠', 'jeong', '5 *gwan*'), ('錢', 'jeon', 'in Korea 10 *mun*'), ('兩', 'nyang', 'in Korea 100 large or 400 small coins')])]
RIGHT = [('Grain', 21, [('圭', 'gyu', '6 grains of millet'), ('撮', 'chwal', '10 *gyu*'), ('抄', 'cho', '10 *chwal*'), ('勺', 'jak', '10 *cho*'), ('龠', 'yak', '1,200 grains, what the pipe of the yellow bell holds'), ('合', 'hap', '10 *jak*, or 2 *yak*'), ('升', 'seung', '10 *hap*'), ('斗', 'du', '10 *seung*'), ('斛', 'gok', '10 *du*, also called 石 *seok*'), ('石', 'seok', 'in Korea 15 *du*')]),
 ('Weight', 22, [('黍', 'seo', 'a grain of millet'), ('絫', 'ru', '10 *seo*'), ('銖', 'su', '10 *ru*'), ('分', 'pun', '6 *su*'), ('錙', 'chi', '8 *su*'), ('兩', 'nyang', '24 *su*; later divided into 10 *jeon* 錢, 100 *pun* 分, and 1,000 *li* 釐'), ('斤', 'geun', '16 *nyang*'), ('稱', 'ching', '15 *geun*, in Korea 100'), ('鈞', 'gyun', '30 *geun*'), ('石', 'seok', '4 *gyun*'), ('引', 'in', '200 *geun*')]),
 ('Small numbers', 24, [('分 釐 毫 絲 忽', 'pun, li, ho, sa, hol', '1/10, 1/100, and so on, down to 1/100,000'), ('微 纖 沙 塵 埃 渺 漠', 'mi, seom, sa, jin, ae, myo, mak', 'go on in the same way')]),
 ('Great numbers', 35, [('億 兆 京', 'eok, jo, gyeong', '\\(10^{8}\\), \\(10^{16}\\), \\(10^{24}\\) in the middle count, which he uses; \\(10^{5}\\), \\(10^{6}\\), \\(10^{7}\\) in the lower; \\(10^{8}\\), \\(10^{16}\\), \\(10^{32}\\) in the upper'), ('垓 秭 穰 溝 澗 正 載', 'hae, ja, yang, gu, gan, jeong, jae', '\\(10^{32}\\), \\(10^{40}\\), and so on, up to \\(10^{80}\\)')])]
import re
it = lambda s: re.sub(r'\*([^*]+)\*', r'\\emph{\1}', s)
def block(T):
    o = []
    for name, u, L in T:
        o.append('{\\color{Ink}%s}\\hfill %s\\par\\vskip 3pt\\Rule\\vskip 4pt\n\\begin{tabular}{@{}>{\\raggedright\\arraybackslash}p{0.31\\linewidth}@{\\hskip .03\\linewidth}>{\\raggedright\\arraybackslash}p{0.66\\linewidth}@{}}' % (name, at(u)))
        o += ['%s \\emph{%s}&%s\\\\' % (z, r, it(s)) for z, r, s in L]; o.append('\\end{tabular}\\par\\vskip 9pt')
    return '\n'.join(o)
t = '\\noindent The sizes that Choi Seok-jeong gives. Where two sizes stand, the books differ, or China and Korea. The numbers lead to the passages.\\par\n\\vskip 8pt\n\\noindent\\begin{minipage}[t]{.47\\linewidth}\\small\\raggedright\n%s\n\\end{minipage}\\hfill\n\\begin{minipage}[t]{.49\\linewidth}\\small\\raggedright\n%s\n\\end{minipage}\\par\n' % (block(LEFT), block(RIGHT))
(C / 'measures_gusuryak.tex').write_text(t, encoding='utf-8', newline='\n'); print(len(t), 'characters')
