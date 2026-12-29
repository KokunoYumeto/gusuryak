# -*- coding: utf-8 -*-
"""Signs of the running text of which a stroke is worn away or that had been misread. Each was looked up on an enlarged scan (look/cols.py) after the translator's remarks on numbers that do not fit; where a stroke is lost, the
calculation and the room on the page decide. W = (place, passage, old words of the column, new words, what can be seen, why); SEEN is the short form for the table in the book: (passage, as it looks, read here, why).
  python -B -X utf8 tr/worn.py go      changes text/, writes text/_changes.tsv, runs units.py and carries the changes into tr/pointed.json (once)
Claude Opus 5.6 at effort max, 28 December 2026"""
import difflib, json, re, subprocess, sys; from pathlib import Path
R = Path(__file__).resolve().parent.parent
W = [
 ('A062.9', 124, '元數减一', '元數减二', 'a trace of the lower stroke is left', '12 has gone down to 10'),
 ('A077.5', 161, '次子一', '次子二', 'one stroke and the end of a second', '120 times 2, divided by 3, is 80'),
 ('A078.7', 161, '一十四六一十八', '一十四之一十八', 'the foot of 之 is worn', '18/14 is 1 2/7'),
 ('A080.5', 165, '八之　十一', '八之一十一', 'a blank of one sign', '20 1/2 less 4 8/9 is 15 11/18'),
 ('A081.5', 168, '其五之二', '其五之三', 'the lowest stroke is lost', '3/5 of 30 is 18'),
 ('A088.1', 176, '此四之二', '此四之三', 'the middle stroke is lost', 'the question has 3/4'),
 ('A089.1', 176, '得整二數', '得整三數', 'the lowest stroke is lost', '24 divided by 7 is 3, with 3 left'),
 ('A119.3', 279, '日/之二', '日/之三', 'the lowest stroke is lost, both strokes left are of one length', '12 times 9, divided by 30, is 3 3/5'),
 ('A132.4', 330, '續商一步', '續商二步', 'one stroke, low in its place', 'the side is 32, and 30 came first'),
 ('A137.7', 346, '/十可知', '/十一可知', 'a blank of one sign', 'the grade of B is 11'),
 ('A145.8', 365, '問八園', '問入園', 'the print cuts 入 and 八 alike', 'one goes into the garden'),
 ('A161.8', 394, '亦以二通', '亦以三通', 'the two strokes stand as far apart as in a 三, the middle one is lost', '3 times 144 is 432'),
 ('B008.5', 440, '七十一枚', '七十二枚', 'one stroke, low in its place', 'eight rings of 9, 18, … 72 and one in the middle make 325'),
 ('B020.6', 463, '百二十个', '百三十个', 'the two strokes stand far apart, the middle one is lost', '153 times 10'),
 ('B021.4', 464, '也二為首', '也三為首', 'the two strokes stand farther apart than in the next 二', 'the row is 3, 6, 12, 24, 48'),
 ('B022.5', 466, '與中一', '與中二', 'a trace of the upper stroke is left', 'four numbers have two in the middle'),
 ('B046.7', 524, '四□以', '四二以', 'two worn strokes', 'the number begins 4, 2'),
 ('B048.2', 531, '不察', '乗察', 'the upper half of 乗 is worn', 'the rule after it multiplies crosswise'),
 ('B055.7', 551, '十百二十', '七百二十', 'the hook of 七 is worn', 'half of 1,440'),
 ('B055.9', 551, '二百合', '三百合', 'the upper stroke is lost, with an empty space above', '240, 180, and 300 make 720'),
 ('B061.8', 558, '不足二升六合', '不足三升六合', 'the upper stroke is lost', '6 seung less 2 seung 4 hap'),
 ('B061.9', 558, '斗一/升四合', '斗二/升四合', 'a trace of the upper stroke is left', 'twice 6 seung 2 hap'),
 ('B065.3', 563, '甲/一', '甲/二', 'one stroke, low in its place', '20 and 60 make 80'),
 ('B080.9', 582, '以一除', '以二除', 'one stroke, low in its place', '12 mun for 2 pears'),
 ('B082.2', 585, '牛二', '牛三', 'the upper stroke is lost, a trace of it is left', 'the question has 3 oxen'),
 ('B098.6', 622, '進二於', '進三於', 'the lowest stroke is lost, both strokes left are of one length', '30 seung are 3 du'),
 ('B098.9', 622, '下進一', '下進二', 'one short stroke', '6 and 2 make 8'),
 ('B099.6', 625, '減二餘七', '減三餘七', 'the lowest stroke is lost, both strokes left are of one length', '10 less 3'),
 ('B103.8', 633, '七斗一升', '七斗二升', 'one stroke, low in its place', '508.8 less 491.52 is 17.28'),
 ('B103.8', 633, '又商一視苐四', '又商二視苐四', 'one stroke, high in its place', 'the next words have 20'),
 ('B103.8', 633, '斗二升八合四', '斗三升八合四', 'the lowest stroke is lost, both strokes left are of one length', '20 times 8.192 seung is 163.84 seung'),
 ('B108.7', 643, '以三一相乗', '以三三相乗', 'one short stroke, the middle one of 三', 'the sum is 3 times 3'),
 ('B143.1', 720, '二十六子', '三十六子', 'the two strokes stand far apart, the middle one is lost', 'nine groups of four')]
