# -*- coding: utf-8 -*-
"""Places where the print of the Gusuryak does not fit: where, what the print has, what is needed, why. Every place was looked up on the scan of the National Library of Korea. Places in the running text by the number of the
passage (tr/units.json), places in boards and charts by their ID; the loader (own_gusuryak.py) gives PLACE, the passages of this edition.      Claude Opus 5.6 at effort max, 28 Dec 2026."""
import re
PLACE = {}
R = [
    ('A042.1', '18', '28', '$4\\times7=28$; a rod is missing.'),
    ('A053.2', '4589', '5589', 'The text has 5589; a rod is missing.'),
    ('A059.2', '260', '360', 'The question and the text have 360.'),
    ('B023.1', '284', '384', 'Twice 192.'),
    ('B024.1', '2', '3', 'The row is 3, 12, 48.'),
    ('B026.1', '28', '128', 'Twice 64; the 1 is left out.'),
    ('B098.1', '2 seok', '3 seok', 'The question has 3 seok, and the digits then make 6; a stroke is missing.'),
    ('B102.2', 'six digits', 'as in the second drawing', 'The remainders were calculated step by step; wrong are the rows 3, 6, 10, 11, 13, and 14 from above.'),
    ('B116.2', '6 and 8', '16 and 81', '$4\\times4$ and $9\\times9$ on the strip for squares.'),
    ('B124.4', '7', '11', 'The numbers 1 to 16, each once.'),
    ('Q:six yin', '31', '33', 'The sums; 31 stands already in the second row.'),
    ('Q:seven yin', '38', '28', 'The sums; 38 stands already in the third row.'),
    ('Q:eight yang', '36', '26', 'The sums; 36 stands already in the fourth row.'),
    ('Q:nine yin', '37, 5, and an empty cell', '5, 37, and 1', 'The sums; the two numbers have changed places.'),
    ('Q:ten', '30', '31', 'The sums; 30 stands beside it.'),
    ('Q:ten pure', '0 7', '0 5', 'The sums.'),
    ('Q:ten crossed', '0 6', '0 10', 'The sums; the lower sign is worn.'),
    ('Q:ten joined', '21 twice, no 31', 'not found', 'One row has 495, three columns have 485, 525, and 495; no single change repairs it.'),
    ('C:B146.1', '23', '51', 'The sums; 23 stands already in the group around 5.'),
    ('C:B147.1', '31 and 28', '36 and 38', 'The sums; four of the nine squares still have 163, 160, 165, and 168 and not 164.'),
    ('C:B148.1', '44', '40', 'The sums; 44 stands already in the ring around 3.'),
    ('C:B151.1', '35', '33', 'The sums; 35 stands already in the ring above.'),
    (142, '初咨呼', '初，却呼', 'After “as at first” the next call begins; 却 is “then”.'), (297, '四而', '四而一', 'Three times the square, divided by 4: the 一 of the phrase is missing.'), (615, '〇 before 一', '〇 before 只一', 'The circle that divides the steps stands one step too early.'), (653, '右上, above on the right', '左上, on the left', 'The 7 is the first digit of the pair and stands on the left of the 3.'), (672, '偶然, by chance', '隅法, corner divisor', 'Square divisor, edge divisor, and corner divisor are named together.'),
    (19, '䂓方, squares with a compass', '矩方, with a square', '䂓 stands twice; the usual words have 矩 for squares.'), (61, '二十八, 28', '二十四, 24', '$8\\times3=24$'), (78, '二題, 2 problems', '三題, 3', 'Three problems follow.'),
    (80, '下二筭, 2 rods', '三, 3', '300 is set beside the 60.'), (113, '74520', '74589', 'With the 69 left over in the division.'), (115, '三十, 30', '三百, 300', 'The first digit of 360 is taken.'),
    (127, '千六两, 1006', '十六两, 16', 'A geun has 16 nyang.'), (127, '二百斤, 200', '三百斤, 300', '$4800/16=300$'), (135, '二十一, 21', '三十一, 31', '$100-69=31$'),
    (161, '四分一之二, 2', '之三, 3', 'The working has the numerator 3.'), (161, '六除三之二, 2/3 by 6', '6 by 2/3', 'The working and its result, 9, belong to 6 divided by 2/3.'),
    (174, 'the quotient is the fraction', 'its denominator', '$54/6=9$, and 6 is 1/9 of 54.'), (175, '2/3 by 3/5', '3/5 by 2/3', 'This gives the 9/10 of the text.'), (233, '以以', '以', 'The sign stands twice.'),
    (250, '七十六寸, height now', '44', '76 chon is the height that is lost: $120-76=44$.'), (269, '13 jang 5 cheok', '4 jang 5 cheok', 'The question asks what is added to the 9 jang.'), (315, '□直田', '如直田, as for a rectangular field', 'Only specks are left of the first sign.'),
    (330, '步, bo', '尺, cheok', 'The problem counts in cheok.'), (351, '六十四两, 64 nyang', '寸, cubic chon', '$4\\times4\\times4=64$'), (355, '一十八, 18, with 4 each and 3 each', '28, with 4 each and 8 each', 'The first mixture costs 5 8/9 jeon a geun, the second 7.'),
    (381, '勾大於勾為股', 'not found', 'The words of the remark are out of order.'), (387, '子, where the eye is', '辛', '子 marks the height of 庚 again, and 辛子 is the difference of 3 cheok.'), (389, '乙丙, third rate', '乙戊', 'The whole distance from the eye to the object.'),
    (397, '苐一率, first, twice', '苐二率, second', 'The second and the third are multiplied.'), (411, '丙影', '两影, the 2 shadows', 'Their difference is taken.'), (419, '12 as first rate, 48 as second', '48 first, 12 second', 'The shadow is upright now: $12\\times12/48=3$ cheok.'),
    (444, '3604, the total', '1802', 'Half of the product.'), (456, '前幾立', '前幾位, the first terms', 'The left half of 位 is not there.'), (456, '加入三歸', '三歸, divide by 3', 'Three terms are three times the middle one; so [[457]] has it.'),
    (484, '如本本位', '如本位', '本 stands at the foot of one column and again at the head of the next.'), (485, '六忽, 6 hol', '五忽, 5', '1 has been taken away.'), (485, '兆 for $10^{16}$, then for $10^{12}$', 'one of the two', 'The first number is right with the one, the second with the other.'),
    (504, '滯從', '帶從, with appended terms', 'The name of the method.'), (520, '672200', '672300', '$(16800+10)\\times40-100$'), (520, '810 in the last pen', 'a multiple of 20', '40 pens have 16400 head, 41 have 17220.'),
    (522, '□日數', '末日數, the last day', 'The foot of the column is damaged.'), (563, '三之二, 2/3', '3 times', '$90=3\\times30$ and $78=3\\times26$'), (578, '三色, 3 colors', '硃, vermilion', 'Yellow and green are still there in the next step.'),
    (578, '右行, right column', '中行, middle', '54 and 5760 are 9 times 6 and 640 of the middle column.'), (581, '右行, right column, 3 times', '左行, left', 'So the numbers stand in the diagrams.'), (588, '雞七, 7 chickens', '九, 9', 'Twice 4 and a half; the method has 9.'),
    (592, '青五, blue 5', '一, 1', '$43500/5=8700$ is for 1 cheok.'), (592, '紅五, red 5', '四, 4', '44400 is for 4 cheok.'), (592, '紅綿, floss', '紅錦, brocade', 'The question has brocade.'),
    (597, '粟木, wood', '粟米, rice', 'The name of the chapter.'), (597, '正員', '正負, positive and negative', 'The usual words for this chapter.'), (605, '凖乗, multiplying', '凖除, dividing', 'The name of the method in Part B.'),
    (670, '筭于, reckoned', '等于, equal to', 'So the words before it for the first digit.'), (694, '□行', 'not found', 'One sign is worn at the foot of the column.'), (695, '毋數', '母數, mother numbers', 'Beside 子數, the child numbers.'),
    (742, '1148', '1176', '$8\\times147=1176$'), (752, '徑緯', '經緯, warp and weft', 'The words of weaving.'),
]


