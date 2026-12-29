# -*- coding: utf-8 -*-
"""Korean readings of Chinese words in the Revised Romanization, with the changes of sound at the joints and the rule for the first syllable (率 yul/ryul, 禮 ye). Readings of the characters: the table of the free package hanja 0.15.1.
  from korean import rr; rr('九數略') -> 'gusuryak'      Claude Opus 5.6 at effort max, 28 December 2026"""
import json, re, sys; from pathlib import Path
F = Path(__file__).resolve().parent / 'hangul.json'
if not F.exists():
    t = open(sys.argv[1], encoding='utf-8').read(); T = {}
    for a, b in re.findall(r'"(\\u[0-9A-F]{4}|\\U[0-9A-F]{8}|.)": "(\\u[0-9A-F]{4}|.)"', t): T[json.loads('"%s"' % a) if a.startswith('\\u') else chr(int(a[2:], 16)) if a.startswith('\\U') else a] = json.loads('"%s"' % b) if b.startswith('\\') else b
    F.write_text(json.dumps(T, ensure_ascii=False), encoding='utf-8')
T = json.load(open(F, encoding='utf-8'))
FIX = {'率': '률', '数': '수', '筭': '산', '乗': '승', '减': '감', '畒': '묘', '两': '냥', '囙': '인', '緫': '총', '総': '총', '啚': '도', '荅': '답', '隐': '은', '㢘': '렴', '凖': '준', '絫': '루', '竒': '기', '徧': '편', '䂓': '규', '叅': '참', '度': '도', '更': '경', '合': '합', '索': '색', '説': '설', '說': '설', '樂': '악', '易': '역', '什': '십', '參': '삼', '北': '북', '不': '불', '兀': '원', '羃': '멱', '罫': '괘', '里': '리', '兩': '량', '垜': '타', '捄': '구', '鋪': '포', '朒': '뉵', '遍': '편', '逓': '체', '遞': '체', '借': '차', '欄': '란', '籌': '주', '珠': '주', '車': '차', '切': '절', '身': '신', '柱': '주', '頭': '두'}
I = 'g kk n d tt r m b pp s ss _ j jj ch k t p h'.split(); V = 'a ae ya yae eo e yeo ye o wa wae oe yo u wo we wi yu eu ui i'.split(); E = {0: '', 1: 'k', 4: 'n', 8: 'l', 16: 'm', 17: 'p', 21: 'ng'}
def syl(c): n = ord(c) - 0xAC00; return n // 588, n % 588 // 28, n % 28
def first(i, v):
    """the first syllable of a word: 량 -> 양, 로 -> 노, 녀 -> 여"""
    y = v in (2, 3, 6, 7, 12, 17, 20)
    return 11 if i == 5 and y or i == 2 and v in (6, 12, 17, 20) else 2 if i == 5 else i
def hangul(w): return ''.join(FIX.get(c, T.get(c, '?')) for c in w)
def rr(w):
    S = [list(syl(c)) if '가' <= c <= '힣' else None for c in hangul(w)]
    if None in S: return '?' + w
    if S: S[0][0] = first(S[0][0], S[0][1])
    out = ''
    for k, (i, v, f) in enumerate(S):
        if w[k] == '率' and k and S[k - 1][2] in (0, 4): i = 11      # 비율, 전율
        p = S[k - 1][2] if k else 0; a = I[i] if I[i] != '_' else ''
        if k:
            if p == 1: out = out[:-1] + ('g' if i == 11 else 'ng' if i in (2, 5, 6) else 'k'); a = 'n' if i == 5 else a
            elif p == 17: out = out[:-1] + ('b' if i == 11 else 'm' if i in (2, 5, 6) else 'p'); a = 'n' if i == 5 else a
            elif p == 8: out = out[:-1] + ('r' if i == 11 else 'l'); a = 'l' if i in (2, 5) else a
            elif p == 4 and i == 5: out = out[:-1] + 'l'; a = 'l'
            elif p in (16, 21) and i == 5: a = 'n'
        out += a + V[v] + E[f]
    return out
if __name__ == '__main__':
    import terms
    for g, L in terms.G:
        for zh, en, note in L: print(zh, '|', '; '.join(rr(w) for w in zh.split('/')))
