# -*- coding: utf-8 -*-
"""tr/first.json (the translator's English) -> tr/final.json: single places by hand (tr/hand.py), then rules that make spacing, units, and table cells alike; tr/changes.tsv has every passage that changed, with the reasons.
Also puts the Chinese of three passages into the order of the sense (hand.ZH) in tr/pointed.json.
  python -B -X utf8 tr/edit.py        A place that does not fit stops the program.   Claude Opus 5.6 at effort max, 28 December 2026"""
import json, re, sys; from pathlib import Path
R = Path(__file__).resolve().parent.parent; sys.path[:0] = [str(R / 'tr')]; import hand
A = {int(k): v for k, v in json.load(open(R / 'tr/first.json', encoding='utf-8')).items()}; U = {x['u']: x for x in json.load(open(R / 'tr/units.json', encoding='utf-8')) if 'u' in x}; N = dict(A); WHY = {}
def why(u, w): WHY.setdefault(u, []); w in WHY[u] or WHY[u].append(w)
def rule(name, f, us=None):
    n = 0
    for u in us or sorted(N):
        t = f(u, N[u])
        if t != N[u]: N[u] = t; why(u, name); n += 1
    print('%4d  %s' % (n, name))
for u, t, w in hand.WHOLE: N[u] = t; why(u, w)
for u, a, b, w in hand.E:
    k = N[u].count(a); assert k == 1, (u, k, a); N[u] = N[u].replace(a, b); why(u, w)
print('%4d  whole passages by hand, %d single places' % (len(hand.WHOLE), len(hand.E)))
table = lambda u: U[u]['kind'] in 'RG' or '‖' in N[u]
rule('"starless sky" without an article, as sun, moon, and stars', lambda u, e: re.sub(r'(^|‖ |\| )The starless sky, the fourth rate', r'\1Starless sky, the fourth rate', e))
SYS = [x.split() for x in ('seok du seung hap jak cho chwal gyu', 'nyang jeon pun li ho sa hol', 'jang cheok chon pun li', 'ri bo cheok')]
def units(u, e):
    for L in SYS:
        for i, a in enumerate(L):
            for b in L[i + 1:]: e = re.sub(r'(\d %s)(?:, and |, | and )(?=\d[\d,/ ]* %s\b)' % (a, b), r'\1 ', e)
    return e
rule('the parts of one measure without commas and "and"', units)
LOW = set('Original Working Open Hidden The Side Area Individual Each Larger Smaller Difference Appended Breadth Length Cube Square Silver Gold Pepper Cloves Cassia Asafetida Cardamom Right Left Middle Positive Negative Sheep Horses Oxen Red Blue Yellow Adding Multiplying Taking Dividing Sum Whole Total Height Separate Calculated'.split())
def low(s):
    m = re.match(r'\s*([A-Z][a-z]+)', s); return s[:m.start(1)] + s[m.start(1)].lower() + s[m.start(1) + 1:] if m and m[1] in LOW and not s.strip().endswith('.') else s
def cells(u, e):
    if not table(u) or u < 34: return e
    out = []
    for r in e.split(' ‖ '):
        c = r.split(' | ')
        for i, x in enumerate(c):
            if i == 0 and len(c) > 1: continue
            a, *b = re.split(r'(\\Com\{[^{}]*\})', x); y = low(a) if a.strip() else a
            c[i] = y + ''.join('\\Com{' + ' ○ '.join(low(z) for z in q[5:-1].split(' ○ ')) + '}' if q.startswith('\\Com{') else q for q in b)
        out.append(' | '.join(c))
    return ' ‖ '.join(out)
rule('blanks around a circle that divides', lambda u, e: re.sub(r'(^|\{|¶) +○', r'\1○', re.sub(r' *○ *', ' ○ ', e)).strip())
rule('cells of tables begin with small letters unless they are sentences', cells)
rule('a blank before and after small print', lambda u, e: re.sub(r'(?<=\})(?=\\Com\{)', ' ', re.sub(r'(?<!\{\{)(?<=\})(?=[A-Za-z0-9“])', ' ', re.sub(r'(?<=[^\s{“(¶])\\Com\{', r' \\Com{', e))))
n = 0; P = json.load(open(R / 'tr/pointed.json', encoding='utf-8'))
for u, z in {**hand.ZH, 165: P['165'].replace('一十八之　一十一', '一十八之一十一'), 531: P['531'].replace('必列母而互乗察其盈虛，', '必列母而互乗，察其盈虛，')}.items():
    if P.get(str(u)) != z: P[str(u)] = z; n += 1
json.dump(P, open(R / 'tr/pointed.json', 'w', encoding='utf-8', newline='\n'), ensure_ascii=False, indent=0); print('%4d  Chinese passages set in the order of the sense' % n)
json.dump({str(u): N[u] for u in sorted(N)}, open(R / 'tr/final.json', 'w', encoding='utf-8', newline='\n'), ensure_ascii=False, indent=0)
def diff(a, b):
    import difflib; x, y = a.split(' '), b.split(' '); o = []
    for t, i, j, k, m in difflib.SequenceMatcher(None, x, y, autojunk=False).get_opcodes():
        if t != 'equal': o.append('%s -> %s' % (' '.join(x[max(0, i - 2):j + 2]), ' '.join(y[max(0, k - 2):m + 2])))
    return ' | '.join(o)
with open(R / 'tr/changes.tsv', 'w', encoding='utf-8', newline='\n') as f:
    f.write('passage\treasons\tchanges\n')
    for u in sorted(N):
        if N[u] != A[u]: f.write('P%04d\t%s\t%s\n' % (u, '; '.join(WHY[u]), diff(A[u], N[u])))
print(sum(N[u] != A[u] for u in N), 'of', len(N), 'passages changed;', sum(len(re.findall(r"[A-Za-z]+(?:[’'][a-z]+)?", re.sub(r'\\Com|\{\{S\d+\}\}', ' ', v))) for v in N.values()), 'English words;', sum(v.count('[this edition:') for v in N.values()), 'notes of this edition')