def commas(s):
    def one(part, c): return re.sub(r"(?<![\d.])(\d{4,})(?!\d)", lambda m: re.sub(r"(?<=\d)(?=(?:\d{3})+$)", c, m.group(1)), part)
    return "".join(one(x, "{,}" if x.startswith("$") else ",") for x in re.split(r"(\$[^$]*\$)", s)).replace('“', '``').replace('”', "''")


def tex(label=None):
    out, last = ["\\begingroup\\small\\setlength{\\parskip}{0pt}\\noindent\\SlipLine{\\itshape Passage}{\\itshape In the print}{\\itshape Needed}{\\itshape Why}\\vskip1pt\\Rule\\vskip2pt\n"], None
    for k, a, b, c in sorted(R, key=lambda r: [int(x) for x in re.findall(r'\d+', PLACE[str(r[0])])]):
        u = PLACE[str(k)]; q = re.sub(r'^\w+-0*', '', u); out.append("\\SlipLine{%s}{%s}{%s}{%s}\n" % ("\\Go{u-%s}{%s}" % (u, q) if u != last else "", commas(a), commas(b), commas(c))); last = u
    out.append("\\vskip 2pt\\Rule\\par\\endgroup\n"); go = lambda m: '\\Go{u-%s}{%s}' % (PLACE[m[1]], re.sub(r'^\w+-0*', '', PLACE[m[1]])); return re.sub(r'\[\[(\d+)\]\]', go, "".join(out)) + worn()