def pointed(p, old, new):
    """carries the change of the words old -> new into the punctuated words p"""
    sign = lambda c: not re.match(r'[，、；：。？！「」『』《》〈〉¶\s]', c); B = [(i, c) for i, c in enumerate(p) if sign(c)]; a = ''.join(c for c in old if sign(c)); b = ''.join(c for c in new if sign(c)); assert ''.join(c for i, c in B) == a, (p[:40], old[:40])
    q = list(p)
    for t, i, j, k, m in reversed(difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes()):
        if t == 'replace' and j - i == m - k:
            for x in range(j - i): q[B[i + x][0]] = b[k + x]
        elif t == 'insert': q.insert(B[i][0], b[k:m])
        elif t != 'equal': raise SystemExit(('not a plain change', t, a[i:j], b[k:m]))
    return ''.join(q)
if __name__ == '__main__' and 'go' in sys.argv:
    U0 = {x['u']: x for x in json.load(open(R / 'tr/units.json', encoding='utf-8')) if 'u' in x}; log = []
    assert '元數减二' not in (R / 'text/A062.txt').read_text(encoding='utf-8'), 'already done'
    for at, u, a, b, seen, why in W:
        p, c = at.split('.'); f = R / 'text' / (p + '.txt'); L = f.read_text(encoding='utf-8').split('\n'); k = L[int(c) - 1].count(a); assert k == 1, (at, a, k, L[int(c) - 1]); L[int(c) - 1] = L[int(c) - 1].replace(a, b); f.write_bytes('\n'.join(L).encode('utf-8'))
        x = [(s, t) for s, t in zip(re.sub(r'[/　]', '', a), re.sub(r'[/　]', '', b)) if s != t][:1] if len(re.sub('/', '', a)) == len(re.sub('/', '', b)) and '　' not in a else [('', '一')]
        log.append('\t'.join([p, c, x[0][0] or '　', x[0][1], 'C', '%s; %s (28 December 2026)' % (seen, why)]))
    f = R / 'text/_changes.tsv'; f.write_bytes((f.read_text(encoding='utf-8').rstrip('\n') + '\n' + '\n'.join(log) + '\n').encode('utf-8'))
    print(subprocess.run([sys.executable, '-B', '-X', 'utf8', str(R / 'tr/units.py')], capture_output=True, text=True, encoding='utf-8').stdout)
    U1 = {x['u']: x for x in json.load(open(R / 'tr/units.json', encoding='utf-8')) if 'u' in x}; assert U0.keys() == U1.keys(); ch = [u for u in U0 if U0[u]['zh'] != U1[u]['zh']]; print('passages changed:', ch); assert set(ch) == {w[1] for w in W}, set(ch) ^ {w[1] for w in W}
    P = json.load(open(R / 'tr/pointed.json', encoding='utf-8')); n = 0
    for u in ch:
        if str(u) in P: P[str(u)] = pointed(P[str(u)], U0[u]['zh'], U1[u]['zh']); n += 1
    json.dump(P, open(R / 'tr/pointed.json', 'w', encoding='utf-8', newline='\n'), ensure_ascii=False, indent=0); print(n, 'punctuated passages changed')
