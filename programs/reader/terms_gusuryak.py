# -*- coding: utf-8 -*-
"""The glossary of the Gusuryak for the reader: the words, English and remarks of gusuryak/gloss/terms.py with their Korean readings (gusuryak/gloss/korean.py, Revised Romanization; READ where the word is a unit or is read otherwise).
fill() chooses the passages: for words of one character those where the words of an entry stand together, or the ones in AT (numbers of tr/units.json).      Claude Opus 5.6 at effort max, 28 Dec 2026"""
import importlib.util, re, sys; from pathlib import Path
R = Path('gloss')
def mod(n): s = importlib.util.spec_from_file_location('gus_' + n, R / (n + '.py')); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
K, W = mod('korean'), mod('terms')
READ = {'〇': 'yeong', '釐': 'ri', '里': 'ri', '分': 'pun', '絫': 'ru', '兩': 'nyang', '两': 'nyang', '辰': 'jin', '率': 'yul', '廉': 'yeom'}
def reading(z):
    out = []
    for v in z.split('/'):
        x = READ.get(v) or K.rr(v); assert '?' not in x, (v, x)
        if x not in out: out.append(x)
    return ', '.join(out)
SOURCES = []
INTRO = "The technical words of the text with the English used for them here. Under each word stands its Korean reading, as the author would have said it. The numbers on the right lead to passages where the word stands."
pw = lambda t: re.sub(r'10\^(\d+)', r'\\(10^{\1}\\)', t)
G = [(g, [(z, reading(z), pw(e), pw(n), '') for z, e, n in L]) for g, L in W.G]
AT = {'九數': '', '略': '', '按': '120 654', '道/器': '49', '日/月/星/辰': '179 181', '太陽/太陰/少陽/少陰': '179 427', '率': '216 217', '位/首位/尾位/末位': '26 36', '〇/零': '159', '呼/對呼': '80', '九九': '64 74', '宮': '694 748', '子': '707', '脊': '700 725', '隊': '744', '匣': '665', '勾': '618', '畒': '197 278', '整': '156', '筭': '48', '格': '78', '和/平/長': '319', '衰/衰分': '333 345', '因/囙': '108', '步/尋/常/端/匹/里': '20', '忽/絲/毫/釐/分/寸/尺/丈/引': '20', '結/負/束/把': '20', '圭/撮/抄/勺/合/升/斗/石/斛/龠': '21', '黍/絫/銖/錙/分/两/兩/斤/鈞': '22', '錢/文/貫/錠': '22', '圭/梯': '431', '正/負': '568', '矩極': '392', '天元一': '331'}
PLACES = {}
def fill(items, w):
    import classics as C
    T = [(x[1], re.sub('[，。：；、？！「」『』《》· ]', '', C.plain(x[2]))) for x in items if x[0] == 'unit' and x[1] not in w['heads']]; PLACES.clear()
    for _, L in G:
        for z, *_ in L:
            V = z.split('/')
            if z in AT:
                D = dict(T); P = [w['uplace'][u] for u in AT[z].split()]; P = [u for u in P if any(v in D.get(u, '') for v in V)]      # a place inside a table is no text
                if not P and AT[z]: P = [u for u, t in T if all(v in t for v in V)][:2] or [u for u, t in T if V[0] in t][:2]
            elif all(len(v) == 1 for v in V): P = [u for u, t in T if all(v in t for v in V)][:3] if len(V) > 1 else []
            else: continue
            PLACES[z] = ' '.join(re.sub(r'^\w+-', '', u) for u in dict.fromkeys(P))