def worn_rows():
    """(passage, as it looks, read here, what is left, reason)"""
    import importlib.util; q = importlib.util.spec_from_file_location('gus_worn', 'worn.py'); m = importlib.util.module_from_spec(q); q.loader.exec_module(m)
    W = [(113, '變本身為', '變本身為一', 'a blank of one sign', '3 times 6 is 18: 1 here and 8 below'), (392, '斜界', '斜界一', 'traces of a level stroke', 'one slanting line is drawn'), (686, '二十四', '三十四', 'a trace of the middle stroke is left', 'the four numbers make 34')] + [(u, a.replace('/', ''), b.replace('/', ''), seen, why) for at, u, a, b, seen, why in m.W]
    return W


def worn():
    """the second table: signs of which a stroke is worn away, as they look and as they are read (from tr/worn.py)"""
    W = worn_rows()
    out = ["\n\\Subhead{Worn signs}\n\\noindent In some places a stroke is worn away in the print, so that a 三 looks like a 二, or a 二 like an 一. The signs of this table were read with the help of the calculation, of the length and the distance of the strokes that are left, and of the room on the page. The Chinese text has them as they are read here.\\par\\smallskip\n"
           "\\begingroup\\small\\setlength{\\parskip}{0pt}\\noindent\\SlipLine{\\itshape Passage}{\\itshape As it looks}{\\itshape Read here}{\\itshape What is left, and the reason}\\vskip1pt\\Rule\\vskip2pt\n"]; last = None
    for k, a, b, seen, why in sorted(W, key=lambda r: [int(x) for x in re.findall(r'\d+', PLACE[str(r[0])])]):
        u = PLACE[str(k)]; n = re.sub(r'^\w+-0*', '', u); t = seen[0].upper() + seen[1:] + '; ' + why + '.'; out.append("\\SlipLine{%s}{%s}{%s}{%s}\n" % ("\\Go{u-%s}{%s}" % (u, n) if u != last else "", a, b, t)); last = u
    return "".join(out) + "\\vskip 2pt\\Rule\\par\\endgroup\n"
